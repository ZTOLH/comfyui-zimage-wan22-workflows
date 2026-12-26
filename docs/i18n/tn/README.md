[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Pokano ya go tsamaya ga ditiro tsa ComfyUI e ne ya lekwa mo laptop ya 12 GB ya VRAM: 2 text-to-image + 3 text-to‐video workflows e dirisa fela comfyUI core nodes ⁇ no custom node packs, download the models and import the JSON.

## Dikarolo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: 10242 ka tlhamalalo go ya ka dikakanyo tsa thulaganyo, ~ 24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B dibidio: 720p/20 dikgato ~8 min, 480p/16 dikgato ~3 min 40 s, 720p/6 dikgato + Turbo LoRA ~3 min 25 s
- Text-to-video ka fa tlase ga maemo; tlogela LoadImage go ya kwa setshwantshong-to-vedio. Tiled VAE decoding e fokotsa tiriso ya VRAM
- E akaretsa dikwalo tsa go latlhela modelo o o ka tsosiwang gape le dinako tse di lekantsweng tsa mmatota (e seng ditebogo)

## Simolola ka Bonako

Go latlha dikai: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB go tswa kwa ModelScope, e ka tsosiwang gape).
Kopitsa difaele tsa JSON go tswa kwa `workflows/` go ya kwa `<ComfyUI>/user/default/workflows/`, tsosolosa web UI mme o bule ka Workflow → Browse Workflows.
Mo go T2I o ka nna wa fetola fela poeletso e e siameng; mo go T2V gape tlhalosa motsamao wa khamera (mohlala, "pan slow horizontal").
Fa o batla go bona setshwantsho go ya bidiong, tobetsa Ctrl+B mo LoadImage mo setlhopheng sa 'image-to-video' gore o se ka wa e feta mme o kgone go tsenya setshwantsho sa ntlha.

## Ditlhokego

ComfyUI 0.34.0+, 12 GB VRAM (8 GB e bereka mo go potlakileng/go le kwa tlase), 32 GB RAM e e kgothalediwang, diseke ya ~35 GB; Windows kgotsa Linux.

## Dintlha

- Fa thulaganyo ya 720p / 20 e le thata go feta VRAM; fa e se na RAM e e lekaneng, motšhine otlhe o ka tsidifala.
- Dithulaganyo tse di neng tsa palelwa ke go dira (sekao, difereime di le 121) di kwadilwe ka boikanyegi kwa bokhutlong jwa README ya Se-China.

## Laesense & Dikadimo

[MIT](../../../LICENSE); ditshwanelo tsa go dira modelo di tswa kwa bagatising ba tsone, bona KGANG le docs/models.md.

---

Go bona dintlha tse di oketsegileng, ditshwantsho tsa sekirini le ditokomane tsotlhe, bona [KGAOLO YA BOITHUTLHOGANYO YA Se-China e e Tletseng](../../../README.md)

