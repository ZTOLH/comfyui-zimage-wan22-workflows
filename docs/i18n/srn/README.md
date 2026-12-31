[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V

A de wan bun eksempre fu a 12-bit-format di e gebroiki na ini Windows, ma den no ben abi so furu kopi fu en leki na ini Linux.

## Feiti

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direkti 1024² fu komposisyongi, ~24 s/imaji
- Wan2.2 TI2V-5B video: 720p/20 stap ~8 min, 480p /16 stap ~3 min 40 s, 710p + Turbo LoRA ~3min 25 s
- Skrift-na-video leki deki-ati; no luku LoadImage fu go na bildu-na video. Tegel VAE dekodering e meki a VRAM-ufuso du moro sani
- E teki na ini a skript fu den download-model di kan kon baka èn deki-ati taki dati no e meki wan estimation.

## Start

Download deki-ati: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB fu ModelScope, kon na fesi).
Kopi JSON-files fu `workflows/` na `<ComfyUI>/user/default/workflows/`, meki a web UI frisi èn luku den nanga Workflow → Browse Workflows.
Na ini a T2I-versie, den e kenki sosrefi na a pozitief-prompt; na ini a 2V-versii den e taki tu fu kamerabeweging (b.w. 'slow horizontal pan').
Fu wan ima-na-video, poti Ctrl+B na LoadImage in the 'image-to-video' group fu meki a no de moro nanga en èn fu tyari a fosi foto go.

## Reki

ComfyUI 0.34.0+, 12 GB VRAM (8 GB e wroko gi bigi/low-res), 32 GB RAM rekomendë, ~35 GB disk; Windows noso Linux.

## Noti

- Na 720p / 20 stapi a RAM fu a sistimi de moro tranga leki VRAM; wan no-sufi RAM kan meki taki a heri masin froisi.
- Konfigurasi di no ben man go (e.g. 121 frames) de dokumenti na a fesi fu a Chinesisch README.

## Lisensi & Credits

[MIT](../../../LICENSE); a kopiwrit fu den waktiman de na ini den respektive editeur, si NOTICE nanga docs/models.md.

---

Fu moro deki-ati, screenshots nanga furu tra sani, luku a wiki fu [Futu Simplified Chinese README](../../../README.md)

