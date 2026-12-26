[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · **Svenska** · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI-workflowpaket · Z-Image Turbo T2I + Wan2.2 5B T2V

En samling ComfyUI-workflows faktiskt testade på en bärbar dator med 12 GB VRAM: 2 text-to-image + 3 text-to-video med endast ComfyUI-kärnnoder — inga anpassade nodpaket, bara ladda ned modeller och importera JSON.

## Huvudfunktioner

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/bild uppmätt
- 02 Z-Image Turbo Fast: direkt 1024² för kompositionsutkast, ~24 s/bild uppmätt
- 03/04/05 Wan2.2 TI2V-5B-videor: 720p/20 steg ~8 min, 480p/16 steg ~3 min 40 s, 720p/6 steg + Turbo LoRA ~3 min 25 s
- Som standard text-to-video; ta bort bypass på LoadImage för image-to-video. Rutnätad VAE-avkodning minskar VRAM-användningen
- Innehåller återupptagbart nedladdningsskript för modeller och verkligt uppmätta tider (inte uppskattningar)

## Snabbstart

Ladda ned modeller: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB från ModelScope, återupptagbart).
Kopiera JSON-filer från `workflows/` till `<ComfyUI>/user/default/workflows/`, uppdatera webbgränssnittet och öppna via Workflow → Browse Workflows.
För T2I räcker det att ändra positiv prompt; för T2V beskriv även kamerarörelse (t.ex. 'slow horizontal pan').
För image-to-video tryck Ctrl+B på LoadImage i gruppen 'image-to-video' för att ta bort bypass och ladda upp en första bild.

## Systemkrav

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fungerar för snabba/lågupplösta lägen), 32 GB RAM rekommenderas, ~35 GB disk; Windows eller Linux.

## Anteckningar

- Vid 720p / 20 steg är systemminnet trängre än VRAM; otillräckligt RAM kan frysa hela datorn.
- Konfigurationer som inte kördes (t.ex. 121 bilder) dokumenteras ärligt i slutet av den kinesiska README.

## Licens och erkännanden

[MIT](LICENSE); modellernas upphovsrätt tillhör respektive utgivare, se NOTICE och docs/models.md.

---

Alla detaljer, skärmbilder och tekniska anteckningar finns i [Fullständig kinesisk dokumentation](README.md)

