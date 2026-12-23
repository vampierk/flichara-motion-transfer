#!/usr/bin/env python3
"""
Flichara Motion Transfer — Cross-Platform Environment Self-Check (Windows / Linux / macOS + Remote ComfyUI).
Zero third-party dependencies: runs on any Python 3.9+ environment.
"""
import argparse
import json
import os
import pathlib
import platform
import shutil
import subprocess
import sys
import urllib.request

REQUIRED_NODES = [
    ("MiniMaxH3AudioConditioningT8", "comfyui-minimax-h3-audio-T8"),
    ("MiniMaxH3NativeLatentCheckpointSaveT8Advanced", "comfyui-minimax-h3-audio-T8"),
    ("MiniMaxH3LearnedLatentUpscaleT8Advanced", "comfyui-minimax-h3-audio-T8"),
    ("MiniMaxH3ChunkedTwoPassUpscaleT8Advanced", "comfyui-minimax-h3-audio-T8"),
    ("SolAttnPatch", "ComfyUI-SolAttn_triton"),
    ("RelayVSRConditioning", "ComfyUI Core (update to latest)"),
    ("VSRDecode", "ComfyUI Core (update to latest)"),
]

REQUIRED_MODELS = [
    ("diffusion_models", "10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors", 19.3, "Main H3 PRISM2 6-step model"),
    ("text_encoders", "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", 15.0, "Qwen3VL-32B H3 text encoder"),
    ("vae", "minimax_h3_video_vae_fp16.safetensors", 5.0, "MiniMax H3 Video VAE"),
    ("vae", "minimax_h3_audio_vae_fp32.safetensors", 0.6, "MiniMax H3 Audio VAE"),
    ("latent_upscale_models", "minimax_h3_latent_upscaler_3d_fp16.safetensors", 0.7, "3D Latent Upscaler (1088p)"),
    ("diffusion_models", "relayvsr_x2_lightx2v_int8_convrot.safetensors", 5.2, "RelayVSR x2 4K Upscaler"),
    ("vae", "relayvsr_flash_vae_x2_fp32.safetensors", 0.13, "RelayVSR Flash VAE"),
]

MOTION_MODELS = [
    ("loras", "minimax_h3_motion_transfer_v1.0_ref2va.safetensors", 0.6, "AddGuide Motion Transfer LoRA"),
    ("frame_interpolation", "rife_v4.26.safetensors", 0.05, "RIFE 4.26 2x Frame Interpolation (48fps)"),
]


FAST_VAE = "minimax_h3_video_vae_int8_convrot.safetensors"
CODECOPSD_LORA = "codecopsd_minimax_h3_ref2va.safetensors"


def fast_tools():
    # These are local paths, even when ComfyUI runs remotely.
    tela = shutil.which(os.getenv("TELA_BIN") or "tela")
    codec = os.getenv("CODECOPSD_PATH")
    if not codec and tela:
        candidate = pathlib.Path(tela).parent / "CodecOPSD"
        if candidate.exists():
            codec = str(candidate)
    return {"Tela": tela, "CodecOPSD": codec if codec and pathlib.Path(codec).exists() else None}


def detect_gpu():
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"],
            text=True, stderr=subprocess.DEVNULL, timeout=5
        ).strip()
        if out:
            first = out.splitlines()[0].split(",")
            name = first[0].strip()
            vram_mb = int(float(first[1].strip()))
            return {"name": name, "vram_gb": round(vram_mb / 1024.0, 1)}
    except Exception:
        pass
    return {"name": "Not detected locally (macOS or remote GPU)", "vram_gb": 0.0}


def detect_ram_gb():
    sys_name = platform.system()
    try:
        if sys_name == "Darwin":
            b = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True).strip())
            return round(b / (1024 ** 3), 1)
        elif sys_name == "Linux":
            for line in pathlib.Path("/proc/meminfo").read_text().splitlines():
                if line.startswith("MemTotal:"):
                    kb = int(line.split()[1])
                    return round(kb / (1024 ** 2), 1)
        elif sys_name == "Windows":
            out = subprocess.check_output(
                ["powershell", "-NoProfile", "-Command", "(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"],
                text=True, timeout=5
            ).strip()
            return round(int(out) / (1024 ** 3), 1)
    except Exception:
        pass
    return 0.0


def find_comfy_dir(explicit):
    if explicit:
        p = pathlib.Path(explicit).expanduser().resolve()
        return p if p.exists() else None
    candidates = [
        pathlib.Path.cwd() / "ComfyUI",
        pathlib.Path.home() / "ComfyUI",
        pathlib.Path("/content/ComfyUI"),
        pathlib.Path("C:/ComfyUI"),
        pathlib.Path("D:/ComfyUI"),
        pathlib.Path("Q:/Comfy-Desktop/ComfyUI-Shared"),
    ]
    for c in candidates:
        if (c / "models").is_dir() or (c / "main.py").is_file():
            return c
    return None


def probe_comfy_api(url):
    for k in ("http_proxy", "https_proxy", "HTTP_PROXY", "HTTPS_PROXY", "all_proxy", "ALL_PROXY"):
        os.environ.pop(k, None)
    try:
        with urllib.request.urlopen(url.rstrip("/") + "/system_stats", timeout=4) as r:
            stats = json.load(r)
        with urllib.request.urlopen(url.rstrip("/") + "/object_info", timeout=15) as r:
            obj = json.load(r)
        return True, stats, obj
    except Exception as e:
        return False, None, str(e)


def classify_tier(vram_gb):
    if vram_gb >= 22:
        return "HIGH (24G+ VRAM — Full speed 4-stage 4K)"
    if vram_gb >= 15:
        return "OPTIMAL_16G (16G VRAM — Use SolAttn int8 + LowVRAM(8) + full_clip_safe if memory permits + split decode)"
    if vram_gb > 0:
        return "LOW (<16G VRAM — Stage 1 preview only locally; use cloud/Colab L4/A100 for 1088p/4K)"
    return "REMOTE_OR_APPLE_SILICON (Connect to remote NVIDIA ComfyUI via --comfy-url)"


def main():
    ap = argparse.ArgumentParser(description="Self-check environment for Flichara MiniMax H3 Motion Transfer Skill")
    ap.add_argument("--comfy-dir", default="", help="Path to local ComfyUI directory")
    ap.add_argument("--comfy-url", default="http://127.0.0.1:8188", help="ComfyUI API URL")
    ap.add_argument("--json", action="store_true", help="Output raw JSON report")
    ap.add_argument("--profile", "--edition", choices=("recommended", "original", "fast", "both", "all"), default="all",
                    help="all (default) reports recommended, original, and fast. recommended: 12m05s unmasked AddGuide + Tela 4K48. original: pure ComfyUI FP16. fast: 8m43s Tela Spark + CodecOPSD.")
    args = ap.parse_args()

    gpu = detect_gpu()
    ram_gb = detect_ram_gb()
    comfy_dir = find_comfy_dir(args.comfy_dir)
    disk_target = comfy_dir if comfy_dir else pathlib.Path.home()
    free_gb = round(shutil.disk_usage(disk_target).free / (1024 ** 3), 1)

    api_ok, api_stats, api_obj = probe_comfy_api(args.comfy_url)
    remote_gpu = None
    if api_ok and api_stats and api_stats.get("devices"):
        dev = api_stats["devices"][0]
        rvram = round(dev.get("vram_total", 0) / (1024 ** 3), 1)
        remote_gpu = {"name": dev.get("name", "Unknown"), "vram_gb": rvram}
        if gpu["vram_gb"] == 0 and rvram > 0:
            gpu = remote_gpu

    # Check nodes via API if online, otherwise folder presence
    nodes_status = []
    packages = dict(REQUIRED_NODES)
    shared_classes = {"FrameInterpolationModelLoader", "FrameInterpolate"}
    original_classes = set()
    workflows = pathlib.Path(__file__).resolve().parents[1] / "workflows"
    for path in sorted(workflows.glob("*.json")):
        classes = shared_classes if path.name.startswith(("02", "03")) else original_classes
        for node in json.loads(path.read_text(encoding="utf-8")).values():
            classes.add(node["class_type"])
    for node_cls in sorted(original_classes | shared_classes):
        pkg = packages.get(node_cls, REQUIRED_NODES[0][1] if node_cls.endswith(("T8", "T8Advanced"))
                           else "Core / extension")
        if api_ok and isinstance(api_obj, dict):
            ok = node_cls in api_obj
        elif comfy_dir:
            ok = (comfy_dir / "custom_nodes" / pkg).exists() if "Core" not in pkg else False
        else:
            ok = False
        nodes_status.append({"node": node_cls, "package": pkg, "installed": ok})

    # Check models locally if comfy_dir exists, or via API loader dropdowns
    def check_model_list(mlist):
        res = []
        for sub, fname, size_gb, desc in mlist:
            found = False
            if comfy_dir:
                p = comfy_dir / "models" / sub / fname
                found = p.is_file() and p.stat().st_size > 1_000_000
            elif api_ok and isinstance(api_obj, dict):
                # Check ComfyUI API dropdowns
                loader_map = {
                    "frame_interpolation": ("FrameInterpolationModelLoader", "model_name"),
                    "diffusion_models": ("UNETLoader", "unet_name"),
                    "text_encoders": ("CLIPLoader", "clip_name"),
                    "vae": ("VAELoader", "vae_name"),
                    "loras": ("LoraLoaderModelOnly", "lora_name"),
                    "latent_upscale_models": ("MiniMaxH3LearnedLatentUpscaleT8Advanced", "model_name"),
                }
                if sub in loader_map:
                    lcls, lkey = loader_map[sub]
                    spec = api_obj.get(lcls, {}).get("input", {}).get("required", {}).get(lkey, [])
                    choices = []
                    if isinstance(spec, list) and spec:
                        if isinstance(spec[0], list):
                            choices = spec[0]
                        elif spec[0] == "COMBO" and len(spec) > 1 and isinstance(spec[1], dict):
                            choices = spec[1].get("options", [])
                    if isinstance(choices, list):
                        found = any(fname in str(c) for c in choices)
            res.append({"subdir": sub, "filename": fname, "size_gb": size_gb, "desc": desc, "installed": found})
        return res

    req_models = check_model_list(REQUIRED_MODELS + MOTION_MODELS)
    rec_models = check_model_list([("vae", FAST_VAE, 2.62, "INT8 ConvRot VAE (recommended & fast)")])
    codec_models = check_model_list([("loras", CODECOPSD_LORA, 2.44, "CodecOPSD pruning LoRA (fast only)")])
    tools = fast_tools()
    profiles = {}
    if args.profile in ("recommended", "all"):
        profiles["recommended"] = (
            nodes_status,
            req_models + rec_models,
            {"Tela": tools["Tela"]},
        )
    if args.profile in ("original", "both", "all"):
        profiles["original"] = (nodes_status, req_models, {})
    if args.profile in ("fast", "both", "all"):
        profiles["fast"] = (
            [n for n in nodes_status if n["node"] in shared_classes],
            req_models + rec_models + codec_models,
            tools,
        )

    # Optional check: detect whether Flichara AI MCP plugin is configured in common agent configs
    flichara_mcp_configured = False
    for cfg_path in [
        pathlib.Path.home() / ".claude.json",
        pathlib.Path.home() / ".codex" / "config.toml",
        pathlib.Path.home() / ".cursor" / "mcp.json",
        pathlib.Path.home() / ".gemini" / "antigravity" / "mcp_config.json",
    ]:
        try:
            if cfg_path.is_file() and "flichara" in cfg_path.read_text(encoding="utf-8", errors="ignore").lower():
                flichara_mcp_configured = True
                break
        except Exception:
            pass

    report = {
        "os": f"{platform.system()} {platform.release()} ({platform.machine()})",
        "python": platform.python_version(),
        "ffmpeg_installed": shutil.which("ffmpeg") is not None,
        "git_installed": shutil.which("git") is not None,
        "gpu": gpu,
        "vram_tier": classify_tier(gpu["vram_gb"]),
        "ram_gb": ram_gb,
        "disk_free_gb": free_gb,
        "comfy_dir": str(comfy_dir) if comfy_dir else None,
        "comfy_url": args.comfy_url,
        "comfy_api_online": api_ok,
        "flichara_mcp_configured": flichara_mcp_configured,
        "profiles": {},
    }
    for name, (nodes, models, tools) in profiles.items():
        missing = [m for m in models if not m["installed"]]
        report["profiles"][name] = {
            "nodes": nodes, "required_models": models, "optional_models": [],
            "local_tools": tools,
            "missing_download_gb": round(sum(m["size_gb"] for m in missing), 2),
            "ready": api_ok and not missing and all(n["installed"] for n in nodes)
                     and all(tools.values()) and (name == "original" or report["ffmpeg_installed"]),
        }
    # Preserve the legacy top-level report for original-only consumers.
    report.update(next(iter(report["profiles"].values())))

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    print("=" * 68)
    print("  Flichara Motion Transfer · MiniMax H3 4K Environment Self-Check")
    print("=" * 68)
    print(f"OS / Python     : {report['os']} | Python {report['python']}")
    print(f"GPU / VRAM      : {gpu['name']} ({gpu['vram_gb']} GB)")
    print(f"Hardware Tier   : {report['vram_tier']}")
    print(f"RAM / Free Disk : {ram_gb} GB RAM | {free_gb} GB free disk")
    print(f"Tools           : ffmpeg={'OK' if report['ffmpeg_installed'] else 'MISSING'} | git={'OK' if report['git_installed'] else 'MISSING'}")
    print(f"ComfyUI Dir     : {report['comfy_dir'] or 'NOT FOUND (pass --comfy-dir or use remote --comfy-url)'}")
    print(f"ComfyUI API     : {args.comfy_url} ({'ONLINE' if api_ok else 'OFFLINE'})")
    for name, result in report["profiles"].items():
        print(f"\n--- {name} | {'READY' if result['ready'] else 'SETUP NEEDED'} ---")
        for key, field in (("nodes", "node"), ("required_models", "filename")):
            items = result[key]
            missing = [item[field] for item in items if not item["installed"]]
            print(f"{key}: {len(items)-len(missing)}/{len(items)} OK")
            if missing and (key != "nodes" or api_ok):
                print("  Missing/unverified: " + ", ".join(missing))
            elif missing:
                print("  API offline. Node registration unverified. Use --json for details.")
        for tool, path in result["local_tools"].items():
            print(f"{tool} (local): {path or 'MISSING'}")
        if not result["ready"]:
            print(f"Estimated missing models: {result['missing_download_gb']} GB")
            print(f'python3 scripts/install_missing.py --profile {name} --comfy-dir "<ComfyUI>"')


if __name__ == "__main__":
    main()
