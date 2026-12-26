[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

One collection of ComfyUI workflows wey dem really test for 12 GB VRAM laptop: 2 text-to-image + 3 text-to-video wey only use ComfyUI core nodes — no custom node pack, just download di models and import di JSON.

## Di Main Thing Dem

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², dem measure ~57 s/image
- 02 Z-Image Turbo Fast: straight 1024² for composition drafts, dem measure ~24 s/image
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- E dey default to text-to-video; to switch to image-to-video, remove bypass for LoadImage. Tiled VAE decoding dey lower VRAM use
- E get resumable model download script and real measured timings (no estimation)

## How to Start Am Quick

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, you fit resume am).
Copy JSON files from `workflows/` go `<ComfyUI>/user/default/workflows/`, refresh di web UI and open through Workflow → Browse Workflows.
For T2I just edit di positive prompt; for T2V describe camera movement too (like 'slow horizontal pan').
For image-to-video press Ctrl+B on LoadImage inside 'image-to-video' group to unbypass am and upload first frame.

## Wetin You Need

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fit work for fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Take Note

- For 720p / 20 steps, system RAM dey tighter than VRAM; if RAM no reach, di whole machine fit freeze.
- Configurations wey fail to run (like 121 frames) dem document am honestly for di end of Chinese README.

## License & Credit

[MIT](../../../LICENSE); model copyrights belong to their publishers, check NOTICE and docs/models.md.

---

For all di details, screenshots and technical notes, check [Full Chinese Doc](../../../README.md)

