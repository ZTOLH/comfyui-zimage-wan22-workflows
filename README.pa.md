[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · **لہندا پنجابی** · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI ورک فلو سوٹ · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM لیپ ٹاپ اُتے سچ مچ آزمائے ComfyUI ورک فلو دا مجموعہ: صرف ComfyUI کور نوڈز نال 2 ٹیکسٹ-ٹو-امیج + 3 ٹیکسٹ-ٹو-ویڈیو — کوئی کسٹم نوڈ پیک نئیں، بس ماڈل ڈاؤن لوڈ کرو تے JSON امپورٹ کرو۔

## اہم خصوصیتاں

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072²، ناپیا ~57 s/تصویر
- 02 Z-Image Turbo Fast: رچنا دے مسودے واسطے سِدھا 1024²، ناپیا ~24 s/تصویر
- 03/04/05 Wan2.2 TI2V-5B ویڈیو: 720p/20 قدم ~8 منٹ، 480p/16 قدم ~3 منٹ 40 s، 720p/6 قدم + Turbo LoRA ~3 منٹ 25 s
- ڈیفالٹ ٹیکسٹ-ٹو-ویڈیو؛ امیج-ٹو-ویڈیو واسطے LoadImage دا bypass اُتھاؤ۔ ٹائلڈ VAE ڈی کوڈ نال VRAM گھٹ لگدا اے
- مڑ شروع ہو سکن والا ماڈل ڈاؤن لوڈ سکرپٹ تے سچے ناپے وقت (اندازہ نئیں)

## جلدی شروعات

ماڈل ڈاؤن لوڈ کرو: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope توں ~35 GB، مڑ شروع ہو سکدا اے)۔
`workflows/` دیاں JSON فائلاں `<ComfyUI>/user/default/workflows/` وچ کاپی کرو، ویب UI تازا کرو تے Workflow → Browse Workflows نال کھولو۔
T2I واسطے صرف positive prompt بدلو؛ T2V واسطے کیمرے دی حرکت وی لکھو (مثال 'slow horizontal pan')۔
امیج-ٹو-ویڈیو واسطے 'image-to-video' گروپ وچ LoadImage اُتے Ctrl+B دبا کے bypass اُتھاؤ تے پہلا فریم اپ لوڈ کرو۔

## سسٹم دیاں لوڑاں

ComfyUI 0.34.0+، 12 GB VRAM (تیز/گھٹ ریزولوشن واسطے 8 GB وی چلدا اے)، 32 GB RAM تجویز، ~35 GB ڈسک؛ ونڈوز یا لینکس۔

## نوٹس

- 720p / 20 قدم اُتے سسٹم RAM، VRAM توں زیادہ تنگ پینڈی اے؛ RAM گھٹ ہووے تے ساری مشین جم سکدی اے۔
- جو ترتیبات نئیں چلیاں (مثال 121 فریم) چینی README دے آخر وچ سچائی نال درج نيں۔

## لائسنس تے شکریہ

[MIT](LICENSE); ماڈل دا کاپی رائٹ اُنھاں دے ناشراں دا اے، ویکھو NOTICE تے docs/models.md۔

---

مکمل تفصیل، سکرین شاٹ تے تکنیکی نوٹس واسطے ویکھو [مکمل چینی دستاویزات](README.md)

