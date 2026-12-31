[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B

ComfyUI workflows a wɔsɔ hwɛe ankasa wɔ 12 GB VRAM laptop so: text-to-image 2 + 3 text-to video workflows de ComfyUI core nodes nkutoo na edi dwuma ⁇ custom node packs biara nni hɔ, twe models no na fa JSON no di dwuma.

## Nneɛma a ɛwɔ hɔ

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video wɔ default so; unbypass LoadImage sɛ wobɛ sesa akɔ image-to-Video so. Tiled VAE decoding de VRAM fa adi dwuma
- Sεdeε w'aka no, yεw nsεmfua a wobetumi de adi dwuma bio ne bere a w'asεe ankasa (nnyɛ anisoadehunu)

## Ahyɛase a Ɛtwa Ntɛm

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable).
Fa JSON fael no firi `workflows/` kɔ `<ComfyUI>/user/default/workflows/` mu, twe wɛb UI no na bue wɔ Workflow → Browse Workflows so.
Sɛ T2I a, yɛ positive prompts no; sɛ T2V nso a, ka camera movement ho asɛm (te sɛ 'slow horizontal pan').
Sɛ woreyi mfoni akɔ video so a, mia Ctrl+B wɔ LoadImage so wɔ 'image-to-video' kuw no mu na ama woatumi asesa na woayi ɔfã a edi kan.

## Nsεm a wɔde di dwuma

ComfyUI 0.34.0+, 12 GB VRAM (8 GB yɛ adwuma ma fast/low-res), 32 GB RAM ho afotu, ~35 GB disk; Windows anaa Linux.

## Nkrataa ahodoɔ a etwa sɛ yɛhyehyɛ

- Wɔ 720p / 20 steps mu no, system RAM no yɛ den sen VRAM; RAM a ɛnnɔɔso betumi ama afidie no nyinaa ayɛ frɔmfrɔm.
- Ntotoe a na wontumi mfa nni dwuma (te sɛ mfoni 121) no wɔakyerɛ mu nokorɛdie so wɔ China README no awiei.

## Adwumayɛ ho agyinatuo ne nkontaabu

[MIT](../../../LICENSE); wɔn a wɔtintim nwoma no, wɔn na wɔdi saa nwoma yi ho dwuma, hwɛ NOTICE ne docs/models.md.

---

Sɛ wopɛ nsɛm pii a ɛfa screenshots ne documentation nyinaa ho a, hwɛ [Chinafo Akenkan a Wɔahyɛ no Fɛ](../../../README.md)

