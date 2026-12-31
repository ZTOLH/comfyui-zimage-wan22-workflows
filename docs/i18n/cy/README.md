[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Yn gyfrif o gweithredu ComfyUI a gweithredu ar gyfer y 12 GB VRAM laptop: 2 gweithredu text-to-image a 3 gweithredu text-to-video, yn ddefnyddio'r nodau ar gyfer ComfyUI, nid y gweithredu ar gyfer nodau, ac mae'n gweithredu i ddod o'r model a gweithredu y JSON.

## Mae'r nodweddion

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 1024² for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Textiad i video yn y ddechrau; dychwelyd LoadImage i gynnal y ffordd image i video. Ddod o'r VAE yn rai a gafodd ymddangos ar gyfer VRAM
- Ffyrdd yw y gweithredu model am y gweithredu a chyflwr y gweithredu (nac yn ymddangos)

## Dechreuad cyflym

Gwnewch y modelau: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB o ModelScope, gyflwr y gweithredu).
Gwnewch y ffeiliau JSON o `workflows/` i `<ComfyUI>/user/default/workflows/`, newid y weithredu web ac ddydd y gweithredu yn Workflow → Browse Workflows.
Yn y ffordd T2I, gwasna'r gweithredu cyfres; yn y ffordd T2V, gwasna'r gweithredu ar gyfer y gweithredu (er y gallai fod yn "slow horizontal pan").
Yn y ffordd image i video, dychwelyd Ctrl+B ar LoadImage yn y gweithredu 'image-to-video' i dychwelyd y gweithredu ac ymddangos y ffyrdd rhag y gweithredu.

## Gofynion

ComfyUI 0.34.0+, 12 GB VRAM (8 GB yn gweithio ar gyfer ffordd/low-res), 32 GB RAM yn ddefnyddio, ~35 GB dis; Windows neu Linux.

## Nodynnau

- Yn y ffordd 720p / 20 steps, mae'r RAM o'r system yn gweithio yn ymddangos o'r VRAM; mae'r RAM yn gweithio yn ymddangos ar gyfer y gweithredu.
- Yn y ffordd y gweithredu a chyflwr (er y gallai fod yn 121 ffyrdd) yn ddefnyddio yn y ddechrau Cymraeg.

## Cyfarwydded & Credyd

[MIT](../../../LICENSE); mae'r copyrightau o fewn y model yn gynharach i'r gyfrifwyr, gweld NOTICE ac docs/models.md.

---

Am fwy o fanylion, lluniau sgrin a chyfrifydrwydd llawn, gweler y [Ystyr geiriau:](../../../README.md)

