[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

A collection of ComfyUI workflows actually tested on a 12 GB VRAM laptop: 2 text-to-image + 3 text-to-video workflows using only ComfyUI core nodes — no custom node packs, just download the models and import the JSON.

## Muuqaalada

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 1024² for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to-video. Tiled VAE decoding lowers VRAM use
- Includes resumable model download script and real measured timings (not estimates)

## Bilowga degdegga ah

Download models: ZTP*Z (~35 GB from ModelScope, resumable).
Copy JSON files from `workflows/` into `<ComfyUI>/user/default/workflows/`, refresh the web UI and open via Workflow → Browse Workflows.
For T2I just edit the positive prompt; for T2V also describe camera movement (e.g. 'slow horizontal pan').
For image-to-video, press Ctrl+B on LoadImage in the 'image-to-video' group to unbypass it and upload a first frame.

## Shuruudaha

ComfyUI 0.34.0+, 12 GB VRAM (8 GB works for fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Xogta

- At 720p / 20 steps system RAM is tighter than VRAM; insufficient RAM can freeze the whole machine.
- Configurations that failed to run (e.g. 121 frames) are documented honestly at the end of the Chinese README.

## Liisanka & Lacagta

[MIT](../../../LICENSE); kalaan ka mid 3aada u baadka caad, waa dhex xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan ka qor, waa xan

---

Wixii faahfaahin dheeraad ah, sawirada shaashadda iyo dukumiintiyada buuxa ka eeg [QAADDIIQKA Shiinaha oo Fududahay](../../../README.md)

