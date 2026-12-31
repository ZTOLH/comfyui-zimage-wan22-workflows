[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Eng Sammlung vu ComfyUI Workflows déi tatsächlech op engem 12 GB VRAM Laptop getest goufen: 2 Text-zu-Bild + 3 Text-zu-Video Workflows mat nëmmen ComfyUI Kärnoden - keng personaliséiert Node Packs, luet just d'Modeller erof an importéiert den JSON.

## Features

- 01 Z-Image Turbo Qualitéit: 1024² → latent 1,5× → Resample → RealESRGAN 4× → 3072², ~57 s/Bild gemooss
- 02 Z-Image Turbo Fast: direkt 1024² fir Kompositiounsdraft, ~24 s/Bild gemooss
- 03/04/05 Wan2.2 TI2V-5B Videoen: 720p/20 Schrëtt ~8 min, 480p/16 Schrëtt ~3 min 40 s, 720p/6 Schrëtt + Turbo LoRA ~3 min 25 s
- Text-zu-Video par défaut; unbypass LoadImage fir op Bild-zu-Video ze wiesselen. Tiled VAE Decoding senkt VRAM Notzung
- Ëmfaasst resumable Modell Download Skript a richteg gemoossene Timings (net Schätzungen)

## Schnell Start

Download Modeller: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB vum ModelScope, resumable).
Kopéiert JSON Dateien vun `workflows/` an `<ComfyUI>/user/default/workflows/`, erfrëscht de Web UI an oppen iwwer Workflow → Browst Workflows.
Fir T2I änneren just déi positiv Ufro; fir T2V beschreiwen och Kamera Bewegung (zB 'lues horizontal Pan').
Fir Bild-zu-Video, dréckt Ctrl+B op LoadImage an der 'Bild-zu-Video'-Grupp fir et z'ënnergoen an en éischte Frame eropzelueden.

## D'Erfuerderunge

ComfyUI 0.34.0+, 12 GB VRAM (8 GB Wierker fir séier / niddereg-Resolutioun), 32 GB RAM recommandéiert, ~ 35 GB Scheif; Windows oder Linux.

## Notzen

- Bei 720p / 20 Schrëtt System RAM ass méi knapp wéi VRAM; net genuch RAM kann déi ganz Maschinn afréieren.
- Konfiguratiounen déi net lafen (zum Beispill 121 Rummen) sinn éierlech um Enn vun der Chinese README dokumentéiert.

## Lizenz & Kreditt

[MIT](../../../LICENSE); Model Copyright gehéieren zu hire jeeweilege Verëffentlechen, kuckt NOTICE an docs/models.md.

---

Fir méi Detailer, Screenshots an komplett Dokumentatioun kuckt [FULL Vereinfacht chinesesch README](../../../README.md)

