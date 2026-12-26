[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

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

[MIT](LICENSE); Modellrechte liegen bei den jeweiligen Herausgebern, siehe NOTICE und docs/models.md.

---

Alle Details, Screenshots und technische Hinweise finden Sie in [Vollständige chinesische Dokumentation](README.md)
