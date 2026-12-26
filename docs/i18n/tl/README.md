[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Koleksyon ng mga ComfyUI workflow na aktwal na nasubok sa 12 GB VRAM laptop: 2 text-to-image + 3 text-to-video gamit lamang ang core nodes ng ComfyUI — walang custom node packs, i-download lamang ang mga modelo at i-import ang JSON.

## Mga Pangunahing Tampok

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/image na sukat
- 02 Z-Image Turbo Fast: diretso 1024² para sa composition drafts, ~24 s/image na sukat
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Default na text-to-video; i-unbypass ang LoadImage para lumipat sa image-to-video. Ang tiled VAE decoding ay nagpapababa ng VRAM
- May kasamang resumable model download script at tunay na sukat ng oras (hindi estimates)

## Mabilis na Pagsisimula

I-download ang mga modelo: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB mula sa ModelScope, maaaring ipagpatuloy).
Kopyahin ang mga JSON file mula sa `workflows/` patungong `<ComfyUI>/user/default/workflows/`, i-refresh ang web UI at buksan sa Workflow → Browse Workflows.
Para sa T2I i-edit lamang ang positive prompt; para sa T2V ilarawan din ang galaw ng camera (hal. 'slow horizontal pan').
Para sa image-to-video pindutin ang Ctrl+B sa LoadImage sa 'image-to-video' group para i-unbypass at mag-upload ng unang frame.

## Mga Kinakailangan sa System

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ay gumagana para sa mabilis/mababang resolusyon), 32 GB RAM inirerekomenda, ~35 GB disk; Windows o Linux.

## Mga Tala

- Sa 720p / 20 steps mas mahigpit ang system RAM kaysa VRAM; ang kakulangan ng RAM ay maaaring mag-freeze sa buong makina.
- Ang mga configuration na hindi tumakbo (hal. 121 frames) ay tapat na nakadokumento sa dulo ng Chinese README.

## Lisensya at Kredito

[MIT](../../../LICENSE); ang copyright ng mga modelo ay pag-aari ng respective publishers, tingnan ang NOTICE at docs/models.md.

---

Para sa buong detalye, screenshot at teknikal na tala, tingnan ang [Buong dokumentasyong Tsino](../../../README.md)

