[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · **Oʻzbekcha** · [繁體中文](README.zh-TW.md)

# ComfyUI Ish Oqimi Toʻplami · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM li noutbukda haqiqatan sinovdan oʻtgan ComfyUI ish oqimlari: faqat ComfyUI asosiy tugunlari bilan 2 text-to-image + 3 text-to-video — maxsus tugun toʻplamlari yoʻq, modellarni yuklab JSON ni import qiling.

## Asosiy xususiyatlar

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², oʻlchangan ~57 s/rasm
- 02 Z-Image Turbo Fast: kompozitsiya qoralamalari uchun toʻgʻridan-toʻgʻri 1024², oʻlchangan ~24 s/rasm
- 03/04/05 Wan2.2 TI2V-5B videolari: 720p/20 qadam ~8 daq, 480p/16 qadam ~3 daq 40 s, 720p/6 qadam + Turbo LoRA ~3 daq 25 s
- Standart text-to-video; image-to-video uchun LoadImage bypassini olib tashlang. Plitali VAE dekodlash VRAM sarfini kamaytiradi
- Davom ettiriladigan model yuklash skripti va haqiqatan oʻlchangan vaqtlar (taxmin emas) kiritilgan

## Tez boshlash

Modellarni yuklang: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope dan ~35 GB, davom ettirish mumkin).
`workflows/` dan JSON fayllarini `<ComfyUI>/user/default/workflows/` ga nusxalang, veb interfeysni yangilang va Workflow → Browse Workflows orqali oching.
T2I uchun ijobiy promptni tahrirlang kifoya; T2V uchun kamera harakatini ham tasvirlang (mas. 'slow horizontal pan').
image-to-video uchun 'image-to-video' guruhidagi LoadImage da Ctrl+B bosing, bypassni olib birinchi kadrni yuklang.

## Tizim talablari

ComfyUI 0.34.0+, 12 GB VRAM (tez/past aniqlik rejimlari uchun 8 GB yetarli), 32 GB RAM tavsiya, ~35 GB disk; Windows yoki Linux.

## Izohlar

- 720p / 20 qadamda tizim RAM i VRAM dan tangroq; yetarli RAM boʻlmasa butun mashina muzlashi mumkin.
- Ishlamagan konfiguratsiyalar (mas. 121 kadr) Xitoy README oxirida halol yozib qoʻyilgan.

## Litsenziya va eʼtirof

[MIT](LICENSE); modellarning mualliflik huquqi tegishli nashrchilarga, NOTICE va docs/models.md ga qarang.

---

Batafsil maʼlumot, ekran tasvirlari va texnik izohlar uchun qarang [Toʻliq Xitoy hujjatlari](README.md)

