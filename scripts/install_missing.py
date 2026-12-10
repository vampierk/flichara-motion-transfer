#!/usr/bin/env python3
"""
Flichara Motion Transfer — Cross-Platform Installer for Missing ComfyUI Nodes & MiniMax H3 Models.
Supports Windows, Linux, and macOS; supports --hf-mirror for mainland China acceleration.
"""
import argparse
import os
import pathlib
import shutil
import subprocess
import sys

NODE_REPOS = {
    "comfyui-minimax-h3-audio-T8": "https://github.com/T8mars/comfyui-minimax-h3-audio-T8.git",
    "ComfyUI-SolAttn_triton": "https://github.com/kijai/ComfyUI-SolAttn_triton.git",
}

MODEL_SPECS = [
    ("OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM",
     "10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors",
     "diffusion_models",
     "10Eros_Max_SingularityV2_PRISM2_PikaFlex_0.85_int8HQ.safetensors"),
    ("Comfy-Org/MiniMax-H3",
     "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",
     "text_encoders",
     "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors"),
    ("Comfy-Org/MiniMax-H3",
     "minimax_h3_video_vae_fp16.safetensors",
     "vae",
     "minimax_h3_video_vae_fp16.safetensors"),
    ("Comfy-Org/MiniMax-H3",
     "minimax_h3_audio_vae_fp32.safetensors",
     "vae",
     "minimax_h3_audio_vae_fp32.safetensors"),
    ("LBH-123-AI/Minimax_h3_latent_Upscaler",
     "minimax_h3_latent_upscaler_3d_conv_v1_fp16.safetensors",
     "latent_upscale_models",
     "minimax_h3_latent_upscaler_3d_fp16.safetensors"),
    ("Comfy-Org/RelayVSR",
     "relayvsr_x2_lightx2v_int8_convrot.safetensors",
     "diffusion_models",
     "relayvsr_x2_lightx2v_int8_convrot.safetensors"),
    ("Comfy-Org/RelayVSR",
     "relayvsr_flash_vae_x2_fp32.safetensors",
     "vae",
     "relayvsr_flash_vae_x2_fp32.safetensors"),
]


def run(cmd, cwd=None):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run(cmd, check=True, cwd=cwd)


def install_nodes(comfy_dir, python_exe):
    cn_dir = comfy_dir / "custom_nodes"
    cn_dir.mkdir(parents=True, exist_ok=True)
    for name, url in NODE_REPOS.items():
        dst = cn_dir / name
        if dst.exists():
            print(f"[node cached] {dst}", flush=True)
        else:
            run(["git", "clone", "--depth", "1", url, str(dst)])
        req = dst / "requirements.txt"
        if req.is_file():
            try:
                run([python_exe, "-m", "pip", "install", "-q", "-r", str(req)])
            except subprocess.CalledProcessError:
                print(f"[warn] Some optional deps in {req} failed; continuing.", flush=True)


def install_models(comfy_dir, python_exe, use_mirror=False):
    if use_mirror:
        os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
        print("[mirror] Using HF_ENDPOINT=https://hf-mirror.com", flush=True)

    try:
        from huggingface_hub import HfApi, hf_hub_download
    except ImportError:
        run([python_exe, "-m", "pip", "install", "-q", "huggingface_hub"])
        from huggingface_hub import HfApi, hf_hub_download

    api = HfApi()
    models_root = comfy_dir / "models"
    for repo, substr, subdir, target_name in MODEL_SPECS:
        dest_dir = models_root / subdir
        dest_dir.mkdir(parents=True, exist_ok=True)
        final_path = dest_dir / target_name
        if final_path.is_file() and final_path.stat().st_size > 1_000_000:
            print(f"[model cached] {final_path} ({final_path.stat().st_size // (1024*1024)} MB)", flush=True)
            continue
        files = api.list_repo_files(repo)
        matches = [f for f in files if substr in f]
        if not matches:
            print(f"[warn] '{substr}' not found in {repo}; skipping.", flush=True)
            continue
        rf = matches[0]
        print(f"[downloading] {repo}/{rf} -> {final_path}", flush=True)
        local = pathlib.Path(hf_hub_download(repo_id=repo, filename=rf, local_dir=str(dest_dir)))
        if local.resolve() != final_path.resolve():
            if final_path.exists() or final_path.is_symlink():
                final_path.unlink()
            local.rename(final_path)
        print(f"[done] {final_path}", flush=True)


def main():
    ap = argparse.ArgumentParser(description="Install missing ComfyUI nodes and MiniMax H3 models")
    ap.add_argument("--comfy-dir", required=True, help="Path to ComfyUI root directory")
    ap.add_argument("--python", default=sys.executable, help="Python executable used by ComfyUI")
    ap.add_argument("--hf-mirror", action="store_true", help="Use https://hf-mirror.com (recommended in mainland China)")
    ap.add_argument("--nodes-only", action="store_true", help="Only install custom nodes")
    ap.add_argument("--models-only", action="store_true", help="Only download models")
    args = ap.parse_args()

    comfy_dir = pathlib.Path(args.comfy_dir).expanduser().resolve()
    if not comfy_dir.is_dir():
        sys.exit(f"ERROR: ComfyUI directory not found: {comfy_dir}")

    free_gb = shutil.disk_usage(comfy_dir).free / (1024 ** 3)
    if not args.nodes_only and free_gb < 52:
        print(f"[WARN] Only {free_gb:.1f} GB free on {comfy_dir}. Full model download requires ~46 GB free.", flush=True)

    if not args.models_only:
        install_nodes(comfy_dir, args.python)
    if not args.nodes_only:
        install_models(comfy_dir, args.python, use_mirror=args.hf_mirror)

    print("\nALL INSTALL STEPS COMPLETE! Please restart ComfyUI and re-run `python3 scripts/check_env.py`.", flush=True)


if __name__ == "__main__":
    main()
