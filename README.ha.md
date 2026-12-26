[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · **Hausa** · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Jerin Ayyukan ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Tarin ayyukan ComfyUI da aka gwada a kwamfuta mai VRAM 12 GB: ayyuka 2 na rubutu-zuwa-hoto + 3 na rubutu-zuwa-bidiyo ta amfani da ainihin nodi na ComfyUI kaɗai — babu ƙarin fakitin nodi, kawai sauke samfura kuma shigo da JSON.

## Manyan Siffofi

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², an auna ~57 s/hoto
- 02 Z-Image Turbo Fast: kai tsaye 1024² don zane na farko, an auna ~24 s/hoto
- 03/04/05 Bidiyon Wan2.2 TI2V-5B: 720p/matakai 20 ~minti 8, 480p/matakai 16 ~minti 3 da s 40, 720p/matakai 6 + Turbo LoRA ~minti 3 da s 25
- Rubutu-zuwa-bidiyo ta asali; don hoto-zuwa-bidiyo cire bypass na LoadImage. Rushewar VAE ta yanka tana rage amfani da VRAM
- Ya haɗa da rubutun zazzage samfura da za a iya ci gaba da lokutan da aka auna a zahiri (ba kimantawa ba)

## Fara Da Sauri

Sauke samfura: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB daga ModelScope, ana iya ci gaba).
Kwafi fayilolin JSON daga `workflows/` zuwa `<ComfyUI>/user/default/workflows/`, sabunta shafin yanar gizo kuma buɗe ta Workflow → Browse Workflows.
Don T2I kawai gyara positive prompt; don T2V kuma bayyana motsin kyamara (misali 'slow horizontal pan').
Don hoto-zuwa-bidiyo danna Ctrl+B a LoadImage a cikin rukunin 'image-to-video' don cire bypass sannan loda firam na farko.

## Abubuwan Da Ake Bukata

ComfyUI 0.34.0+, VRAM 12 GB (8 GB na iya aiki don sauri/ƙaramin ƙuduri), RAM 32 GB an ba da shawara, faifai ~35 GB; Windows ko Linux.

## Bayanan Kula

- A 720p / matakai 20, RAM na tsarin yana da matsi fiye da VRAM; rashin RAM na iya daskare dukkan kwamfutar.
- Saitattun da suka gaza aiki (misali firam 121) an rubuta su da gaskiya a ƙarshen README na Sinanci.

## Lasisi da Godiya

[MIT](LICENSE); haƙƙin samfura na masu buga su ne, duba NOTICE da docs/models.md.

---

Don cikakkun bayanai, hotunan allo da bayanan fasaha, duba [Cikakken Takardar Sinanci](README.md)

