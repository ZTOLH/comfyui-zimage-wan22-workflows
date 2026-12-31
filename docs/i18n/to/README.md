[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

#  ⁇ ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

 ⁇ no custom node packs, just download the models and import the JSON. This is a collection of ComfyUI workflows actually tested on a 12 GB VRAM laptop: 2 text-to-image + 3 text-to video workflows using only ComfyUI core nodes ⁇ no custom Node packs, simply download the models and import theJSON.

## Faka'aonga'i

-  ⁇ Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
-  ⁇ 02 Z-Image Turbo Fast: direct 10242 for composition drafts, ~24 s/image measured
-  ⁇ 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
-  ⁇ Text-to-video by default; unbypass LoadImage to switch to image-to-Video. Tiled VAE decoding lowers VRAM use
-  ⁇ Include resumable model download script and real measured timings (not estimates)

## Fakahingoa ʻo e Faʻahinga

 ⁇ Models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"`
 ⁇ ️ ⁇ ️ ⁇ 🏻 ⁇ ️ ⁇ 🏼 ⁇ ️ ⁇ 🇪 ⁇ 🇪 ⁇ 🏼 ⁇ 🏼 ⁇ 🇪 ⁇ ⁇ 🇪 ⁇ 
 ⁇ T2I: Just edit the positive prompt; for T2V also describe camera movement (e.g. 'slow horizontal pan').
 ⁇ For image-to-video, press Ctrl+B on LoadImage in the 'image-to-Video' group to unbypass it and upload a first frame.

## Requirements

 ⁇ ComfyUI 0.34.0+, 12 GB VRAM (8 GB works for fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Fakahinohino

-  ⁇ At 720p / 20 steps system RAM is tighter than VRAM; insufficient RAM can freeze the whole machine.
-  ⁇ Configurations that failed to run (e.g. 121 frames) are documented honestly at the end of the Chinese README.

## Laiseni mo e ngaahi totongi

 ⁇ [MIT](../../../LICENSE); copyrights belong to their respective publishers, see NOTICE and docs/models.md.

---

ʻI he ngaahi fakamatala lahi ange, screenshots mo e ngaahi tohi ngāue kotoa pē, vakai ki [Full Simplified Chinese README](../../../README.md)

