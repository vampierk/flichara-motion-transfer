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
                if not found:
                    raise RuntimeError(f"[{tag}] No MP4 in ComfyUI output")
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
    ap.add_argument("--profile", "--edition", choices=("recommended", "original", "fast"), default="recommended",
                    help="recommended (default): 12m05s unmasked AddGuide + SageAttention + no-ref INT8 2nd pass + Tela 4K48. original: pure ComfyUI FP16. fast: 8m43s Tela Spark + CodecOPSD.")
    ap.add_argument("--mode", choices=["ref2va", "motion"], default="ref2va")
    ap.add_argument("--stage", choices=["first", "hd4k", "all"], default="first")
    ap.add_argument("--aspect", choices=["16:9", "9:16", "4:3"], default="16:9")
    ap.add_argument("--frames", type=int, default=175, help="Must follow 17n+5 (e.g. 124, 175, 243, 362)")
    ap.add_argument("--seed", type=int, default=20261210)
    ap.add_argument("--char", help="Character 3/4-view image path (<Picture 1>)")
    ap.add_argument("--scene", default="", help="Optional empty scene image path (<Picture 2>; omit in motion mode to preserve original background & lighting)")
    ap.add_argument("--face", default="", help="Legacy argument, ignored. Use the character 3/4-view sheet only.")
    ap.add_argument("--motion-video", default="", help="24fps motion guide video (unmasked by default for --mode motion; soft-masked circle only as fallback)")
    ap.add_argument("--prompt-file", help="Path to prompt text file")
    ap.add_argument("--out", help="Output directory")
    ap.add_argument("--comfy-url", default="http://127.0.0.1:8188")
    ap.add_argument("--comfy-dir", default="", help="Local ComfyUI dir (for auto checkpoint SHA lookup)")
    ap.add_argument("--run-tag", default="flichara_h3")
    args = ap.parse_args()

    recommended = args.profile == "recommended"
    fast = args.profile == "fast"
    hybrid_tela = recommended or fast
    if fast and args.stage != "hd4k":
        print("""fast (8m43s Tela Spark + CodecOPSD) | external Tela stages require your build's CLI or UI
1. Tela AddGuide/Ref2VA: Spark ON + CodecOPSD pruning, unmasked 24fps guide (soft-masked circle only if swapping scenes still bleeds),
   character 3/4-view (optional scene plate). Review and export a T8-compatible <tag>_first*.h3latent.safetensors
   into ComfyUI/output/MiniMaxH3/latent_checkpoints.
2. ComfyUI 3D -> 03a_hd_second_pass_save_fast.json (no <Video 1>, full_clip_safe, INT8 ConvRot VAE)
   -> decode -> RIFE v4.26 48fps:
python3 scripts/run_pipeline.py --profile fast --mode motion --stage hd4k --comfy-dir COMFY --run-tag TAG --char four.png --prompt-file second.txt --out OUT
3. Close ComfyUI, then run Tela native RelayVSR x2 detail=0.1:
tela render -i OUT/03_rife48.mp4 --upscaler "relayvsr_x2_lightx2v_int8_convrot.safetensors:x2:detail=0.1" -o OUT/tela4k.mp4
4. Lossless sRGB tagging (H.264) and audio remux:
ffmpeg -i OUT/tela4k.mp4 -i OUT/03_rife48.mp4 -map 0:v -map "1:a?" -c copy -bsf:v h264_metadata=transfer_characteristics=13 -color_trc iec61966-2-1 OUT/final_4K48.mp4
Plan only. No jobs submitted.""")
        return
    for key in ("char", "prompt_file", "out"):
        if not getattr(args, key):
            ap.error("--" + key.replace("_", "-") + " is required")
    if args.mode == "ref2va" and not args.scene:
        ap.error("--mode ref2va requires --scene")
    if args.stage != "first" and not args.comfy_dir:
        ap.error("--comfy-dir is required for checkpoint lookup")
    if args.mode == "motion" and args.stage != "hd4k" and not args.motion_video:
        ap.error("--mode motion requires --motion-video for the first pass")

    out = pathlib.Path(args.out).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    prompt_text = pathlib.Path(args.prompt_file).read_text(encoding="utf-8").strip()

    dims = {
        "16:9": ((1088, 608), (1920, 1088)),
        "9:16": ((608, 1088), (1088, 1920)),
        "4:3": ((896, 672), (1664, 1248)),
    }
    (w1, h1), (w2, h2) = dims[args.aspect]

    obj_info = api(args.comfy_url, "/object_info")
    if args.mode == "motion" and args.stage != "hd4k" and "MiniMaxH3MemoryEfficientSageAttentionPatch" not in obj_info:
        ap.error("Install MiniMaxH3MemoryEfficientSageAttentionPatch (3140) before AddGuide")
    char_up = upload_file(args.comfy_url, args.char)
    scene_up = upload_file(args.comfy_url, args.scene) if args.scene else None

    state_file = out / (f"pipeline_state_{args.profile}.json" if hybrid_tela else "pipeline_state.json")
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
            vid_up = upload_file(args.comfy_url, args.motion_video)
            g5 = json.loads((WF_DIR / "05_addguide_motion_transfer.json").read_text())
            del g5["5102"], g5["5301"]["inputs"]["ref_images.ref_image_2"]
            g5["3124"]["inputs"]["sigmas"] = "1.0, 0.923077, 0.8, 0.571429, 0.0"
            g5["5100"]["inputs"]["image"] = char_up
            if scene_up:
                g5["5101"]["inputs"]["image"] = scene_up
            else:
                g5.pop("5101", None)
                g5["5301"]["inputs"].pop("ref_images.ref_image_1", None)
            g5["5200"]["inputs"]["file"] = vid_up
            g5["5301"]["inputs"]["width"] = w1
            g5["5301"]["inputs"]["height"] = h1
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
        if args.stage == "first":
            print("\n[PAUSE] Stage 1 First Pass complete! Review the preview video before running `--stage hd4k`.", flush=True)
            return

    # Stages 2 + 3A + /free + 3B + 4 (1088p HD + RelayVSR 4K)
    if args.stage in ("hd4k", "all"):
        if fast or "ckpt1" not in state:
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
        workflow = "03a_hd_second_pass_save_fast.json" if hybrid_tela else "03a_hd_second_pass_save.json"
        g3a = json.loads((WF_DIR / workflow).read_text(encoding="utf-8"))
        g3a["3800"]["inputs"]["temporal_strategy"] = "full_clip_safe"
        if "SolAttnPatch" not in obj_info and "3600" in g3a:
            g3a["3610"]["inputs"]["model"] = ["3127", 0]
            del g3a["3600"]
        g3a["3200"]["inputs"]["checkpoint_path"] = c2_name
        g3a["3200"]["inputs"]["expected_file_sha256"] = c2_sha
        g3a["7100"]["inputs"]["image"] = char_up
        if scene_up:
            g3a["7101"]["inputs"]["image"] = scene_up
        else:
            g3a.pop("7101", None)
            g3a["3231"]["inputs"].pop("ref_images.ref_image_1", None)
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
        if hybrid_tela:
            for node in g3b.values():
                if node["inputs"].get("vae_name") == "minimax_h3_video_vae_fp16.safetensors":
                    node["inputs"]["vae_name"] = g3a["3119"]["inputs"]["vae_name"]
        g3b["10"]["inputs"]["checkpoint_path"] = c3_name
        g3b["10"]["inputs"]["expected_file_sha256"] = c3_sha
        g3b["3392"]["inputs"]["filename_prefix"] = f"video/{args.run_tag}_second"
        submit_wait(args.comfy_url, g3b, "03b_second_decode", v3)
        api(args.comfy_url, "/free", {"unload_models": True, "free_memory": True})

        # Stage 4: RelayVSR x2 4K Upscale
        v3_up = upload_file(args.comfy_url, v3)
        g4 = json.loads((WF_DIR / "04_relayvsr_4k.json").read_text())
        g4["1"]["inputs"]["file"] = v3_up
        g4["11"] = {"class_type": "FrameInterpolationModelLoader",
                    "inputs": {"model_name": "rife_v4.26.safetensors"}}
        g4["12"] = {"class_type": "FrameInterpolate",
                    "inputs": {"interp_model": ["11", 0], "images": ["2", 0], "multiplier": 2}}
        g4["9"]["inputs"].update(fps=48.0, audio=["2", 1])
        if hybrid_tela:
            g4["9"]["inputs"]["images"] = ["12", 0]
            g4["10"]["inputs"]["filename_prefix"] = f"video/{args.run_tag}_rife48"
            rife = {k: g4[k] for k in ("1", "2", "11", "12", "9", "10")}
            rife_out = out / "03_rife48.mp4"
            submit_wait(args.comfy_url, rife, "03_rife48", rife_out)
            print(f"\n[{args.profile}] Close ComfyUI, then run Tela native RelayVSR x2 (detail=0.1) and sRGB remux:")
            print(f'tela render -i "{rife_out}" --upscaler "relayvsr_x2_lightx2v_int8_convrot.safetensors:x2:detail=0.1" -o "{out / "tela4k.mp4"}"')
            print(f'ffmpeg -i "{out / "tela4k.mp4"}" -i "{rife_out}" -map 0:v -map "1:a?" -c copy -bsf:v h264_metadata=transfer_characteristics=13 -color_trc iec61966-2-1 "{out / "final_4K48.mp4"}"')
            return
        for key in ("4", "8"):
            g4[key]["inputs"]["images"] = ["12", 0]
        g4["10"]["inputs"]["filename_prefix"] = f"video/{args.run_tag}_4k"
        submit_wait(args.comfy_url, g4, "04_relayvsr_4k", out / "04_final_4K.mp4")
        print("\nALL 4 STAGES COMPLETE! Final 4K video saved in:", out, flush=True)


if __name__ == "__main__":
    main()
