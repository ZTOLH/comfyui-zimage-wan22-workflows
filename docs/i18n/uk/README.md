[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Набір workflow ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Збірка workflow ComfyUI, фактично перевірених на ноутбуці з 12 ГБ VRAM: 2 text-to-image + 3 text-to-video з використанням лише базових вузлів ComfyUI — без пакетів custom nodes, достатньо завантажити моделі та імпортувати JSON.

## Ключові можливості

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 с/зображення виміряно
- 02 Z-Image Turbo Fast: напряму 1024² для ескізів композиції, ~24 с/зображення виміряно
- 03/04/05 відео Wan2.2 TI2V-5B: 720p/20 кроків ~8 хв, 480p/16 кроків ~3 хв 40 с, 720p/6 кроків + Turbo LoRA ~3 хв 25 с
- Типово text-to-video; вимкніть bypass на LoadImage для переходу на image-to-video. Плиткове декодування VAE знижує витрату VRAM
- Містить скрипт завантаження моделей із відновленням і реально виміряні часи (не оцінки)

## Швидкий старт

Завантажте моделі: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 ГБ із ModelScope, із відновленням).
Скопіюйте JSON-файли з `workflows/` до `<ComfyUI>/user/default/workflows/`, оновіть вебінтерфейс і відкрийте через Workflow → Browse Workflows.
Для T2I достатньо змінити позитивний промпт; для T2V також опишіть рух камери (напр. 'slow horizontal pan').
Для image-to-video натисніть Ctrl+B на LoadImage у групі 'image-to-video', щоб зняти bypass і завантажити перший кадр.

## Системні вимоги

ComfyUI 0.34.0+, 12 ГБ VRAM (8 ГБ вистачає для швидких/низьких роздільностей), рекомендовано 32 ГБ RAM, ~35 ГБ диска; Windows або Linux.

## Примітки

- При 720p / 20 кроках системна пам'ять напруженіша за VRAM; браку RAM може заморозити всю машину.
- Конфігурації, які не запустилися (напр. 121 кадр), чесно описані наприкінці китайського README.

## Ліцензія та авторство

[MIT](../../../LICENSE); авторські права на моделі належать їхнім видавцям, див. NOTICE і docs/models.md.

---

Усі деталі, скріншоти та технічні примітки див. у [Повна документація китайською](../../../README.md)

