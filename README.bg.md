[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · **Български** · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Комплект работни потоци ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Колекция от ComfyUI работни потоци, реално тествани на лаптоп с 12 GB VRAM: 2 text-to-image + 3 text-to-video само с основните възли на ComfyUI — без пакети от потребителски възли, просто изтеглете моделите и импортирайте JSON.

## Основни функции

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², измерено ~57 s/изображение
- 02 Z-Image Turbo Fast: директно 1024² за скици на композиция, измерено ~24 s/изображение
- 03/04/05 видеа Wan2.2 TI2V-5B: 720p/20 стъпки ~8 мин, 480p/16 стъпки ~3 мин 40 s, 720p/6 стъпки + Turbo LoRA ~3 мин 25 s
- По подразбиране text-to-video; премахнете заобикалянето на LoadImage за image-to-video. Плочковото декодиране на VAE намалява VRAM
- Включва скрипт за възобновяемо изтегляне на модели и реално измерени времена (не оценки)

## Бърз старт

Изтеглете моделите: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB от ModelScope, възобновяемо).
Копирайте JSON файловете от `workflows/` в `<ComfyUI>/user/default/workflows/`, опреснете уеб интерфейса и отворете чрез Workflow → Browse Workflows.
За T2I просто редактирайте положителния промпт; за T2V опишете и движението на камерата (напр. 'slow horizontal pan').
За image-to-video натиснете Ctrl+B върху LoadImage в групата 'image-to-video', за да премахнете заобикалянето и качите първия кадър.

## Системни изисквания

ComfyUI 0.34.0+, 12 GB VRAM (8 GB стига за бързи/нискоразрешени режими), 32 GB RAM препоръчително, ~35 GB диск; Windows или Linux.

## Бележки

- При 720p / 20 стъпки системната памет е по-ограничена от VRAM; недостигът на RAM може да замрази целия компютър.
- Конфигурациите, които не са се изпълнили (напр. 121 кадра), са честно документирани в края на китайския README.

## Лиценз и признание

[MIT](LICENSE); авторските права върху моделите принадлежат на съответните издатели, вижте NOTICE и docs/models.md.

---

За всички подробности, екранни снимки и технически бележки вижте [Пълна документация на китайски](README.md)

