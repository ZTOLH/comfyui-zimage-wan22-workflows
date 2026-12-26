[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · **Dansk** · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI-workflowpakke · Z-Image Turbo T2I + Wan2.2 5B T2V

En samling ComfyUI-workflows reelt testet på en bærbar med 12 GB VRAM: 2 text-to-image + 3 text-to-video med udelukkende ComfyUI-kernennoder — ingen brugerdefinerede nodepakker, bare download modeller og importer JSON.

## Hovedfunktioner

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/billede målt
- 02 Z-Image Turbo Fast: direkte 1024² til kompositionsskitser, ~24 s/billede målt
- 03/04/05 Wan2.2 TI2V-5B-videoer: 720p/20 trin ~8 min, 480p/16 trin ~3 min 40 s, 720p/6 trin + Turbo LoRA ~3 min 25 s
- Som standard text-to-video; fjern bypass på LoadImage for image-to-video. Flisebaseret VAE-dekodning sænker VRAM-forbruget
- Inkluderer genoptageligt modeldownloadscript og faktisk målte tider (ikke estimater)

## Hurtig start

Download modeller: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB fra ModelScope, genoptageligt).
Kopiér JSON-filer fra `workflows/` til `<ComfyUI>/user/default/workflows/`, opdatér webgrænsefladen og åbn via Workflow → Browse Workflows.
For T2I er det nok at redigere den positive prompt; for T2V beskriv også kamerabevægelse (f.eks. 'slow horizontal pan').
For image-to-video tryk Ctrl+B på LoadImage i gruppen 'image-to-video' for at fjerne bypass og uploade en første ramme.

## Systemkrav

ComfyUI 0.34.0+, 12 GB VRAM (8 GB virker til hurtige/lavopløste tilstande), 32 GB RAM anbefales, ~35 GB disk; Windows eller Linux.

## Noter

- Ved 720p / 20 trin er systemhukommelsen strammere end VRAM; utilstrækkelig RAM kan fryse hele maskinen.
- Konfigurationer der ikke kunne køres (f.eks. 121 frames) er ærligt dokumenteret i slutningen af den kinesiske README.

## Licens og kreditering

[MIT](LICENSE); modelophavsret tilhører de respektive udgivere, se NOTICE og docs/models.md.

---

Alle detaljer, skærmbilleder og tekniske noter finder du i [Fuld kinesisk dokumentation](README.md)

