[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Wanpela ol ComfyUI wokflow i bin traim long wanpela 12 GB VRAM laptop: 2 teks-to-images + 3 teks-to video wokflow yusim tasol ComfyUI core nodes ⁇ no gat kastom node pack, yu mas daunlodim ol model na kisim JSON.

## Ol samting

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/images measured
- 02 Z-Image Turbo Fast: direct 10242 long ol draif bilong kompozisen, ~ 24 seken/images
- 03/04/05 Wan2.2 TI2V-5B vidio: 720p/20 step ~8 min, 480p/16 step ~3 min 40 s, 720p/6 step + Turbo LoRA ~3 min 25 s
- Tekst-long-vidio long default; unbypass LoadImage bilong senis i go long piksa-long-video. Tiled VAE dekoding i daunim VRAM yusim
- Insait long dispela em resumable model download script na real measured timings (no estimates)

## Kisim Wok hariap

Daunim ol model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB long ModelScope, yu ken kisim gen).
Kopiim ol JSON fail long `workflows/` i go long `<ComfyUI>/user/default/workflows/`, refreshim web UI na opim long rot bilong Workflow → Browse Workflows.
Long T2I yu ken redim tasol dispela gutpela tok; na long T2V yu ken stori tu long ol samting kamera i mekim (olsem 'slow horizontal pan').
Bilong kisim piksa i go long vidio, putim Ctrl+B long LoadImage insait long grup 'image-to-video' bilong abrusim em na salim namba wan pes.

## Ol samting ol i mas mekim

ComfyUI 0.34.0+, 12 GB VRAM (8 GB i wok long hariap/laip-res), 32 GB RAM i gutpela, ~35 GB disk; Windows o Linux.

## Ol not

- Long 720p / 20 step sistem RAM i strong moa long VRAM; sapos RAM i no inap, em inap pasim olgeta masin.
- Ol konfigurasen we i no bin ron (olsem 121 pes) ol i gat rait long en long pinis bilong README bilong Saina.

## Tok Pisin na Ol Kredit

[MIT](../../../LICENSE); model copyright i bilong ol publishers, lukim NOTICE na docs/models.md.

---

Bilong kisim sampela save moa, piksa bilong skrin na olgeta toksave, lukim [Finim olgeta tok bilong Tok Saina i Stap Oltaim](../../../README.md)

