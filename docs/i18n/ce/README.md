[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI workflowларының күләк җылынган 12 ГБ VRAM лаптопта тәкъдим ителгән: 2 текст-къылыш + 3 текст-видео workflow, ComfyUI яхшы күрсәтелгән җылынган җылынган — җылынган җылынган, җылынган җылынган, моделләрне алып, JSON-ны яхшы күрсәтелгән.

## Функции

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/кадр илча
- 02 Z-Image Turbo Fast: 1024² тарка кадр үзә, ~24 с/кадр илча
- Wan2.2 TI2V-5B видео: 720p/20 шаг ~8 мин, 480p/16 шаг ~3 мин 40 с, 720p/6 шаг + Turbo LoRA ~3 мин 25 с
- Текст-кадр башка; LoadImage-ны аштап ала кадр-кадрга. Тилед VAE декодинг VRAM-ны күбәлә
- Күрәлән үзенең моделле таскиллау скрипт һәм реаль таймлар (не үзгәртә)

## Quick Start

Моделле таскиллау: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 ГБ ModelScope, күрәлән)
`workflows/`-дан JSON файлларын `<ComfyUI>/user/default/workflows/`-га күчер, веб UI-ны яңыла һәм Workflow → Browse Workflows аша күрә
Т2И өчен позитив промптны үзгәрт; Т2В өчен камераның үзенә үзгәрт (мисал: 'сүзле горизонталь пан')
Кадр-кадрга өчен, LoadImage-ны "image-to-video" гурофа күрәлән һәм башка кадр күчер

## Рекомендации

ComfyUI 0.34.0+, 12 ГБ VRAM (8 ГБ үзгәртә күп кадр/күбәлә), 32 ГБ RAM үзгәртә, ~35 ГБ диск; Windows һәм Linux

## Ноты

- 720p / 20 шаг өчен систем RAM-ның VRAM-га күбәлә; иң күп RAM-ның күбәлә күрәлән төгәл
- Күрәлән эшләмәгән (мисал: 121 кадр) конфигурациялар һәм Чинэй таскиллауында илча күрәлән өчен күрәлән

## Licence & Credits

[MIT](../../../LICENSE); модельны куризай артака үлән, балын җәйлән, NOTICE һәм docs/models.md җылы.

---

For more details, screenshots and full documentation, see the Detailed description of this page. [Simplified Chinese README](../../../README.md)

