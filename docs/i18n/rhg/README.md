[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflows — Z-Image Turbo + Wan2.2 5B

12 GB VRAM laptop-ot test kora ComfyUI workflow: 2 text-to-image + 3 text-to-video, shob core node diya, custom plugin na chai; model download kori JSON import korlei hoy.

## Khas-khas

- 01 Z-Image Turbo Quality: 1024² → latent upscale → RealESRGAN 4× → 3072², ~57 s/image
- 02 Z-Image Turbo Fast: 1024² shoja, ~24 s/image
- 03/04/05 Wan2.2 TI2V-5B: 720p 20 step ~8 min, 480p 16 step ~3 min 40 s, 720p 6 step + Turbo LoRA ~3 min 25 s
- Default text-to-video; LoadImage bypass bando korle image-to-video; block VAE diya VRAM bachao
- Resume-shoho download script aru nije machine-ot mawa time data

## Honta Shuru

Model download: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope, resume hoy).
`workflows/` faalar JSON `<ComfyUI>/user/default/workflows/`-ot copy kori refresh kori Workflow → Browse Workflows-ot khulun.
Text-to-image faala prompt bodolun; video faala camera movement-o likhun.
Image-to-video faala Ctrl+B chapi LoadImage bypass khulun aru prothom chobi upload korun.

## Chai-ba

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fast/low-res faala chole), 32 GB RAM, ~35 GB disk; Windows / Linux.

## Khet-khet

- 720p 20 step-ot VRAM cheye RAM beshi important; RAM kom hole system thik na thakite pari.
- Chole na aru configuration (jemon 121 frame) Chinia doc sheshe likha achen.

## Laisens aru Dhonnobad

[MIT](../../../LICENSE); model shudhu nijer lekhok/or, NOTICE aru docs/models.md dekhaun.

---

Beshi bisari, chobi aru pura likhia faala, dekha: [Pura Sohoj Chinia README](../../../README.md)

