
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ComfyUI 模型一键下载器（ModelScope 源，断点续传）

用法:
    python tools/download_models.py --comfy-dir "D:/ComfyUI"
    python tools/download_models.py --comfy-dir "D:/ComfyUI" --group image
    python tools/download_models.py --comfy-dir "D:/ComfyUI" --only 01,03

文件会直接放到 <comfy-dir>/models/<子目录>/ 下，文件名与工作流里引用的名称一致。
"""
import argparse
import os
import sys
import time
import urllib.request

MS = "https://modelscope.cn/models/"

# (id, group, 相对 models 的目标路径, 期望字节数, URL)
MANIFEST = [
    ("01", "image", "diffusion_models/z_image_turbo_int8_convrot.safetensors", 6201001296,
     MS + "Comfy-Org/z_image_turbo/resolve/master/split_files/diffusion_models/z_image_turbo_int8_convrot.safetensors"),
    ("02", "image", "text_encoders/qwen_3_4b_fp8_mixed.safetensors", 5631994051,
     MS + "Comfy-Org/z_image_turbo/resolve/master/split_files/text_encoders/qwen_3_4b_fp8_mixed.safetensors"),
    ("03", "image", "vae/ae.safetensors", 335304388,
     MS + "Comfy-Org/z_image_turbo/resolve/master/split_files/vae/ae.safetensors"),
    ("04", "image", "upscale_models/RealESRGAN_x4.pth", 67040989,
     MS + "AI-ModelScope/Real-ESRGAN/resolve/master/RealESRGAN_x4.pth"),
    ("05", "video", "diffusion_models/wan2.2_ti2v_5B_fp16.safetensors", 9999658848,
     MS + "Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/master/split_files/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors"),
    ("06", "video", "text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors", 6735906897,
     MS + "Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/master/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors"),
    ("07", "video", "vae/wan2.2_vae.safetensors", 1409400960,
     MS + "Comfy-Org/Wan_2.2_ComfyUI_Repackaged/resolve/master/split_files/vae/wan2.2_vae.safetensors"),
    ("08", "video", "loras/Wan22_TI2V_5B_Turbo_lora_rank_64_fp16.safetensors", 332348584,
     MS + "Kijai/WanVideo_comfy/resolve/master/LoRAs/Wan22-Turbo/Wan22_TI2V_5B_Turbo_lora_rank_64_fp16.safetensors"),
]

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ComfyUI-workflow-downloader"


def human(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return ("%.1f %s" % (n, unit)) if unit != "B" else ("%d B" % n)
        n /= 1024.0


def download(url, dest, expected, retries=5):
    part = dest + ".part"
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(dest) and os.path.getsize(dest) == expected:
        print("  [跳过] 已存在且大小正确: %s" % os.path.basename(dest))
        return True

    attempt = 0
    while attempt < retries:
        attempt += 1
        have = os.path.getsize(part) if os.path.exists(part) else 0
        if have > expected:
            os.remove(part)
            have = 0
        headers = {"User-Agent": UA}
        if have:
            headers["Range"] = "bytes=%d-" % have
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=60) as r:
                mode = "ab" if (have and r.status == 206) else "wb"
                if mode == "wb":
                    have = 0
                total = expected
                t0 = time.time()
                last = t0
                last_bytes = have
                with open(part, mode) as f:
                    while True:
                        chunk = r.read(1024 * 1024 * 4)
                        if not chunk:
                            break
                        f.write(chunk)
                        have += len(chunk)
                        now = time.time()
                        if now - last >= 5:
                            speed = (have - last_bytes) / max(now - last, 1e-6) / 1048576.0
                            pct = 100.0 * have / total if total else 0
                            print("  %5.1f%%  %s / %s  %.1f MB/s" % (pct, human(have), human(total), speed))
                            last, last_bytes = now, have
            size = os.path.getsize(part)
            if expected and size != expected:
                raise RuntimeError("大小不符: %d != %d" % (size, expected))
            os.replace(part, dest)
            print("  [完成] %s  %s  %.1fs" % (os.path.basename(dest), human(size), time.time() - t0))
            return True
        except Exception as e:
            print("  [重试 %d/%d] %s: %s" % (attempt, retries, type(e).__name__, str(e)[:120]))
            time.sleep(3 * attempt)
    print("  [失败] %s" % os.path.basename(dest))
    return False


def main():
    ap = argparse.ArgumentParser(description="ComfyUI 模型一键下载器（ModelScope，断点续传）")
    ap.add_argument("--comfy-dir", required=True, help="ComfyUI 根目录（含 models 文件夹）")
    ap.add_argument("--group", choices=["all", "image", "video"], default="all")
    ap.add_argument("--only", default="", help="只下载指定编号，逗号分隔，例如 01,03")
    args = ap.parse_args()

    if not os.path.isdir(os.path.join(args.comfy_dir, "models")):
        print("警告: %s 下没有 models 目录，仍按路径创建。" % args.comfy_dir)
    only = set(x.strip() for x in args.only.split(",") if x.strip())
    todo = [m for m in MANIFEST
            if (args.group == "all" or m[1] == args.group)
            and (not only or m[0] in only)]
    if not todo:
        print("没有匹配的模型。")
        return 1

    total = sum(m[3] for m in todo)
    print("准备下载 %d 个模型，共 %s\n" % (len(todo), human(total)))
    ok = 0
    for mid, group, rel, size, url in todo:
        print("[%s] %s (%s)" % (mid, rel, human(size)))
        dest = os.path.join(args.comfy_dir, "models", *rel.split("/"))
        if download(url, dest, size):
            ok += 1
        print()
    print("完成 %d/%d。" % (ok, len(todo)))
    return 0 if ok == len(todo) else 1


if __name__ == "__main__":
    sys.exit(main())
