[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Eng Sammlung vu ComfyUI Workflows, déi tatsächlech op engem 12 GB VRAM Laptop getest goufen: 2 Text-ze-Bild + 3 Text-zu-Video Workflows mat nëmmen ComfyUI Kärknoten ⁇ keng personaliséiert Node Packs, just d'Modeller eroflueden an de JSON importéieren.

## Features

- 01 Z-Image Turbo Qualitéit: 10242 → latent 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / Bild gemooss
- 02 Z-Image Turbo Fast: direkt 10242 fir Kompositiounsprojeten, ~ 24 s / Bild gemooss
- 03/04/05 Wan2.2 TI2V-5B Videoen: 720p / 20 Schrëtt ~ 8 Minutten, 480p / 16 Schrëtt
- Text-zu-Video als Standard; unbypass LoadImage fir op Bild-ze-Video ze wiesselen.
- Ënner anerem Resuméierbar Modell Download-Skript a richteg gemoossene Timings (net Schätzungen)

## Schnell Start

Download Modeller: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB vu ModelScope, resuméierbar).
Kopéiert JSON Dateien aus `workflows/` an `<ComfyUI>/user/default/workflows/`, erfrëscht d'Web UI a mécht se iwwer Workflow op → Browse Workflows.
Fir T2I just de positiven prompt änneren; fir T2V och beschreiwen Kamera Bewegung (zB "langsamer horizontal Pan").
Fir Bild-zu-Video, dréckt Ctrl+B op LoadImage an der Grupp 'Bild-zu-video' fir et ze ëmgoen an en éischte Frame eropzelueden.

## D'Erfuerderunge

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funktionnéiert fir séier / niddereg Resolutioun), 32 GB RAM recommandéiert, ~ 35 GB Disk; Windows oder Linux.

## Notzen

- Bei 720p / 20 Schrëtt ass d'System RAM méi enk wéi VRAM; net genuch RAM kann déi ganz Maschinn fréieren.
- Konfiguratiounen, déi net ausgefouert goufen (z.B. 121 Frames) sinn am Ende vum chinesesche README korrekt dokumentéiert.

## Lizenz & Kreditt

[MIT](../../../LICENSE); d'Auteursrechter vun de Modeller gehéieren den jeweilegen Editeuren, kuckt NOTICE an docs/models.md.

---

Fir méi Detailer, Screenshots an komplett Dokumentatioun kuckt [FULL Vereinfacht chinesesch README](../../../README.md)

