#!/usr/bin/env python3
"""
Flichara Motion Transfer — Unified 4-Stage MiniMax H3 4K & AddGuide Motion Transfer Runner.
Works on Windows, Linux, and macOS (local or remote ComfyUI API).
"""
import argparse
import glob
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

SKILL_ROOT = pathlib.Path(__file__).resolve().parent.parent
WF_DIR = SKILL_ROOT / "workflows"


def api(base, path, payload=None):
    for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY", "all_proxy", "ALL_PROXY"):
        os.environ.pop(k, None)
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(base.rstrip("/") + path, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode("utf-8", "ignore").strip()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} on {path}: {e.read().decode()}") from e


def upload_file(base, path):
    path = pathlib.Path(path)
    boundary = "flichara" + uuid.uuid4().hex
    name = uuid.uuid4().hex + path.suffix.lower()
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="image"; filename="{name}"\r\n'
        "Content-Type: application/octet-stream\r\n\r\n"
    ).encode() + path.read_bytes() + f"\r\n--{boundary}--\r\n".encode()
    req = urllib.request.Request(
        base.rstrip("/") + "/upload/image",
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        res = json.load(r)
    return "/".join(x for x in (res.get("subfolder"), res["name"]) if x)


def submit_wait(base, graph, tag, dest_path=None):
    pid = api(base, "/prompt", {"prompt": graph})["prompt_id"]
    print(f"[{tag}] queued prompt_id={pid}", flush=True)
    deadline = time.monotonic() + 3600
    while time.monotonic() < deadline:
        h = api(base, f"/history/{pid}").get(pid)
        if h:
            if h["status"]["status_str"] != "success":
                raise RuntimeError(f"[{tag}] FAILED: {json.dumps(h['status'], ensure_ascii=False)}")
            if dest_path:
                found = None
                for out_node in h.get("outputs", {}).values():
                    for k in ("images", "gifs", "videos"):
                        for item in out_node.get(k, []):
                            if isinstance(item, dict) and item.get("filename", "").endswith(".mp4"):
                                found = item
                                break
                        if found:
                            break
                    if found:
                        break
                if found:
                    q = urllib.parse.urlencode({k: found[k] for k in ("filename", "subfolder", "type") if k in found})
                    with urllib.request.urlopen(base.rstrip("/") + "/view?" + q, timeout=180) as r:
                        pathlib.Path(dest_path).write_bytes(r.read())
                    print(f"[{tag}] saved -> {dest_path}", flush=True)
            return h
        time.sleep(5)
    raise TimeoutError(f"[{tag}] timed out")


def find_local_ckpt(comfy_dir, prefix):
    pattern = str(pathlib.Path(comfy_dir) / "output/MiniMaxH3/latent_checkpoints" / f"{prefix}*.h3latent.safetensors")
    files = sorted(glob.glob(pattern), key=os.path.getmtime)
    if not files:
        raise FileNotFoundError(f"No checkpoint found matching {pattern}")
    f = pathlib.Path(files[-1])
    h = hashlib.sha256()
    with f.open("rb") as fp:
        for chunk in iter(lambda: fp.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return f.name, h.hexdigest()


def main():
    ap = argparse.ArgumentParser(description="Run Flichara MiniMax H3 4K / Motion Transfer pipeline")
    ap.add_argument("--mode", choices=["ref2va", "motion"], default="ref2va")
    ap.add_argument("--stage", choices=["first", "hd4k", "all"], default="first")
    ap.add_argument("--aspect", choices=["16:9", "9:16"], default="16:9")
    ap.add_argument("--frames", type=int, default=175, help="Must follow 17n+5 (e.g. 124, 175, 243)")
    ap.add_argument("--seed", type=int, default=20261210)
    ap.add_argument("--char", required=True, help="Character 4-view image path")
    ap.add_argument("--scene", required=True, help="Empty scene image path")
    ap.add_argument("--face", default="", help="Character face close-up (for --mode motion)")
    ap.add_argument("--motion-video", default="", help="Masked 24fps motion guide video (for --mode motion)")
    ap.add_argument("--prompt-file", required=True, help="Path to prompt text file")
    ap.add_argument("--out", required=True, help="Output directory")
    ap.add_argument("--comfy-url", default="http://127.0.0.1:8188")
    ap.add_argument("--comfy-dir", default="", help="Local ComfyUI dir (for auto checkpoint SHA lookup)")
    ap.add_argument("--run-tag", default="flichara_h3")
    args = ap.parse_args()

    out = pathlib.Path(args.out).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    prompt_text = pathlib.Path(args.prompt_file).read_text(encoding="utf-8").strip()

    w1, h1 = (1088, 608) if args.aspect == "16:9" else (608, 1088)
    w2, h2 = (1920, 1088) if args.aspect == "16:9" else (1088, 1920)

    obj_info = api(args.comfy_url, "/object_info")
    char_up = upload_file(args.comfy_url, args.char)
    scene_up = upload_file(args.comfy_url, args.scene)

    state_file = out / "pipeline_state.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}

    # Stage 1: First Pass
    if args.stage in ("first", "all"):
        if args.mode == "ref2va":
            g1 = json.loads((WF_DIR / "01_ref2va_first_pass.json").read_text())
            if "MiniMaxH3MemoryEfficientSageAttentionPatch" not in obj_info and "3140" in g1:
                g1["3126"]["inputs"]["model"] = ["3127", 0]
                del g1["3140"]
            g1["5100"]["inputs"]["image"] = char_up
            g1["5101"]["inputs"]["image"] = scene_up
            g1["5001"]["inputs"]["width"] = w1
            g1["5001"]["inputs"]["height"] = h1
            g1["5001"]["inputs"]["length"] = args.frames
            g1["5001"]["inputs"]["prompt"] = prompt_text
            g1["3129"]["inputs"]["noise_seed"] = args.seed
            g1["3200"]["inputs"]["filename_prefix"] = f"{args.run_tag}_first"
            g1["3200"]["inputs"]["checkpoint_id"] = f"{args.run_tag}_first"
            g1["3392"]["inputs"]["filename_prefix"] = f"video/{args.run_tag}_first"
            submit_wait(args.comfy_url, g1, "01_first_ref2va", out / f"01_first_{w1}x{h1}.mp4")
        else:
            if not args.face or not args.motion_video:
                sys.exit("ERROR: --mode motion requires --face and --motion-video")
            face_up = upload_file(args.comfy_url, args.face)
            vid_up = upload_file(args.comfy_url, args.motion_video)
            g5 = json.loads((WF_DIR / "05_addguide_motion_transfer.json").read_text())
            if "MiniMaxH3MemoryEfficientSageAttentionPatch" not in obj_info and "3140" in g5:
                g5["3126"]["inputs"]["model"] = ["5300", 0]
                del g5["3140"]
            g5["5100"]["inputs"]["image"] = char_up
            g5["5101"]["inputs"]["image"] = scene_up
            g5["5102"]["inputs"]["image"] = face_up
            g5["5200"]["inputs"]["file"] = vid_up
            g5["5301"]["inputs"]["width"] = 864 if args.aspect == "16:9" else 480
            g5["5301"]["inputs"]["height"] = 480 if args.aspect == "16:9" else 864
            g5["5301"]["inputs"]["length"] = args.frames
            g5["5301"]["inputs"]["prompt"] = prompt_text
            g5["3129"]["inputs"]["noise_seed"] = args.seed
            g5["3200"]["inputs"]["filename_prefix"] = f"{args.run_tag}_first"
            g5["3200"]["inputs"]["checkpoint_id"] = f"{args.run_tag}_first"
            g5["3392"]["inputs"]["filename_prefix"] = f"video/{args.run_tag}_first"
            submit_wait(args.comfy_url, g5, "01_first_motion", out / f"01_first_motion.mp4")

        if args.comfy_dir:
            c1_name, c1_sha = find_local_ckpt(args.comfy_dir, f"{args.run_tag}_first")
            state["ckpt1"] = {"name": c1_name, "sha256": c1_sha}
            state_file.write_text(json.dumps(state, indent=2))
        print("\n[PAUSE] Stage 1 First Pass complete! Review the preview video before running `--stage hd4k`.", flush=True)
        if args.stage == "first":
            return

    # Stages 2 + 3A + /free + 3B + 4 (1088p HD + RelayVSR 4K)
    if args.stage in ("hd4k", "all"):
        if "ckpt1" not in state:
            if not args.comfy_dir:
                sys.exit("ERROR: Pass --comfy-dir so we can locate Stage 1 latent checkpoint.")
            c1_name, c1_sha = find_local_ckpt(args.comfy_dir, f"{args.run_tag}_first")
            state["ckpt1"] = {"name": c1_name, "sha256": c1_sha}

        # Stage 2: 3D Latent Upscale
        g2 = json.loads((WF_DIR / "02_latent_upscale_3d.json").read_text())
        g2["10"]["inputs"]["checkpoint_path"] = state["ckpt1"]["name"]
        g2["10"]["inputs"]["expected_file_sha256"] = state["ckpt1"]["sha256"]
        g2["11"]["inputs"]["target_width"] = w2
        g2["11"]["inputs"]["target_height"] = h2
        g2["3200"]["inputs"]["filename_prefix"] = f"{args.run_tag}_latent"
        g2["3200"]["inputs"]["checkpoint_id"] = f"{args.run_tag}_latent"
        g2["3392"]["inputs"]["filename_prefix"] = f"video/{args.run_tag}_latent"
        submit_wait(args.comfy_url, g2, "02_latent_3d", out / f"02_latent_{w2}x{h2}.mp4")

        c2_name, c2_sha = find_local_ckpt(args.comfy_dir, f"{args.run_tag}_latent")
        state["ckpt2"] = {"name": c2_name, "sha256": c2_sha}

        # Stage 3A: Chunked HD Second Pass (Save Latent Only)
        g3a = json.loads((WF_DIR / "03a_hd_second_pass_save.json").read_text())
        if "SolAttnPatch" not in obj_info and "3600" in g3a:
            g3a["3610"]["inputs"]["model"] = ["3127", 0]
            del g3a["3600"]
        g3a["3200"]["inputs"]["checkpoint_path"] = c2_name
        g3a["3200"]["inputs"]["expected_file_sha256"] = c2_sha
        g3a["7100"]["inputs"]["image"] = char_up
        g3a["7101"]["inputs"]["image"] = scene_up
        g3a["3231"]["inputs"]["width"] = w2
        g3a["3231"]["inputs"]["height"] = h2
        g3a["3231"]["inputs"]["length"] = args.frames
        g3a["3231"]["inputs"]["prompt"] = prompt_text
        g3a["3129"]["inputs"]["noise_seed"] = args.seed
        g3a["3800"]["inputs"]["target_width"] = w2
        g3a["3800"]["inputs"]["target_height"] = h2
        g3a["3800"]["inputs"]["tile_width"] = w2
        g3a["3800"]["inputs"]["tile_height"] = h2
        g3a["3900"]["inputs"]["filename_prefix"] = f"{args.run_tag}_second"
        g3a["3900"]["inputs"]["checkpoint_id"] = f"{args.run_tag}_second"
        submit_wait(args.comfy_url, g3a, "03a_second_save", None)

        c3_name, c3_sha = find_local_ckpt(args.comfy_dir, f"{args.run_tag}_second")
        state["ckpt3"] = {"name": c3_name, "sha256": c3_sha}
        state_file.write_text(json.dumps(state, indent=2))

        # Free 35GB models from RAM before 1088p VAE decode!
        api(args.comfy_url, "/free", {"unload_models": True, "free_memory": True})
        time.sleep(3)

        # Stage 3B: Standalone Decode
        v3 = out / f"03_second_{w2}x{h2}.mp4"
        g3b = json.loads((WF_DIR / "03b_hd_second_pass_decode.json").read_text())
        g3b["10"]["inputs"]["checkpoint_path"] = c3_name
        g3b["10"]["inputs"]["expected_file_sha256"] = c3_sha
        g3b["3392"]["inputs"]["filename_prefix"] = f"video/{args.run_tag}_second"
        submit_wait(args.comfy_url, g3b, "03b_second_decode", v3)
        api(args.comfy_url, "/free", {"unload_models": True, "free_memory": True})

        # Stage 4: RelayVSR x2 4K Upscale
        v3_up = upload_file(args.comfy_url, v3)
        g4 = json.loads((WF_DIR / "04_relayvsr_4k.json").read_text())
        g4["1"]["inputs"]["file"] = v3_up
        g4["10"]["inputs"]["filename_prefix"] = f"video/{args.run_tag}_4k"
        submit_wait(args.comfy_url, g4, "04_relayvsr_4k", out / "04_final_4K.mp4")
        print("\nALL 4 STAGES COMPLETE! Final 4K video saved in:", out, flush=True)


if __name__ == "__main__":
    main()
