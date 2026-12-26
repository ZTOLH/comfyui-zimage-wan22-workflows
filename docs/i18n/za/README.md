[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflows — Z-Image Turbo + Wan2.2 5B

ComfyUI workflows giemq youq 12GB VRAM: 2 sij vahdaej image + 3 sij vahdaej video, cij yungh node ComfyUI, mbouj saeuq plugin.

## Sawfungz

- 01 Z-Image Turbo: 1024² → 3072², ~57 miz/zhang
- 02 Z-Image Turbo Vaih: 1024², ~24 miz/zhang
- 03/04/05 Wan2.2 TI2V-5B: 720p ~8 faenz, 480p ~3 faenz 40, 720p 6 gaeh ~3 faenz 25
- Cijsoengq vahdaej video; giz LoadImage cingq vahdaej image; VAE gizmbengq giz VRAM
- Miz script dawz model caeuq geizseiz giemq

## Sijmiz Daegbied

Dawz model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB).
Cuengq JSON `workflows/` haeh `<ComfyUI>/user/default/workflows/`.
Gengq prompt; video gangj cingq gizdoiq gyongz.
Vahdaej image: Ctrl+B giz LoadImage caeuq soengq image daej.

## Sawjyauzgiuz

ComfyUI 0.34.0+, 12GB VRAM, 32GB RAM, ~35GB disk; Windows / Linux.

## Cingjgeiz

- 720p 20 gaeh RAM ganj hung gvaq VRAM; RAM iq ndaej giz ndaej.
- Giz mbouj ndaej (121 framet) miz youq mbinz vwnz Vahgun.

## Cingzsaep caeuq Gunghcienz

[MIT](../../../LICENSE); model cingz miz cawx, yiemq NOTICE, docs/models.md.

---

Gyawj haeh saedsaeh, dozsiengz caeuq vwnzsaenq daegbied, yiemq [Vahcuengh Genzcienz README](../../../README.md)

