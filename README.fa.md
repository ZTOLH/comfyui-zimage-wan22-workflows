[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · **فارسی (ایران)** · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# مجموعه گردش‌کار ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

مجموعه گردش‌کارهای ComfyUI که واقعاً روی لپ‌تاپ با 12 GB VRAM آزمایش شده‌اند: 2 متن-به-تصویر + 3 متن-به-ویدیو تنها با گره‌های اصلی ComfyUI — بدون بسته گره سفارشی، فقط مدل‌ها را دانلود و JSON را وارد کنید.

## ویژگی‌های اصلی

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → نمونه‌برداری مجدد → RealESRGAN 4× → 3072²، اندازه‌گیری‌شده ~57 s/تصویر
- 02 Z-Image Turbo Fast: مستقیم 1024² برای پیش‌نویس ترکیب، اندازه‌گیری‌شده ~24 s/تصویر
- 03/04/05 ویدیوهای Wan2.2 TI2V-5B: 720p/20 گام ~8 دقیقه، 480p/16 گام ~3 دقیقه 40 s، 720p/6 گام + Turbo LoRA ~3 دقیقه 25 s
- پیش‌فرض متن-به-ویدیو؛ برای تصویر-به-ویدیو bypass مربوط به LoadImage را بردارید. رمزگشایی VAE کاشی‌کاری‌شده مصرف VRAM را کاهش می‌دهد
- شامل اسکریپت قابل ادامه دانلود مدل و زمان‌های واقعی اندازه‌گیری‌شده (نه برآورد)

## شروع سریع

دانلود مدل‌ها: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB از ModelScope، قابل ادامه).
فایل‌های JSON را از `workflows/` به `<ComfyUI>/user/default/workflows/` کپی کنید، رابط وب را تازه‌سازی و از Workflow → Browse Workflows باز نمایید.
برای T2I فقط positive prompt را ویرایش کنید؛ برای T2V حرکت دوربین را هم توصیف نمایید (مثلاً 'slow horizontal pan').
برای تصویر-به-ویدیو در گروه 'image-to-video' روی LoadImage کلید Ctrl+B را زده bypass را بردارید و فریم نخست را بارگذاری کنید.

## نیازمندی‌های سیستم

ComfyUI 0.34.0+، 12 GB VRAM (برای حالت سریع/کیفیت پایین 8 GB هم کار می‌کند)، 32 GB RAM توصیه‌شده، ~35 GB دیسک؛ ویندوز یا لینوکس.

## نکات

- در 720p / 20 گام، RAM سیستم فشرده‌تر از VRAM است؛ کمبود RAM می‌تواند کل دستگاه را قفل کند.
- پیکربندی‌هایی که اجرا نشدند (مثلاً 121 فریم) با صداقت در انتهای README چینی ثبت شده‌اند.

## مجوز و مشارکت‌کنندگان

[MIT](LICENSE); حقوق مدل‌ها متعلق به ناشران مربوطه است، رجوع کنید به NOTICE و docs/models.md.

---

برای جزئیات کامل، تصاویر و نکات فنی به [مستندات کامل چینی](README.md)

