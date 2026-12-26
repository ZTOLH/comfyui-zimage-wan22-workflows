[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · **Deutsch** · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI-Workflow-Set · Z-Image Turbo T2I + Wan2.2 5B T2V

Eine Sammlung von ComfyUI-Workflows, erprobt auf einem Laptop mit 12 GB VRAM: 2 Text-zu-Bild- und 3 Text-zu-Video-Workflows, ausschließlich mit ComfyUI-Kernknoten — keine Custom Nodes, einfach Modelle laden und JSON importieren.

## Hauptfunktionen

- 01 Z-Image Turbo Quality: 1024² → latente Vergrößerung → RealESRGAN 4× → 3072², ~57 s/Bild gemessen
- 02 Z-Image Turbo Fast: direktes 1024² für Kompositionsentwürfe, ~24 s/Bild
- 03/04/05 Wan2.2 TI2V-5B: 720p/20 Schritte ~8 Min, 480p/16 Schritte ~3 Min 40 s, 720p/6 Schritte + Turbo LoRA ~3 Min 25 s
- Standardmäßig Text→Video; LoadImage-Bypass aufheben für Bild→Video. Kachel-VAE-Decoding senkt den VRAM-Bedarf
- Fortsetzbares Modell-Downloadskript und echte Messwerte statt Schätzungen

## Schnellstart

Modelle laden: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB von ModelScope, fortsetzbar).
JSON aus `workflows/` nach `<ComfyUI>/user/default/workflows/` kopieren, Weboberfläche aktualisieren und über Workflow → Browse Workflows öffnen.
Für T2I den positiven Prompt anpassen; für T2V auch die Kamerabewegung beschreiben (z. B. «langsame horizontale Schwenkbewegung»).
Für Bild→Video den Bypass von LoadImage in der Gruppe « 图生视频 » mit Ctrl+B aufheben und ein Startbild hochladen.

## Systemanforderungen

ComfyUI 0.34.0+, 12 GB VRAM (8 GB für schnelle/niedrigauflösende Modi), 32 GB RAM empfohlen, ~35 GB Speicher; Windows / Linux.

## Hinweise

- Bei 720p / 20 Schritten ist der Arbeitsspeicher kritischer als die VRAM; zu wenig RAM kann das ganze System einfrieren.
- Nicht lauffähige Konfigurationen (z. B. 121 Frames) werden am Ende der vollständigen chinesischen README ehrlich vermerkt.

## Lizenz und Nachweise

[MIT](../../../LICENSE); Modellrechte liegen bei den jeweiligen Herausgebern, siehe NOTICE und docs/models.md.

---

Alle Details, Screenshots und technische Hinweise finden Sie in [Vollständige chinesische Dokumentation](../../../README.md)
