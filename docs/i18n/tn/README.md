[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Pokello ya ComfyUI workflows ha e le hantle lekoa ka 12 GB VRAM laptop: 2 mongolo-ho-setshwantsho + 3 mongolo-ho-video tshebetso sebedisa feela ComfyUI konokono dinoutu - ha ho na setso node diphuthelwana, feela jarolla dikai le reka JSON.

## Dikarolo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image e e lekantsweng
- 02 Z-Image Turbo Fast: 10242 e tlhamaletse go dira di drafts tsa composition, ~ 24 s/setshwantsho se se lekantsweng
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 dikgato ~8 min, 480p/16 dikgato ~3 min 40 s, 720p/6 dikgato + Turbo LoRA ~3 min 25 s
- Go kwala go ya bidiong ka fa o e beileng; tlosa LoadImage gore o fetole go nna setshwantsho go ya bidio. Tiled VAE decoding e fokotsa tiriso ya VRAM
- E akaretsa resumable model download script le real measured timings (e seng dikakanyo)

## Simolola ka Bonako

Go itseela dimotlelara: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB go tswa ModelScope, e ka busetswa).
Kopa difaele tsa JSON go tswa mo `workflows/` go ya kwa `<ComfyUI>/user/default/workflows/`, tlhabolola web UI mme o bule ka Workflow → Browse Workflows.
Fa e le ka T2I fetola fela molaetsa o o siameng; fa e le kaT2V tlhalosa gape motsamao wa khamera (sekao: 'go tsamaya ka bonya mo go tsepameng').
Fa o batla go fetola setshwantsho gore e nne bidio, tobetsa Ctrl+B mo setlhopheng sa 'LoadImage' mo setlhopheng se se reng 'image-to-video' go dira gore o se ka wa tlhola o e dirisa le go tsenya foreimi ya ntlha.

## Ditlhokego

ComfyUI 0.34.0+, 12 GB VRAM (8 GB e dira mo go fast/low-res), 32 GB RAM e a buelelwa, ~35 GB disk; Windows kgotsa Linux.

## Dintlha

- Ka 720p / 20 dikgato tsa thulaganyo RAM e thata go feta VRAM; RAM e e sa lekaneng e ka dira gore motšhini otlhe o nne le serame.
- Dithulaganyo tse di neng tsa palelwa ke go dira (sekao, 121 ya ditshwantsho) di kwadilwe ka boikanyego kwa bokhutlong jwa Chinese README.

## Laesense & Dikadimo

[MIT](../../../LICENSE); ditshwanelo tsa go dira dikao ke tsa bagatisi ba bone, bona TEMOSO le docs/models.md.

---

Go bona dintlha tse di oketsegileng, ditshwantsho tsa sekirini le ditokomane tsotlhe, bona [KGAOLO YA BOITHUTLHOGANYO YA Se-China e e Tletseng](../../../README.md)

