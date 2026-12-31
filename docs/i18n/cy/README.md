[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Casgliad o llifiau gwaith ComfyUI a brofiwyd mewn gwirionedd ar gliniadur VRAM 12 GB: 2 llif gwaith testun-i-ddelwedd + 3 llif gwaith text-i-fideo gan ddefnyddio nodion craidd ComfyUI yn unig ⁇ dim pecynnau nod arferol, dim ond lawrlwytho'r modelau ac fewnforio'r JSON.

## Mae'r nodweddion

- 01 Safon Z-Image Turbo: 10242 → 1.5 × nodweddiadol → resampl → RealESRGAN 4 × → 30722, ~57 s / delwedd wedi'i fesur
- 02 Z-Image Turbo Fast: 10242 uniongyrchol ar gyfer drafftiau cyfansoddiad, ~ 24 eiliad / delwedd wedi'i fesur
- 03/04/05 Fideo Wan2.2 TI2V-5B: 720p / 20 cam ~ 8 munud, 480p / 16 camau ~ 3 munud 40 eiliad, 720p / 6 camau + Turbo LoRA ~ 3 munud 25 eiliad
- Teitl-i-fideo yn ddiofyn; dileu LoadImage i newid i ddelwedd-i-ffideo.
- Mae'n cynnwys sgript lawrlwytho model y gellir ei ailgychwyn ac amserlenni mesur gwirioneddol (nid amcangyfrifon)

## Dechreuad cyflym

Modelau i'w lawrlwytho: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB o ModelScope, yn ailgychwyn).
Copiwch ffeiliau JSON o `workflows/` i `<ComfyUI>/user/default/workflows/`, adnewyddu'r UI gwe a'u hagor drwy Fflw Gwaith → Browse Workflows.
Ar gyfer T2I, dim ond golygu'r pwynt cadarnhaol; ar gyfer T2V, disgrifiwch hefyd symudiad y camera (e.e. 'panor gorsaf araf').
Ar gyfer delwedd i fideo, pwyswch Ctrl+B ar LoadImage yn y grŵp 'delwedd-i-fideo' er mwyn ei wrthdroi a llwytho ffram cyntaf.

## Gofynion

ComfyUI 0.34.0+, 12 GB VRAM (8 GB yn gweithio ar gyfer cyflym / isel-res), 32 GB o RAM a argymhellir, ~ 35 GB o ddisg; Windows neu Linux.

## Nodynnau

- Ar 720p / 20 cam, mae system RAM yn gryfach na VRAM; gall RAM annigonol rewi'r peiriant cyfan.
- Mae ffurflenni nad oeddent yn rhedeg (e.e. 121 ffram) wedi'u dogfennu'n onest ar ddiwedd y README Tsieineaidd.

## Cyfarwydded & Credyd

[MIT](../../../LICENSE); mae hawlfraint modelau yn perthyn i'w gyhoeddwyr perthnasol, gweler ADWYRD ac docs/models.md.

---

Am fwy o fanylion, lluniau sgrin a chyfrifydrwydd llawn, gweler y [Ystyr geiriau:](../../../README.md)

