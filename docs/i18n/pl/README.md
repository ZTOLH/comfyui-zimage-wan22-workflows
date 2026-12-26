[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Pakiet workflow ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Zestaw workflow ComfyUI faktycznie przetestowanych na laptopie z 12 GB VRAM: 2 text-to-image + 3 text-to-video, wykorzystujące wyłącznie rdzeniowe węzły ComfyUI — bez pakietów custom nodes, wystarczy pobrać modele i zaimportować JSON.

## Główne funkcje

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/obraz zmierzone
- 02 Z-Image Turbo Fast: bezpośrednio 1024² do szkiców kompozycji, ~24 s/obraz zmierzone
- 03/04/05 filmy Wan2.2 TI2V-5B: 720p/20 kroków ~8 min, 480p/16 kroków ~3 min 40 s, 720p/6 kroków + Turbo LoRA ~3 min 25 s
- Domyślnie text-to-video; wyłącz bypass LoadImage, aby przejść na image-to-video. Kafelkowe dekodowanie VAE obniża zużycie VRAM
- Zawiera skrypt pobierania modeli z wznawianiem oraz rzeczywiście zmierzone czasy (nie szacunki)

## Szybki start

Pobierz modele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB z ModelScope, z wznawianiem).
Skopiuj pliki JSON z `workflows/` do `<ComfyUI>/user/default/workflows/`, odśwież interfejs i otwórz przez Workflow → Browse Workflows.
Dla T2I wystarczy edytować prompt pozytywny; dla T2V opisz też ruch kamery (np. 'slow horizontal pan').
Dla image-to-video naciśnij Ctrl+B na LoadImage w grupie 'image-to-video', aby zdjąć bypass i wgrać pierwszą klatkę.

## Wymagania systemowe

ComfyUI 0.34.0+, 12 GB VRAM (8 GB wystarczy dla szybkich/niższych rozdzielczości), zalecane 32 GB RAM, ~35 GB dysku; Windows lub Linux.

## Uwagi

- Przy 720p / 20 krokach pamięć systemowa jest ciaśniejsza niż VRAM; brak RAM może zamrozić całą maszynę.
- Konfiguracje, które nie zadziałały (np. 121 klatek), są uczciwie opisane na końcu chińskiego README.

## Licencja i autorstwo

[MIT](../../../LICENSE); prawa autorskie do modeli należą do ich wydawców, zob. NOTICE i docs/models.md.

---

Szczegóły, zrzuty ekranu i uwagi techniczne znajdziesz w [Pełna dokumentacja po chińsku](../../../README.md)

