[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Ko e ngaahi fakangatangata ko 'eni ʻoku kau ki he Z-Image Turbo T2I + Wan2.2 5B T2V

Ko e ngaahi me'a fakangatangata 'o ComfyUI workflows teʻeki ke vakai ki he 12 GB VRAM laptop: 2 text-to-image + 3 text-video workflow using only Comfyui core nodes — no custom node packs, download the models and import the JSON.

## Faka'aonga'i

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: faka'aonga'i 'a e 1024² ke fai ha ngaahi fokotu'utu'u, ~24 s/image
- 03/04/05 Wan2.2 TI2V-5B ngaahi fakamatala: 720p/20 ngaahi meʻa faka'aonga'i ~8 min, 480p /16 ngaahi me'a faka 'uhinga ~3 min 40 s, 710p + Turbo LoRA ~3min 25 s
- Teki-ke he vitiō ʻi heʻene faka'aonga'i; unbypass LoadImage ke vahevahe ki he vitio-ki-e-pitipita. Ko e decoding VAE tiled kuo to'o mei ai e ngaahi me'a 'oku ngaue ki ai VRAM
- Ko e ngaahi me'a kotoa pe 'oku fakakau ki ai ha script download mo e taimi te ke ma'u (ʻikai ko e tataki)

## Fakahingoa ʻo e Faʻahinga

Fakasi'isi'i e ngaahi tu'unga: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB mei ModelScope, fakakau atu).
Ko e ngaahi fa'ahinga 'o e `workflows/` JSON mei `<ComfyUI>/user/default/workflows/` he ki he Z TP1Z, fakasi'isi'i e web UI mo ha'u ke fokotu'u via Workflow → Browse Workflows.
Ki he T2I ke faka'aonga'i e fekau lelei; ki he T1V, vakai foki ki he ngaahi me'a 'oku hoko (e.g. 'slow horizontal pan').
Ki he image-to-video, faka'aonga'i Ctrl+B ki LoadImage 'i he kau tangata 'image-to video' ke tukuaki'i ai mo e fokotu'u ha frame.

## Requirements

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ke ngāue ai ki he vave/matala-res), 32 GB RAM fekau'aki, ~35 GB disk; Windows pe Linux.

## Fakahinohino

- ʻI he 720p / 20 ngaahi founga ngaue, ko e RAM kuo maʻu ai ha tu'unga lahi ange ki he VRAM; 'oku lava ke fakahu atu e me'angaue kotoa pē mei he RAM.
- Ko e configurations 'oku nau faifai pe ke hoko (e.g. 121 frame) kuo fokotu'u lelei ia ki he tu'unga ʻo e README Chinese.

## Laiseni mo e ngaahi totongi

[MIT](../../../LICENSE); ko e ngaahi tu'utu'uni 'o e taha kuo nau fokotu'u ki he kau faifekau, vakai NOTICE mo docs/models.md.

---

ʻI he ngaahi fakamatala lahi ange, screenshots mo e ngaahi tohi ngāue kotoa pē, vakai ki [Full Simplified Chinese README](../../../README.md)

