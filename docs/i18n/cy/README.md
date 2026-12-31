[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Ystafell Llif Gwaith ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Casgliad o lifau gwaith ComfyUI wedi'u profi mewn gwirionedd ar liniadur VRAM 12 GB: 2 lif gwaith testun-i-ddelwedd + 3 llif gwaith testun-i-fideo gan ddefnyddio nodau craidd ComfyUI yn unig - dim pecynnau nod arferol, lawrlwythwch y modelau a mewnforio'r JSON.

## Mae'r nodweddion

- 01 Z-Delwedd Ansawdd Turbo: 1024² → cudd 1.5 × → ailsamplu → RealESRGAN 4 × → 3072², ~57 s/delwedd wedi'i fesur
- 02 Z-Image Turbo Fast: uniongyrchol 1024² ar gyfer drafftiau cyfansoddiad, ~24 s/delwedd wedi'i fesur
- 03/04/05 Fideos Wan2.2 TI2V-5B: 720c/20 cam ~8 mun, 480c/16 cam ~3 munud 40 s, 720c/6 cam + Turbo LoRA ~3 mun 25 s
- Testun-i-fideo yn ddiofyn; heb osgoi LoadImage i newid i ddelwedd-i-fideo. Mae datgodio VAE wedi'i deilsio yn lleihau'r defnydd o VRAM
- Yn cynnwys sgript lawrlwytho model ailddechrau ac amseriadau mesuredig go iawn (nid amcangyfrifon)

## Dechreuad cyflym

Lawrlwytho modelau: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB o ModelScope, ailddechrau).
Copïwch ffeiliau JSON o `workflows/` i `<ComfyUI>/user/default/workflows/`, adnewyddwch yr UI gwe ac agor trwy Llif Gwaith → Pori Llifau Gwaith.
Ar gyfer T2I dim ond golygu'r anogwr cadarnhaol; ar gyfer T2V hefyd disgrifiwch symudiad camera (e.e. 'padell lorweddol araf').
Ar gyfer delwedd-i-fideo, pwyswch Ctrl+B ar LoadImage yn y grŵp 'delwedd-i-fideo' i'w ddatod a llwytho ffrâm gyntaf i fyny.

## Gofynion

ComfyUI 0.34.0+, 12 GB VRAM (8 GB yn gweithio ar gyfer cyflym/isel-res), argymhellir 32 GB RAM, ~ disg 35 GB; Windows neu Linux.

## Nodynnau

- Ar 720p / 20 cam system RAM yn dynnach na VRAM; gall diffyg RAM rewi'r peiriant cyfan.
- Mae cyfluniadau a fethodd â rhedeg (e.e. 121 ffrâm) wedi'u dogfennu'n onest ar ddiwedd y README Tsieineaidd.

## Cyfarwydded & Credyd

[MIT](../../../LICENSE); mae hawlfreintiau model yn perthyn i'w cyhoeddwyr priodol, gweler NOTICE a docs/models.md.

---

Am fwy o fanylion, lluniau sgrin a chyfrifydrwydd llawn, gweler y [Ystyr geiriau:](../../../README.md)

