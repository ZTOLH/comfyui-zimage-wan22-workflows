[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ẹ̀rẹ̀ ọ̀pọ̀lẹ́ ọ̀pọ̀lẹ́ ọ̀pọ̀lẹ

## Àwọn Àmì

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 1024² for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Tíkì ààwò tí ẹlẹ̀; ọ̀rì ọ̀rì LoadImage ọ̀rì ẹlẹ̀ ẹ̀rì ẹ̀rì. VAE àwọn àwọn ọ̀rì ọ̀rì ẹ̀rì ẹ̀rì VRAM
- Àwọn àwọn ẹlẹ̀ ẹ̀rì ẹ̀rì, àwọn àwọn ẹlẹ̀ ẹ̀rì ẹ̀rì (ẹ̀rì ẹ̀rì)

## Ẹsẹ̀kẹsẹ̀ Yí Iṣẹ́ Dání

Download models: ZTP*Z (~35 GB from ModelScope, resumable).
Copy JSON files from `workflows/` into `<ComfyUI>/user/default/workflows/`, refresh the web UI and open via Workflow → Browse Workflows.
For T2I just edit the positive prompt; for T2V also describe camera movement (e.g. 'slow horizontal pan').
For image-to-video, press Ctrl+B on LoadImage in the 'image-to-video' group to unbypass it and upload a first frame.

## Àwọn Ohun Tí A Nílò

ComfyUI 0.34.0+, 12 GB VRAM (8 GB works for fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Àwọn àlàyé

- At 720p / 20 steps system RAM is tighter than VRAM; insufficient RAM can freeze the whole machine.
- Configurations that failed to run (e.g. 121 frames) are documented honestly at the end of the Chinese README.

## Ètò àti Àǹfààní

[MIT](../../../LICENSE); àwọn kòmòlú ọ̀rì tí ọ̀pàlẹ̀ ni omo, àwọn àwọn àwọn ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀, ọ̀rì tí ọ̀pàlẹ̀

---

Fún ìsọfúnni síwájú sí i, àwọn àwòrán àpapọ̀ àti ìwé tó kún fún ẹ̀rí, wo [ÀWỌN Ẹ̀SÍ TÓ WÒ DÁKÙTÚ Lórí èdè Ṣáínà](../../../README.md)

