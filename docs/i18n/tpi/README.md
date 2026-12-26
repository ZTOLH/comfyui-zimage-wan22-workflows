[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Wanpela lain bilong ComfyUI wok i bin traim long wanpela laptop VRAM long 12 GB: 2 tok-long-picture + 3 tok-long -video wok i yusim tasol ComfyUI kern nodes ⁇ no gat ol kastam node packs, yu mas kisim bek ol model na kisim JSON.

## Ol samting

- 01 Z-Image Turbo Quality: 10242 → latens 1.5× → resampling → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: straight 10242 for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video long default; no save abrusim LoadImage na senisim tok piksa-to-video. Tiled VAE decoding i mekim VRAM use i go daun
- Ol i save kisim ol piksa bilong en na yusim long wokim sampela samting

## Kisim Wok hariap

Download modela: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB long ModelScope, inap mekim wok gen).
Kopim ol JSON file long `workflows/` na putim long `<ComfyUI>/user/default/workflows/`, frisim web UI na opim long rot bilong Workflow → Browse Workflows.
Long T2I, edit tasol long toksave bilong gutpela samting; long T2V tu, stori long kamera i wok long wokabaut (olsem "slow horizontal pan").
Bilong lukim piksa long video, putim Ctrl+B long LoadImage insait long grup 'image-to-video' bilong rausim dispela na uploadim namba wan picture.

## Ol samting ol i mas mekim

ComfyUI 0.34.0+, 12 GB VRAM (8 GB i save helpim ol man long mekim wok hariap/long resis), 32 GB RAM, ~ 35 GB disk; Windows o Linux.

## Ol not

- Long 720p / 20 step system RAM i strong moa winim VRAM; inap long friim olgeta masin.
- Ol setup i no wok gut (olsem 121-pela kar) ol i raitim stret long pinis bilong tokples KINIS README.

## Tok Pisin na Ol Kredit

[MIT](../../../LICENSE); ol rait bilong wokim piksa i belong long ol pablisa bilong ol, lukim NOTICE na docs/models.md.

---

Bilong kisim sampela save moa, piksa bilong skrin na olgeta toksave, lukim [Finim olgeta tok bilong Tok Saina i Stap Oltaim](../../../README.md)

