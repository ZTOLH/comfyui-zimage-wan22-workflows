[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ikoraniro ry’ibikorwa vya ComfyUI ryageragejwe mu vy’ukuri kuri laptop ya 12 GB VRAM: 2 ibikorwa vy’inyandiko-ku-shusho + 3 vy’inyandiko-ku-videwo bikoresheje gusa ama node nyamukuru ya ComfyUI — nta mapaki y’ama node asanzwe, gusa gukuraho ibigereranyo maze ushiremwo JSON.

## Ibimenyetso

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 ku mashusho y'igiteramo, ~ 24 s/ishusho yafashwe
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 intambwe ~8 min, 480p/16 intambwe ~3 min 40 s, 720p/6 intambwe + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to-vide. Tiled VAE decoding reduces VRAM use
- Harimwo inyandiko y'igicapo ishobora gusubirwamwo hamwe n'ibihe vy'ukuri vyapimishijwe (atari ibiharuro)

## Gutangura ningoga

Gukuramo imiterere: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB kuva ModelScope, resumable).
Gukurikiza JSON kuva `workflows/` muri `<ComfyUI>/user/default/workflows/`, usubire ku murongo wa interineti maze ufungure ukoresheje Workflow → Browse Workflows.
Ku T2I, ni ukwisubirako gusa ku kintu ciza; ku T2V na ho nyene, sigura ingene kamera igenda (nk'akarorero 'kugenda buhorobuhoro).
Kugira ngo ufate ifoto uyishire mu yindi, kanda kuri Ctrl+B kuri LoadImage muri 'image-to-video' kugira ngo uyihindure maze ushireho agace ka mbere.

## Ibisabwa

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ikora ku buryo bwihuse/bw'amajwi make), 32 GB RAM irasabwa, ~35 GB disk; Windows canke Linux.

## Amanota

- Mu gihe ukoresheje 720p / 20 intambwe, RAM y'urusobe irarusha VRAM gukomera; RAM itari ihagije ishobora gutuma imashini yose ifata.
- Ama configurations yananiwe gukora (nk'akarorero, ibipimo 121) vyanditse neza mu mpera za README yo mu Bushinwa.

## Urutonde rw'ibitabu vy'umutsindo

[MIT](../../../LICENSE); uburenganzira bw'inyandiko z'ibikoresho ni ubw'abasohoye ivyo bikoresho, raba IBIKURU n'ama doc/models.md.

---

Ushaka kumenya n'ibindi, amafoto y'icaduka be n'ibitabu vy'ido n'ido, raba [INKURU Y'IGICHINESE YORONDIWE mu buryo bworoshe](../../../README.md)

