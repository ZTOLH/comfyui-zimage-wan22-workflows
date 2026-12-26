[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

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

[MIT](../../../LICENSE); حقوق النماذج تعود لناشريها، راجع NOTICE وdocs/models.md.

---

للتفاصيل الكاملة واللقطات والملاحظات التقنية، راجع [التوثيق الصيني الكامل](../../../README.md)

