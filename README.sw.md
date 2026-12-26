[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · **Kiswahili** · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Seti ya Mifumo ya ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Mkusanyiko wa mifumo ya ComfyUI iliyojaribiwa kwenye kompyuta ndogo yenye VRAM ya 12 GB: mifumo 2 ya maandishi-kuwa-picha + 3 ya maandishi-kuwa-video kwa kutumia nodi kuu za ComfyUI pekee — hakuna pakiti za nodi maalum, pakua tu modeli na ingiza JSON.

## Vipengele Vikuu

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², imepimwa ~57 s/picha
- 02 Z-Image Turbo Fast: moja kwa moja 1024² kwa rasimu ya muundo, imepimwa ~24 s/picha
- 03/04/05 Video za Wan2.2 TI2V-5B: 720p/hatua 20 ~dakika 8, 480p/hatua 16 ~dakika 3 s 40, 720p/hatua 6 + Turbo LoRA ~dakika 3 s 25
- Chaguo-msingi ni maandishi-kuwa-video; kwa picha-kuwa-video ondoa bypass ya LoadImage. Usimbaji wa VAE wa vipande hupunguza matumizi ya VRAM
- Inajumuisha hati ya kupakua modeli inayoweza kuendelezwa na nyakati halisi zilizopimwa (si makadirio)

## Kuanza Haraka

Pakua modeli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB kutoka ModelScope, inaweza kuendelezwa).
Nakili faili za JSON kutoka `workflows/` kwenda `<ComfyUI>/user/default/workflows/`, sasisha kiolesura cha wavuti na ufungue kwa Workflow → Browse Workflows.
Kwa T2I badilisha tu positive prompt; kwa T2V pia eleza mwendo wa kamera (km 'slow horizontal pan').
Kwa picha-kuwa-video bonyeza Ctrl+B kwenye LoadImage katika kundi la 'image-to-video' kuondoa bypass na pakua fremu ya kwanza.

## Mahitaji ya Mfumo

ComfyUI 0.34.0+, VRAM 12 GB (8 GB hufanya kazi kwa haraka/azimio la chini), RAM 32 GB inapendekezwa, diski ~35 GB; Windows au Linux.

## Maelezo

- Kwa 720p / hatua 20, RAM ya mfumo ni ngumu zaidi ya VRAM; RAM isiyotosha inaweza kugandisha kompyuta yote.
- Mipangilio iliyoshindwa kufanya kazi (km fremu 121) imerekodiwa kwa ukweli mwishoni mwa README ya Kichina.

## Leseni na Shukrani

[MIT](LICENSE); hakimiliki za modeli ni za wachapishaji wake, angalia NOTICE na docs/models.md.

---

Kwa maelezo yote, picha za skrini na maelezo ya kiufundi, angalia [Nyaraka kamili kwa Kichina](README.md)

