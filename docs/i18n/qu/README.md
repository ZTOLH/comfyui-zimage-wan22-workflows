[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI llamkaykunawan huk huñunakuy 12 GB VRAM laptoppi pruebasqa: 2 text-to-image + 3 text-to video llamkaykuna, ComfyUI core nodes nisqallawan ⁇ mana costumbre node pack nisqawanchu, modelota urayk'ay, JSON nisqamanta importasqalla.

## Imaynatan

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imagen medida
- 02 Z-Image Turbo Fast: direct 10242 composition drafts, ~24 s/image nisqa
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 pasos ~8 min, 480p/16 pasos ~3 min 40 s, 720p/6 pasos + Turbo LoRA ~3 min 25 s
- Text-to-video por defecto; unbypass LoadImage to switch to image-to-videom. Tiled VAE decoding reduces VRAM use (Ruwaqmanta rikch'anapaq: Ruwaqmanta rikuy)
- Kaypi tarikunqa, imaynamantachus musuqmanta qillqasqa kayman chayanapaq, imachus kananmantapas (mana qhawayta)

## Imaynatataq qallariy

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable) (K'itichiypaq modelo: ZTP00Z).
JSON archivokunata `workflows/`manta `<ComfyUI>/user/default/workflows/`man copiay, web UIta musuqyachiy, Workflow → Browse Workflows nisqapi kichariy.
T2Ipaqqa, allin kaqmanta qillqaspa qhaway; T2Vpaqqa, imachus kameraq purisqanta (ejemplopaq "horizontalman pisi-pisimanta ripuy").
Imagen-video nisqapaq, Ctrl+B nisqawan "Image" nisqapi "Image-to-video" nisqa grupopi, chaymanta kutimuyman, ñawpaq fototataq apaykachanki.

## Imaynanchus

ComfyUI 0.34.0+, 12 GB VRAM (8 GB llamk'ay raphi/ch'uychi-res), 32 GB RAM yuyaychay, ~35 GB disk; Windows icha Linux.

## Qelqasqa

- 720p / 20 steppi, sistema RAMqa VRAM-manta aswan pisi; mana allintachu RAMqa tukuy maquinata ch'akichinman.
- Mana allin ruraq (ch'aqway 121 k'anchay) nisqa qillqasqa, chaytaq chinwa simipi README nisqa qhepa p'anqapi rikukun.

## Licenciakuna & Creditos

[MIT](../../../LICENSE); modelo copyrightqa kikin editorespa kaqnin, qhaway NOTICE y docs/models.md.

---

Juk kutipi willakuyta, ekranokunata hinaspa tukuy documentakunataqa [Qhichwa simita qhelqaspa ñawiriy](../../../README.md)

