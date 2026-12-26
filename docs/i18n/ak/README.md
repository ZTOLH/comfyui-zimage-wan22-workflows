[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI adwuma a ɛrekɔ so no nhyehyԑeԑ a wɔhwԑ mu ankasa wɔ 12 GB VRAM kɔmputa: text-to-image 2 + 3 text-to‐video workflows de fa ComfyUI core node nko ara ⁇ no custom node packs, twe mfatoho no na tu JSON no.

## Nneɛma a ɛwɔ hɔ

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: 10242 a ɛtwa toɔ wɔ kasahorow mu, ~ 24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 anammɔn ~8 min, 480p/16 anammɔn~3 min 40 s, 720p/6 anammɔn + Turbo LoRA ~3 min 25 s
- Nkyerεkyerεmu-to-video deε edidisoɔ; fa no sɛ woanfa LoadImage mmfa nkɔ image-to-Video so. Tiled VAE decoding no ma VRAM di dwuma a εtɔ ase
- Ɛfa nnwinnadeɛ a wɔtumi de kɔ so yɛ adwuma no nsaneɛ ne berɛ ankasa a wɔde toto (ntumi ntwetwe)

## Ahyɛase a Ɛtwa Ntɛm

Modɛl a wobɛtumi atwe: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB firi ModelScope, yɛtumi de so ayɛ adwuma).
Kɔfa JSON nkrataa firi `workflows/` kɔ `<ComfyUI>/user/default/workflows/`, twe web UI no na bue wɔ Workflow → Browse Workflows so.
Wɔ T2I mu no, twe asɛmti a ɛyɛ fɛ no nko ara; wɔ T2V mu no, ka afiri no nnwonto ho nsɛm nso (sɛ nhwɛsoɔ "slow horizontal pan").
Sɛ wopɛ sɛ wofa mfonini kɔ video mu a, ka Ctrl+B wɔ LoadImage so wɔ 'image-to-video' kuw no mu na fa to hɔ na fa mfoni a edi kan hyɛ aseɛ.

## Nsεm a wɔde di dwuma

ComfyUI 0.34.0+, 12 GB VRAM (8 GB yɛ adwuma ma ntɛm/res-low), 32 GB RAM a wɔhyɛ ho nkuran, ~35 GB disk; Windows anaa Linux.

## Nkrataa ahodoɔ a etwa sɛ yɛhyehyɛ

- Wɔ 720p / 20 ɛkwan so no RAM yɛ den sene VRAM; ɛnnyɛ yie RAM betumi agye afiri nyinaa.
- Sɛ wɔhwɛ nneɛma a ɛnnyɛ adwuma (sɛ nhwɛso no, mfoni 121) a, wɔhyehyɛ mu pɛpɛɛpɛ wɔ China README awiei.

## Adwumayɛ ho agyinatuo ne nkontaabu

[MIT](../../../LICENSE); nnwomasua mmobɔde yɛ wɔn akyerɛwfo a wɔhwɛ NOTICE ne docs/models.md

---

Sɛ wopɛ nsɛm pii a ɛfa screenshots ne documentation nyinaa ho a, hwɛ [Chinafo Akenkan a Wɔahyɛ no Fɛ](../../../README.md)

