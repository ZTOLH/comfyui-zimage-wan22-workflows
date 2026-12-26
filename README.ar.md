[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · **مصرى** · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# مجموعة مسارات ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

مجموعة مسارات ComfyUI اختُبرت فعلياً على حاسوب محمول بذاكرة VRAM 12 GB: مساران نص-إلى-صورة + 3 مسارات نص-إلى-فيديو باستخدام عُقد ComfyUI الأساسية فقط — بلا حزم عُقد مخصصة، فقط حمّل النماذج واستورد JSON.

## المميزات الرئيسية

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072²، المقاس ~57 s/صورة
- 02 Z-Image Turbo Fast: مباشرة 1024² لمسودات التكوين، المقاس ~24 s/صورة
- 03/04/05 فيديوهات Wan2.2 TI2V-5B: 720p/20 خطوة ~8 دقائق، 480p/16 خطوة ~3 دقائق 40 s، 720p/6 خطوات + Turbo LoRA ~3 دقائق 25 s
- نص-إلى-فيديو افتراضياً؛ للتحويل إلى صورة-إلى-فيديو أزل تجاوز LoadImage. فك ترميز VAE المبلّط يقلل استهلاك VRAM
- يتضمن سكربت تحميل نماذج قابل للاستئناف وأوقات مقاسة حقيقية (لا تقديرات)

## البدء السريع

حمّل النماذج: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB من ModelScope، قابل للاستئناف).
انسخ ملفات JSON من `workflows/` إلى `<ComfyUI>/user/default/workflows/`، حدّث واجهة الويب وافتحها عبر Workflow → Browse Workflows.
لـ T2I عدّل positive prompt فقط؛ لـ T2V اصف حركة الكاميرا أيضاً (مثل 'slow horizontal pan').
لصورة-إلى-فيديو اضغط Ctrl+B على LoadImage داخل مجموعة 'image-to-video' لإزالة التجاوز وارفع الإطار الأول.

## متطلبات النظام

ComfyUI 0.34.0+، VRAM 12 GB (8 GB تكفي للسريع/منخفض الدقة)، RAM 32 GB مُنصَح بها، ~35 GB قرص؛ ويندوز أو لينكس.

## ملاحظات

- عند 720p / 20 خطوة تكون ذاكرة النظام أضيق من VRAM؛ نقص RAM قد يُجمّد الجهاز بالكامل.
- الإعدادات التي فشلت في التشغيل (مثل 121 إطاراً) موثّقة بصدق في نهاية README الصيني.

## الترخيص والحقوق

[MIT](LICENSE); حقوق النماذج تعود لناشريها، راجع NOTICE وdocs/models.md.

---

للتفاصيل الكاملة واللقطات والملاحظات التقنية، راجع [التوثيق الصيني الكامل](README.md)

