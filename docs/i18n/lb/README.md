[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Eng Sammlung vu ComfyUI Workflows huet tatsächlech op engem 12 GB VRAM Laptop getest: 2 Text-zu-Bild + 3 Text-zu -Video Workflows mat nëmmen ComfyUI Kernknoten ⁇ keng personaliséiert Node Packs, just d'Modeller eroflueden an den JSON importéieren.

## Features

- 01 Z-Image Turbo Qualitéit: 10242 → latente 1,5× → nei Proben → RealESRGAN 4× → 30722, ~57 s/Bild gemessen
- 02 Z-Image Turbo Fast: direkt 10242 fir Kompositiounsentwürfe, ~ 24 s/Bild gemessen
- 03/04/05 Wan2.2 TI2V-5B Videoen: 720p/20 Schrëtt ~8 min, 480p/16 Schrëtt~3 min 40 s, 720p/6 Schrëtt + Turbo LoRA ~3 min 25 s
- Text-zu-Video als Standard; LoadImage ze umellen fir op Bild-zu-Videoe ze wiesselen. Tilt VAE Decoding reduzéiert VRAM Benotzung
- Ëmgehéiert resuméierbar Modell Downloadscript an tatsächlech gemessene Timings (net Schätzungen)

## Schnell Start

Download Modeller: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB vu ModelScope, resuméiert).
Kopéiert JSON Dateien aus `workflows/` op `<ComfyUI>/user/default/workflows/`, erfëllt d'Web UI an opgemaach duerch Workflow → Browse Workflows.
Fir T2I einfach de positiven Ufuerderungsbewegung ze redigéieren; fir T2V och d'Bewegung vun der Kamera (zB "langs horizontal pan").
Fir Bild-zu-Video, drécke Ctrl+B op LoadImage an der 'Bild-zu-Videoband' Grupp fir et ze entlaaschten an e éischte Frame eropzelueden.

## D'Erfuerderunge

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funktionnéiert fir séier / niddereg Auflösung), 32 GB RAM recommandéiert, ~ 35 GB Disk; Windows oder Linux.

## Notzen

- Bei 720p / 20 Schrëtt System RAM ass méi strikt wéi VRAM; onzureichend RAM kann d'ganz Maschinn frëschen.
- D'Konfiguratiounen, déi net ausgefouert sinn (z.B. 121 Frameer), ginn am Schluss vum chinesesche README éierlech dokumentéiert.

## Lizenz & Kreditt

[MIT](../../../LICENSE); Modellrechter gehéieren zu hire jeweilige Verlag, kuckt NOTICE an docs/models.md.

---

Fir méi Detailer, Screenshots an komplett Dokumentatioun kuckt [FULL Vereinfacht chinesesch README](../../../README.md)

