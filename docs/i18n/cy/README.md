[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Suite Gweithlu · Z-Image Turbo T2I + Wan2.2 5B T2V

Mae casgliad o flws gwaith ComfyUI wedi'u profi mewn gwirionedd ar laptop VRAM 12 GB: 2 text-to-image + 3 text-to -video workflows gan ddefnyddio nodiau sylfaenol ComfyUI yn unig ⁇ dim pecynnau nod personol, dim ond lawrlwytho'r modelau a pharchodi JSON.

## Mae'r nodweddion

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → ath-sampl → RealESRGAN 4× → 30722, ~57 s/gelf wedi'i mesur
- 02 Z-Image Turbo Fast: 10242 uniongyrchol ar gyfer drafftiau cyfansoddiad, ~ 24 s/gelf wedi'i mesur
- 03/04/05 Wan2.2 Ti2V-5B fideos: 720p/20 cam ~8 min, 480p/16 cam ~3 min 40 s, 720p/6 cam + Turbo LoRA ~3 min 25 s
- Text-to-video wrth gefn; gwrthod LoadImage i newid i ddelwedd-to-video. Tiled VAE decoding yn lleihau defnydd VRAM
- Mae'n cynnwys sgripti lawrlwytho model a ddalwyd yn ôl ac amserlenni wedi'u mesur gwirioneddol (dim amcangyfrifon)

## Dechreuad cyflym

Dylech lawrlwytho modelau: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB o ModelScope, gellir ail-ddyfalu).
Copïo ffeiliau JSON o `workflows/` i `<ComfyUI>/user/default/workflows/`, adnewyddu UI y we ac agor drwy Llif gwaith → Blasio Llif gwaith.
Ar gyfer T2I dim ond golygu'r pwynt cadarnhaol; ar gyfer T2V hefyd disgrifio symudiad y camera (e.e. 'pan horisontol araf').
I ddal llun i fideo, cychwrio Ctrl+B ar LoadImage yn y grŵp 'dalen i fideo' i ddi-bypass ac i lawrlwytho ffram cyntaf.

## Gofynion

ComfyUI 0.34.0+, 12 GB VRAM (8 GB yn gweithio ar gyfer cyflym / disgyblaeth isel), 32 GB RAM argymhellir, ~ 35 GB o ddisg; Windows neu Linux.

## Nodynnau

- Ar 720p / 20 cam system RAM yn fwy clir na VRAM; nid oes digon o RAM yn gallu ffrio'r cyfan y peiriant.
- Mae'r ffurfweddion a wnaeth beidio â rhedeg (er enghraifft 121 ffram) yn cael eu documentu'n onest ar ddiwedd y README Tsieineaidd.

## Cyfarwydded & Credyd

[MIT](../../../LICENSE); mae hawliau copi'r model yn eiddo i eu cyhoeddiwyr perthnasol, gweler NOTICE a docs/models.md.

---

Am fwy o fanylion, lluniau sgrin a chyfrifydrwydd llawn, gweler y [Ystyr geiriau:](../../../README.md)

