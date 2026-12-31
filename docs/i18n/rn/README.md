[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Urukurikirane rw'ibikorwa vya ComfyUI vyasuzumwe ku mudasobwa ngendanwa ya 12 GB VRAM: 2 text-to-image + 3 text-to video workflows bakoresha gusa ComfyUI core nodes ⁇ no custom node packs, just download the models and import the JSON.

## Ibimenyetso

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 ku mashusho y'igiteramo, ~ 24 s/ishusho iharurwa
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 intambwe ~8 min, 480p/16 intambwe ~3 min 40 s, 720p/6 intambwe + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to-vide. Tiled VAE decoding reduces VRAM use
- Harimwo urutonde rw'ibikoresho vyasubirwamwo hamwe n'ibihe vy'ukuri vyapimishijwe (atari ibiharuro)

## Gutangura ningoga

Gukuraho imiterere: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB kuva ModelScope, resumable).
Gukura JSON muri `workflows/` ukayishira muri `<ComfyUI>/user/default/workflows/`, wongere usubiremwo urubuga rwa interineti hanyuma wugurure ukoresheje Workflow → Browse Workflows.
Mu gihe T2I gusa uhindure igisabwa ciza; mu gihe T2V kandi bisigura ingendo ya camera (nk'akarorero 'canke pan horizontal).
Kugira uhindure ifoto n'isanamu, fyonda Ctrl+B kuri LoadImage mu mugwi 'image-to-video' kugira uvyisubireho maze urungike agace ka mbere.

## Ibisabwa

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ikora mu buryo bwihuse/buto), 32 GB RAM irasabwa, ~35 GB disk; Windows canke Linux.

## Amanota

- Mu masaha 720p / 20 intambwe sisitemu ya RAM irakomeye kuruta VRAM; RAM idahagije ishobora guhagarika imashini yose.
- Ama configurations yananiwe gukora (nk'akarorero, ibibanza 121) vyanditse neza ku mpera ya README yo mu Bushinwa.

## Urutonde rw'ibitabu vy'umutsindo

[MIT](../../../LICENSE); uburenganzira bw'inyanduruko z'ibishushanyo ni ubw'abasohozi babwo, raba INYANDURU na docs/models.md.

---

Ushaka kumenya n'ibindi, amafoto y'icaduka be n'ibitabu vy'ido n'ido, raba [INKURU Y'IGICHINESE YORONDIWE mu buryo bworoshe](../../../README.md)

