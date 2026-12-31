[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI adwumayɛ nhyehyɛe ahorow a wɔaboaboa ano a wɔasɔ ahwɛ ankasa wɔ 12 GB VRAM laptop so: nsɛm-kɔ-mfonini 2 + nsɛm-kɔ-video adwumayɛ nhyehyɛe 3 a wɔde ComfyUI core nodes nkutoo di dwuma — node packs a wɔahyɛ da ayɛ biara nni hɔ, twe mfonini ahorow no kɛkɛ na fa JSON no ba.

## Nneɛma a ɛwɔ hɔ

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video wɔ default; unbypass LoadImage sɛ wobɛ sesa akɔ image-to-Video. Tiled VAE decoding de VRAM fa so
- Sεnea yεbεto nsa afrinhyia no, na εnfa ho ne bere a w'atumi asane adi dwuma

## Ahyɛase a Ɛtwa Ntɛm

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable).
Fa JSON fael no firi `workflows/` kɔ `<ComfyUI>/user/default/workflows/` mu, yɛ wͻn web UI no foforɔ na bue wͻ Workflow → Browse Workflows so.
Sɛ T2I a, yɛ positive prompt no; sɛ T2V nso a, ka camera movement (sɛ nhwɛsoɔ 'slow horizontal pan') ho asɛm.
Sɛ woreyi video afiri mfonini mu a, mia Ctrl+B wɔ LoadImage so wɔ 'image-to-video' kuo no mu na woayi anim akɔtwe mfoni a edi kan no.

## Nsεm a wɔde di dwuma

ComfyUI 0.34.0+, 12 GB VRAM (8 GB yɛ adwuma ma fast/low-res), 32 GB RAM ho afotu, ~35 GB disk; Windows anaa Linux.

## Nkrataa ahodoɔ a etwa sɛ yɛhyehyɛ

- Wɔ 720p / 20 steps mu no, system RAM yɛ den sen VRAM; RAM a ɛnnɔɔso betumi ama afidie no nyinaa ayɛ fridge.
- Ntotoe a na wontumi mfa nni dwuma (te sɛ mfoni 121) no wɔakyerɛ mu nokorɛdie so wɔ China README no awiei.

## Adwumayɛ ho agyinatuo ne nkontaabu

[MIT]{\ LICENSE }); wɔn a wɔtintim nwoma no na wɔwɔ saa nnwinnade yi ho kwan, hwɛ NOTICE ne docs/models.md.

---

Sɛ wopɛ nsɛm pii a ɛfa screenshots ne documentation nyinaa ho a, hwɛ [Chinafo Akenkan a Wɔahyɛ no Fɛ](../../../README.md)

