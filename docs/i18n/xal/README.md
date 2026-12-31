[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# 2015-04-07 - Z-Image Turbo T2I + Wan2.2 5B T2V

12-гигабайтн VRAM ноутбукт тестлгдсн ComfyUI workflows: 2 text-to-image + 3 text- to-video workflow, энд зөвхөн ComfyIU core nodes — нет собственных пакетов ноде, просто загрузить модели и импортировать JSON.

## Хоhн

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: директн 1024² для составных чертежей, ~24 с/изображение измерено
- 2016-04-05.  (PDF) "Всероссийская перепись населения 28 июня 2199 года" (Российскй язык). www.rossstat.ru.  «Перепись наseleniya 27 июля 2299 г.»
- Текст-күдҗлмүд-үүв; оньгдх LoadImage кеҗәдг болhад, дүрс-үвд. Тиелн VAE декодлагч VRAM хэрэглэглһнә чадлыг буурхмн
- Эннь нүүҗ кеһәд, модл-дүсниг татах скрипт болн ик мергжүлгдсн цаг (неэхлә үнтә)

## Хоhн-хаҗа

Нүүрн ниилгҗ авах модел: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable).
1980-гч җилин лу сарин 26-д, `workflows/` Ц.Г.Степан `<ComfyUI>/user/default/workflows/` ов эн гимин тускар келҗ өгв: «…Зенит» гидг командин болн цутхлнг-бүлмүдин хоорнд ик бәәдл тогтна.
Т2I-д эннь нег позитивн оньгҗл; T2V-д инәнәс дәкәд камерин эргм (мисh. 'slow horizontal pan').
Хальмг ик оньг-то-видео, Ctrl+B дээр LoadImage дар 'image-to-video' бүлг үзҗ авчаһад.

## Нууцла

128 MB RAM, 30 GB hard disk space (4GB or more recommended), Windows XP/Vista/7/8/10.

## Нууц

- 720p / 20-н шатнд системин RAMнь чангн биш, харин VRAM; энцг RAM-д бүкн машинн мөңҗнә.
- Конфигурацн, кииҗ гүйлдх чаддг биш (мөн 121 фреймд) эннь зөвәр бичгдсн байна.

## Лицензь

[MIT](../../../LICENSE); модельн авторск бәәдлнь эн болһна ниилһгчин, харһ NOTICE and docs/models.md.

---

Хальмг улсин нерн болҗ, эннь хальмг келн-улсин гермүдин тускар келх. [Бүтэн Хялбаршуулсан Хятад README](../../../README.md)

