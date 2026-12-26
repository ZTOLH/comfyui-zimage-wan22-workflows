[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · **Polski** · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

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

[MIT](LICENSE); prawa autorskie do modeli należą do ich wydawców, zob. NOTICE i docs/models.md.

---

Szczegóły, zrzuty ekranu i uwagi techniczne znajdziesz w [Pełna dokumentacja po chińsku](README.md)

