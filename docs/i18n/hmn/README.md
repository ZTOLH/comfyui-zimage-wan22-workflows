[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V yog ib qho kev pab cuam uas ua haujlwm nrog cov ntaub ntawv ntawm lub computer.

Ib qho kev sau ntawm ComfyUI cov txheej txheem ua haujlwm uas tau sim hauv lub laptop 12 GB VRAM: 2 cov ntawv-rau-dav duab + 3 cov lus-rau video workflows siv tsuas yog ComfyIU core nodes — tsis muaj tus kheej node packs, cia li rub tawm cov qauv thiab import JSON.

## Cov yam ntxwv

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: ncaj qha 1024² rau kev tsim cov ntawv draft, ~24 s/image ntsuas
- 03/04/05 Wan2.2 TI2V-5B yeeb yaj duab: 720p / 20 kauj ruam ~8 min, 480p/16 kauj vab ~3 min 40 s, 710p + Turbo LoRA ~3min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to -video. Tiled VAE decoding lowers VRAM use
- Ntxiv rau resumable model download script thiab qhov tseeb ntsuas lub sij hawm (tsis yog kev kwv yees)

## Ntxiv mus

Nqa cov qauv: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB los ntawm ModelScope, rov qab ua haujlwm).
Copy JSON ntaub ntawv los ntawm `workflows/` mus rau hauv `<ComfyUI>/user/default/workflows/`, refresh lub web UI thiab qhib via Workflow → Browse Workflows.
Rau T2I tsuas yog hloov kho qhov zoo tshaj plaws; rau T2V kuj piav qhia lub koob yees duab kev txav (xws li 'ntawm sab nraud').
Rau cov duab mus rau video, nias Ctrl+B ntawm LoadImage hauv 'image-to-video' pawg kom unbypass nws thiab upload ib tug thawj frame.

## Cov kev xav tau

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ua haujlwm rau kev ceev / qis-res), 32 GB RAM pom zoo, ~35 GB disk; Windows lossis Linux.

## Nqe

- Nyob rau hauv 720p / 20 kauj ruam system RAM yog tighter dua VRAM; tsis txaus RAM yuav freeze tag nrho lub tshuab.
- Cov kev teeb tsa uas tsis ua haujlwm (xws li 121 cov duab) yog sau tseg ncaj qha rau thaum kawg ntawm Chinese README.

## Daim ntawv tso cai & Credits

[MIT](../../../LICENSE); cov qauv ntawv sau cai yog ntawm lawv tus kheej, saib NOTICEE thiab docs/models.md.

---

Rau ntau yam ntxiv, screenshots thiab tag nrho cov ntaub ntawv, saib [Full Simplified Chinese README](../../../README.md)

