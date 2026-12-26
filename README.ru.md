[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · **Русский** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Набор рабочих процессов ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Коллекция рабочих процессов ComfyUI, проверенных на ноутбуке с 12 ГБ VRAM: 2 для генерации изображений и 3 для генерации видео. Используются только базовые узлы ComfyUI — никаких кастомных нод: скачайте модели и импортируйте JSON.

## Ключевые возможности

- 01 Z-Image Turbo Quality: 1024² → латентное увеличение → RealESRGAN 4× → 3072², ~57 с/изображение
- 02 Z-Image Turbo Fast: прямой вывод 1024² для черновиков композиции, ~24 с/изображение
- 03/04/05 Wan2.2 TI2V-5B: 720p/20 шагов ~8 мин, 480p/16 шагов ~3 мин 40 с, 720p/6 шагов + Turbo LoRA ~3 мин 25 с
- По умолчанию текст→видео; отключите обход LoadImage для изображение→видео. Тайловый VAE-декодинг снижает расход VRAM
- Скрипт загрузки моделей с возможностью продолжения и реальные замеры времени (не оценки)

## Быстрый старт

Скачать модели: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 ГБ с ModelScope, с докачкой).
Скопируйте JSON из `workflows/` в `<ComfyUI>/user/default/workflows/`, обновите веб-интерфейс и откройте через Workflow → Browse Workflows.
Для T2I правьте позитивный промпт; для T2V добавьте описание движения камеры (например, «медленный горизонтальный сдвиг»).
Для изображение→видео снимите обход LoadImage в группе «图生视频» клавишами Ctrl+B и загрузите первый кадр.

## Требования

ComfyUI 0.34.0+, 12 ГБ VRAM (8 ГБ подойдут для быстрых/низкоразрешённых режимов), 32 ГБ ОЗУ, ~35 ГБ disks; Windows / Linux.

## Примечания

- На 720p / 20 шагов ОЗУ расходуется интенсивнее VRAM; нехватка может подвесить всю систему.
- Конфигурации, которые не удалось запустить (например, 121 кадр), честно отмечены в конце полного китайского README.

## Лицензия и авторство

[MIT](LICENSE); права на модели принадлежат их авторам, см. NOTICE и docs/models.md.

---

Полные детали, скриншоты и технические заметки см. в [Полная документация на китайском](README.md)
