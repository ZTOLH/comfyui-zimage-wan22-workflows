[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V

Una raccolta di flussi di travagliu ComfyUI effettivamente testati nantu à un laptop VRAM da 12 GB: 2 flussi testu-à-imaghjini + 3 flussi testi-à video chì utilizanu solu i nodi principali di ComfyIU — nisun pacchettu nodu persunalizatu, basta scaricà i mudelli è importà u JSON.

## Carattiristichi

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: diretta à 1024² pi bozze di cumposizioni, ~24 s/imaggini misurata
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p /16 steps ~3 min 40 s, 710p + Turbo LoRA ~3min 25 s
- Testu-a-vidìu pi difettu; s'aggiusta LoadImage pi passari a l'imàgini-a -vidìo. La dicodifica VAE in piastrelli abbassa l'usu dâ VRAM
- Includi un script ripiattu di scaricà u mudellu è tempi misurati veri (non stimi)

## Avviu rapidu

Scaricate i mudelli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB da ModelScope, ripiglià).
Copia i fugliali JSON da `workflows/` in `<ComfyUI>/user/default/workflows/`, rinfriscà l'interfaccia web è apri via Workflow → Browse Workflows.
Pi T2I basta a canciari lu prompt positivu; pi T2V discrivi puru u muvimentu dâ càmara (p.e. 'panoramica orizzuntali lenta').
Pi l'imaggini-a-vidìu, primetti Ctrl+B supra CaricaImmaggini ntô gruppu "immaggini a vidìu" pi sguassàrila e caricari lu primu fotogramma.

## Riquisiti

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funziona per veloci/bassa-risoluzioni), 32 GB RAM raccomandatu, ~35 GB di discu; Windows o Linux.

## Note

- A 720p / 20 passi a RAM di u sistema hè più stretta cà VRAM; una RAM insufficiente pò congelare tutta a macchina.
- Li cunfigurazioni ca nun riesceru a correr (per esempiu, 121 frames) sunnu documentati onestamenti â fini di lu README cinisi.

## Licenza e crediti

[MIT](../../../LICENSE); i diritti di li mudelli appartennu a l'edituri rispettivi, vidi NOTICE e docs/models.md.

---

Pi cchiù dettagghi, screenshots e documentazzioni cumpleta, vidi u situ web di [README Cinisi Simplificatu Completu](../../../README.md)

