[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Tlālācameliztli — Z-Image Turbo + Wan2.2 5B

12 GB VRAM laptop tlālticpac tlachīcahuiliztli ComfyUI tlālācameliztli: ome text-to-image + eyi text-to-video, mochi core node, custom plugin ayac; model xictlāltili auh JSON xictlāltili.

## Tlālācictlōz

- 01 Z-Image Turbo Quality: 1024² → latent upscale → RealESRGAN 4× → 3072², ~57 s/imagen
- 02 Z-Image Turbo Fast: 1024² tlālticpac, ~24 s/imagen
- 03/04/05 Wan2.2 TI2V-5B: 720p 20 step ~8 min, 480p 16 step ~3 min 40 s, 720p 6 step + Turbo LoRA ~3 min 25 s
- Default text-to-video; LoadImage bypass xictlapīz image-to-video; VAE tlapīpitzaliztli VRAM tlatlāliztli
- Resume tlāltiliztli script auh mōztlapōhualiztli tlālticpac tlāpōhualiztli

## Tlapēhualiztli Tlahuīc

Model xictlāltili: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope, resume).
`workflows/` JSON `<ComfyUI>/user/default/workflows/` xictlāzquili, refresh auh Workflow → Browse Workflows tlālticpac xictlāpāqui.
Text-to-image tlālticpac prompt xictlapatlāli; video tlālticpac camera tlāliztli xictlācuilo.
Image-to-video tlālticpac Ctrl+B xictlāmaztlāli LoadImage bypass xictlapīz auh achto tlapictli xictlāltili.

## Tlanēquiliztli

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fast/low-res), 32 GB RAM, ~35 GB disk; Windows / Linux.

## Tlālācictlāliztli

- 720p 20 step tlālticpac RAM VRAM cheye tlācahuac; RAM ayac system tlatlācēni.
- Ayac tlamācehuiliztli tlamachiliztli (121 frame) Chīnamēca amatl sheshe tlālticpac tlāliztli.

## Tlācēliliztli auh Tlāzcāliztli

[MIT](../../../LICENSE); model tlālticpac inte autores, NOTICE auh docs/models.md xictlachiya.

---

Tlāhuel tlamatiliztli, tlapictli auh mōztlapōhuiliztli, xictlachiya: [Mērōtlāca Chīnamēca README](../../../README.md)

