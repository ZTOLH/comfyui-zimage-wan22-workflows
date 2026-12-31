[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-iYaloyalo Turbo T2I + Wan2.2 5B T2V

E dua na iwiliwili ni ComfyUI cakacaka e vakatovolei ena dua 12 GB VRAM laptop: 2 itukutuku-ki-ivakaraitaki + 3 itukutuku-ki na vidio cakacaka vakayagataki walega ComfyUI core nodes ⁇ sega ni tuvanaki na pakete ni node, lavetaka ga na ivakaraitaki kei na importing na JSON.

## iTuvatuva

- 01 Z-ivakaraitaki Turbo Quality: 10242 → vunitaki 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/picture gacagaca
- 02 Z-ivakatakarakara Turbo totolo: vakadodonu 10242 me baleta na droini ni itaratara, ~ 24 s/ivakatakarataraci vakarauta
- 03/04/05 Wan2.2 TI2V-5B vidio: 720p/20 na ikalawa ~8 min, 480p/16 na ikalawa~3 min 40 s, 720p/6 na ikalawa + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to-vide. Tiled VAE decoding lowers VRAM use
- E oka kina na resumable na ivakaraitaki ni lavetaki ni volavola kei na kena ivakarau ni gauna dina (sega ni cakacakataki)

## Tekivu totolo

Lavetaka na ivakaraitaki: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB mai ModelScope, resumable).
Kopi JSON na faile mai na `workflows/` ki na `<ComfyUI>/user/default/workflows/`, vakavoui na mataveilawa UI ka dolava ena sala ni cakacaka → Browse Workflows.
Me baleta na T2I vakavinakataka ga na kena vinaka; me baleta na T1V vakamacalataka talega na toso ni itaba (me kena ivakaraitaki 'toso vakamalua ena vanua e cake').
Me baleta na iyaloyalo-ki-video, tabaka na Ctrl + B ena LoadImage ena 'i yaloyalo-ki -video' iwasewase me unbypass ka vakavodoka e dua na imatai ni ituvatuva.

## Na ka e gadrevi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB cakacaka me baleta na totolo/low-res), 32 GB RAM ni vakatututaki, ~35 GB disk; Windows se Linux.

## iVakamacala

- Ena 720p / 20 na ikalawa ni RAM ni ivakarau e tighter mai VRAM; sega ni veirauti rawa na RAM rawa ni freeze taucoko na misini.
- Na ituvatuva e sega ni rawa ni cici (me kena ivakaraitaki 121 na iyaloyalo) era sa volai vakadodonu ena mua ni README vaka-Jaina.

## Laivani & iTaukei

[MIT](../../../LICENSE); na dodonu ni kena ivoli e nodra dui dautabaivola, raica NA ILABAGA kei na docs/models.md.

---

Me ikuri ni ivakamacala, iyaloyalo kei na ivolatukutuku taucoko, raica na [WASE VAKARUA NI VOSA VAKAIVOLATABU](../../../README.md)

