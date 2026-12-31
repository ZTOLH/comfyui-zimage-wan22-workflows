[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-iYaloyalo Turbo T2I + Wan2.2 5B T2V

E dua na iwiliwili ni ComfyUI workflows a vakatovolei ena dua 12 GB VRAM laptop: 2 itukutuku-ki-ivakaraitaki + 3 itukutuku-ki na vidio workflows vakayagataka walega ComfyUI core nodes ⁇ sega custom node pack, download ga na ivakaraitaki ka vakauta mai na JSON.

## iTuvatuva

- 01 Z-ivakaraitaki Turbo Quality: 10242 → vuni 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/picture vakarautaki
- 02 Z-iYaloyalo Turbo Totolo: vakadodonu 10242 me baleta na droini ni ibulibuli, ~ 24 s/ivakatakarakara vakarautaki
- 03/04/05 Wan2.2 TI2V-5B vidio: 720p/20 na ikalawa ~8 min, 480p/16 na ikalawa~3 min 40 s, 720p/6 na ikalawa + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage me veisau ki na iyaloyalo-to-vidio. Tiled VAE decoding reduces VRAM use
- Okati kina na resumable na ivakaraitaki ni lavetaki ni script kei na kena ivakarau ni gauna dina (sega ni cakacakataki)

## Tekivu totolo

Lavetaka na ivakaraitaki: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB mai ModelScope, resumable).
Kopi JSON na faile mai na `workflows/` ki na `<ComfyUI>/user/default/workflows/`, vakavoui na mataveilawa UI ka dolava ena sala ni cakacaka → Browse Workflows.
Me baleta na T2I vakavinakataka ga na kena vinaka; me baleti T2V vakamacalataka talega na toso ni itaba (me kena ivakaraitaki 'toso vakamalua horizontal pan').
Me baleta na iyaloyalo ki na vidio, tabaka na Ctrl+B ena LoadImage ena 'i yaloyalo-ki-video' iwasewase me unbypass ka vakauta e dua na imatai ni ituvatuva.

## Na ka e gadrevi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB cakacaka me baleta na totolo/low-res), 32 GB RAM vakaturaga, ~35 GB disk; Windows se Linux.

## iVakamacala

- Ena 720p / 20 na ikalawa ni RAM ni ivakarau e tighter mai na VRAM; sega ni veirauti na RAM rawa ni freeze taucoko na misini.
- Na ituvatuva e sega ni rawa ni cici (me kena ivakaraitaki, 121 iyaloyalo) era sa volai vakadodonu ena mua ni README vaka-Jaina.

## Laivani & iTaukei

[MIT](../../../LICENSE); na nodra dodonu ni tabaivola e nodra dui dautabaivola, raica NOTICE kei na docs/models.md.

---

Me ikuri ni ivakamacala, iyaloyalo kei na ivolatukutuku taucoko, raica na [WASE VAKARUA NI VOSA VAKAIVOLATABU](../../../README.md)

