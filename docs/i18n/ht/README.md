[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Sèl kote ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kote kote workflow ComfyUI ki te teste nan laptop 12 GB VRAM: 2 workflow text-to-image + 3 workflow text-to-video ak moun kote node ComfyUI - pas pèmèt node, tout twa model ak importe JSON.

## Karakteristik

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image mesye
- 02 Z-Image Turbo Fast: direk 1024² pou draft kompozisyon, ~24 s/image mesye
- Wan2.2 TI2V-5B video: 720p/20 etap ~8 min, 480p/16 etap ~3 min 40 s, 720p/6 etap + Turbo LoRA ~3 min 25 s
- Text-to-video par defaut; dekòt LoadImage pou chengye nan image-to-video. Dekode VAE a kote genyen mèt pèmèt redukti utilizasyon VRAM
- Pase resumable pèmèt downlòd model ak temps mesye (pas estimasyon)

## Kòmanse rapid

Downlòd model: ZTP*Z (~35 GB di ModelScope, resumable)
Kòpi fayel JSON den ZTP*Z nan `<ComfyUI>/user/default/workflows/`, refresch l'interfez web ak ouvri via Workflow → Browse Workflows
Pou T2I, modifye prompt pozitif; pou T2V, deskiye mouvman kamera (par exemple 'pan horizontal lent')
Poul image-to-video, pres Ctrl+B nan LoadImage dwe 'image-to-video' pou dekòt l ak uplòd fwa prwen

## Rechèch

ComfyUI 0.34.0+, 12 GB VRAM (8 GB genyen pou vèlit/low-res), 32 GB RAM rekomend, ~35 GB diske; Windows ou Linux

## Nòt

- A 720p / 20 etap, mèt RAM genyen plis tan VRAM; RAM insufisyan kapab fè tout mache fèk
- Konfigurasyon ki fèk nan run (par exemple 121 frame) genyen dokumentasyon honnet nan pèmèt kreyòl README chinois

## Lisans & Kredi

[MIT](../../../LICENSE); kòpriwòt modyel a te pèmèt nan yon publikat ki reyèl, jwenn NOTIS ak docs/models.md.

---

Pou plis detay, ekran ak dokiman konplè, gade [README Chinwa Senplifye konplè](../../../README.md)

