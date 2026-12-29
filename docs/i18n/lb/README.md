[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

E Sammlung vun ComfyUI Workflows, déi wäert an e 12 GB VRAM Laptop testéiert sinn: 2 Text-zu-Bild + 3 Text-zu-Video Workflows, d'wëssenschaft nur ComfyUI Core Nodes benotzt — kee custom Node Packs, einfach d'Modelle downloadéieren an d'JSON importéieren.

## Features

- 01 Z-Image Turbo Qualité: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/bild gemessen
- 02 Z-Image Turbo Schnell: direkt 1024² fir Kompositionsentwürfe, ~24 s/bild gemessen
- 03/04/05 Wan2.2 TI2V-5B Videos: 720p/20 Schritte ~8 Min, 480p/16 Schritte ~3 Min 40 S, 720p/6 Schritte + Turbo LoRA ~3 Min 25 S
- Text-zu-Vidéou standard; deaktivéiert LoadImage fir Übergang zu Bild-zu-Vidéou. Tiled VAE Decoding vun der VRAM-Verbrauch
- Enschlëscht resumierbaare Modell-Download-Skript an real gemessene Zeiten (kei Schätzungen)

## Schnell Start

Modell downloaden: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB vun ModelScope, resumierbar)
JSON-Dateien aus `workflows/` ins `<ComfyUI>/user/default/workflows/` kopieren, Web-UI aktualiséieren an d'Workflow → Browse Workflows öffnen
fir T2I einfach d'positive Prompt ännern; fir T2V och Kamera-Bewegung beschreven (z. B. „langsame horizontale Bewegung“)
fir Bild-zu-Vidéou, dréi Ctrl+B an LoadImage an der Grupp "Bild-zu-Vidéou" fir deaktivéieren an d'Erste Frame hochladen

## D'Erfuerderunge

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funkt fir schnell/low-res), 32 GB RAM empfohlen, ~35 GB Festplatte; Windows oder Linux

## Notzen

- an 720p / 20 Schritte is d'Gesamtsystem-RAM enger als VRAM; mëttelndes RAM kann d'Ganze Maschyn verstopfen
- Konfigurationen, déi net läsche (z. B. 121 Frames) sinn ehrlich an der End vun der chineseschen README dokumentéiert

## Lizenz & Kreditt

[MIT](../../../LICENSE); d'Copyright vun Modellen gehéieren den Respektiv Verleger, vun NOTICE an docs/models.md.

---

Fir méi Detailer, Screenshots an komplett Dokumentatioun kuckt [FULL Vereinfacht chinesesch README](../../../README.md)

