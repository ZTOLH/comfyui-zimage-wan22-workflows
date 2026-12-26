[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · **Norsk bokmål** · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI-arbeidsflytpakke · Z-Image Turbo T2I + Wan2.2 5B T2V

En samling ComfyUI-arbeidsflyter faktisk testet på en bærbar med 12 GB VRAM: 2 text-to-image + 3 text-to-video med kun ComfyUI-kjernenoder — ingen egendefinerte nodepakker, bare last ned modeller og importer JSON.

## Hovedfunksjoner

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², målt ~57 s/bilde
- 02 Z-Image Turbo Fast: direkte 1024² for komposisjonsutkast, målt ~24 s/bilde
- 03/04/05 Wan2.2 TI2V-5B-videoer: 720p/20 steg ~8 min, 480p/16 steg ~3 min 40 s, 720p/6 steg + Turbo LoRA ~3 min 25 s
- Som standard text-to-video; fjern bypass på LoadImage for image-to-video. Flisvis VAE-dekoding senker VRAM-bruken
- Inneholder gjenopptakbart nedlastingsskript for modeller og faktisk målte tider (ikke estimater)

## Hurtigstart

Last ned modeller: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB fra ModelScope, gjenopptakbart).
Kopier JSON-filer fra `workflows/` til `<ComfyUI>/user/default/workflows/`, oppdater webgrensesnittet og åpne via Workflow → Browse Workflows.
For T2I holder det å endre positiv prompt; for T2V beskriv også kamerabevegelse (f.eks. 'slow horizontal pan').
For image-to-video trykk Ctrl+B på LoadImage i gruppen 'image-to-video' for å fjerne bypass og laste opp en første ramme.

## Systemkrav

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fungerer for raske/lavoppløste modus), 32 GB RAM anbefales, ~35 GB disk; Windows eller Linux.

## Merknader

- Ved 720p / 20 steg er systemminnet strammere enn VRAM; utilstrekkelig RAM kan fryse hele maskinen.
- Konfigurasjoner som ikke lot seg kjøre (f.eks. 121 rammer) er ærlig dokumentert i slutten av den kinesiske README.

## Lisens og kredittering

[MIT](LICENSE); modellenes opphavsrett tilhører deres utgivere, se NOTICE og docs/models.md.

---

Alle detaljer, skjermbilder og tekniske notater finner du i [Fullstendig kinesisk dokumentasjon](README.md)

