[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI llamkaykuna 12 GB VRAM laptopin pruebasqa: 2 text-to-image + 3 text-to video llamkaykuna, ComfyUI core nodes nisqallawan ⁇ mana costumbre node pack nisqawanchu, modelota urayk'uchispa JSON nisqata apaykachay.

## Imaynatan

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 composition drafts, ~24 s/imagen medida
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 pasos ~8 min, 480p/16 pasos ~3 min 40 s, 720p/6 pasos + Turbo LoRA ~3 min 25 s
- Text-to-video por defecto; unbypass LoadImage to switch to image-to-Video. Tiled VAE decoding reduces VRAM use
- Kaypi tarikunqa, imaynapichus modelota apaykachayta atinchik, ima horastachus chay tiempota qhawarisqanchik (mana valorchakunchu)

## Imaynatataq qallariy

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable).
JSON archivokunata `workflows/`manta `<ComfyUI>/user/default/workflows/`man copiay, web UIta musuqyachiy, Workflow → Browse Workflows nisqapi kichariy.
T2I nisqapaqqa, chay k'anchachiyta allichay; T2V nisqapaqtaq, k'anchaymanta fotokamaman riqsichiy (ejemplopaq 'slow horizontal pan').
Imagenmanta video-man, Ctrl+B nisqapi "Image to video" nisqa grupopi, chaymanta lluqsinaykipaq, ñawpaq fototataq apaykachanki.

## Imaynanchus

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fast/low-res), 32 GB RAM recomendado, ~35 GB disk; Windows o Linux.

## Qelqasqa

- 720p / 20 steppi, sistema RAMqa VRAM-manta aswan pisi; mana allintachu RAMqa llapa maquinata ch'akichinman.
- Mana allinta ruwakusqanku (ejemplopaq 121 fotokuna) chaykuna, allinpuni qillqasqa kashan chinwapi README nisqa tukukuyninpi.

## Licenciakuna & Creditos

[MIT](../../../LICENSE); modelota ruwaqkunapa derechonkunaqa kikin editoresninmanmi, qhaway NOTICE y docs/models.md.

---

Juk kutipi willakuyta, ekranokunata hinaspa tukuy documentakunataqa [Qhichwa simita qhelqaspa ñawiriy](../../../README.md)

