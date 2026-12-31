[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Pokello ya ComfyUI workflows ha e le hantle lekoa ka 12 GB VRAM laptop: 2 mongolo-to-setshwantsho + 3 mongolo-ho-video workflows sebelisa feela ComfyUI konokono nodes ⁇ ha ho tloaelo node dipakete, feela thowuni dikai le kenya JSON.

## Dikarolo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 dikgato ~8 min, 480p/16 dikgato ~3 min 40 s, 720p/6 dikgato + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage go fetogela mo setshwantshong-go-bidio. Tiled VAE decoding e fokotsa tiriso ya VRAM
- E akaretsa resumable model download script le real measured timings (e seng dikakanyo)

## Simolola ka Bonako

Tsenya dimotlelara: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB go tswa ModelScope, resumable).
Kopa difaele tsa JSON go tswa mo `workflows/` go ya mo `<ComfyUI>/user/default/workflows/`, tlhabolola web UI mme o bule ka Workflow → Browse Workflows.
Go T2I fetola fela molaetsa o o siameng; go T2V tlhalosa gape le motsamao wa khamera (sekao: 'slow horizontal pan').
Fa o batla go tsenya setshwantsho mo bidiong, tobetsa Ctrl+B mo LoadImage mo setlhopheng sa 'image-to-video' gore o se ka wa e dirisa mme o tsenye foreimi ya ntlha.

## Ditlhokego

ComfyUI 0.34.0+, 12 GB VRAM (8 GB e dira ka lebelo le le kwa tlase), 32 GB RAM e a kgothalediwa, ~35 GB disk; Windows kgotsa Linux.

## Dintlha

- Ka 720p / 20 dikgato tsa thulaganyo RAM e tshesane go feta VRAM; RAM e e sa lekaneng e ka dira gore motšhine otlhe o se ka wa bereka.
- Ditlhophiso tse di neng tsa palelwa ke go dira (sekao, 121 ya ditshwantsho) di kwadilwe ka boikanyego kwa bokhutlong jwa Chinese README.

## Laesense & Dikadimo

[MIT](../../../LICENSE); ditshwanelo tsa bobegakgang jwa dimotlelara ke tsa bagatisi ba bone, bona TEMOSO le docs/models.md.

---

Go bona dintlha tse di oketsegileng, ditshwantsho tsa sekirini le ditokomane tsotlhe, bona [KGAOLO YA BOITHUTLHOGANYO YA Se-China e e Tletseng](../../../README.md)

