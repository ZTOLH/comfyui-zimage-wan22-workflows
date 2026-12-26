[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI ورک فلو سوٹ · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM لیپ ٹاپ پر حقیقتاً آزمائے گئے ComfyUI ورک فلو کا مجموعہ: صرف ComfyUI کور نوڈز سے 2 ٹیکسٹ-ٹو-امیج + 3 ٹیکسٹ-ٹو-ویڈیو — کوئی کسٹم نوڈ پیک نہیں، بس ماڈل ڈاؤن لوڈ کریں اور JSON درآمد کریں۔

## اہم خصوصیات

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072²، ناپا گیا ~57 s/تصویر
- 02 Z-Image Turbo Fast: ترکیب کے مسودے کے لیے براہِ راست 1024²، ناپا گیا ~24 s/تصویر
- 03/04/05 Wan2.2 TI2V-5B ویڈیوز: 720p/20 مراحل ~8 منٹ، 480p/16 مراحل ~3 منٹ 40 s، 720p/6 مراحل + Turbo LoRA ~3 منٹ 25 s
- طبعاً ٹیکسٹ-ٹو-ویڈیو؛ امیج-ٹو-ویڈیو کے لیے LoadImage کا bypass ہٹائیں۔ ٹائلڈ VAE ڈی کوڈ سے VRAM کم لگتا ہے
- دوبارہ شروع ہونے والا ماڈل ڈاؤن لوڈ اسکرپٹ اور حقیقی ناپے گئے اوقات (تخمینہ نہیں)

## فوری آغاز

ماڈل ڈاؤن لوڈ کریں: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope سے ~35 GB، دوبارہ قابلِ آغاز)۔
`workflows/` سے JSON فائلیں `<ComfyUI>/user/default/workflows/` میں کاپی کریں، ویب UI تازہ کریں اور Workflow → Browse Workflows سے کھولیں۔
T2I کے لیے صرف positive prompt بدلیں؛ T2V کے لیے کیمرے کی حرکت بھی لکھیں (مثلاً 'slow horizontal pan')۔
امیج-ٹو-ویڈیو کے لیے 'image-to-video' گروپ میں LoadImage پر Ctrl+B دبا کر bypass ہٹائیں اور پہلا فریم اپ لوڈ کریں۔

## سسٹم کی ضروریات

ComfyUI 0.34.0+، 12 GB VRAM (تیز/کم ریزولوشن کے لیے 8 GB بھی چلتا ہے)، 32 GB RAM تجویز، ~35 GB ڈسک؛ ونڈوز یا لینکس۔

## نوٹس

- 720p / 20 مراحل پر سسٹم RAM، VRAM سے زیادہ تنگ پڑتی ہے؛ RAM کم ہونے پر پورا کمپیوٹر منجمد ہو سکتا ہے۔
- جو ترتیبات چلنے میں ناکام رہیں (مثلاً 121 فریم) چینی README کے آخر میں ایمان داری سے درج ہیں۔

## لائسنس اور سہرا

[MIT](../../../LICENSE); ماڈل کا کاپی رائٹ ان کے متعلقہ ناشرین کے پاس ہے، دیکھیں NOTICE اور docs/models.md۔

---

مکمل تفصیلات، اسکرین شاٹس اور تکنیکی معلومات کے لیے دیکھیں [مکمل چینی دستاویزات](../../../README.md)

