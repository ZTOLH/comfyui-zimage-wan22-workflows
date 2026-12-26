[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI dɔwɔdɔ ƒe ƒuƒoƒo aɖe si wodo kpɔ le GB 12 VRAM kɔmpiuta dzi: text-to-image 2 + text-to‐video dɔwɔdɔ 3 siwo zãa ComfyUI core nodewo ko ⁇ custom node packs aɖeke o, ɖeko nàtsɔ woƒe modelawo aƒle va anyigba dzi eye nàtsɔ JSON la akɔ.

## Nɔnɔmeawo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: 10242 tẽe ɖe nuŋɔŋlɔ ƒe ɖoɖowo dzi, ~ 24 s/image
- 03/04/05 Wan2.2 TI2V-5B videowo: 720p/20 afɔ ~8 min, 480p/16 afɔ ~3 min 40 s, 720p/6 afɔ + Turbo LoRA ~3 min 25 s
- Text-to-video tso gɔmedzedzea; nu si nàwɔ be nàtrɔ ɖe LoadImage ŋu atsɔ atrɔ ayi image-to-Video la dzi.
- Exɔ nusita siwo woate ŋu atrɔ asi le wo ŋu kple ɣeyiɣi si me wometui ŋutɔŋutɔ (meganye akɔnta o)

## Dze egɔme kaba

Miɖe mɔ̃ siwo dzi nàto: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB tso ModelScope me, woate ŋu atrɔ asi le wo ŋu).
Wɔ JSON-gbalẽviwo ƒe kɔpi tso `workflows/` me yi `<ComfyUI>/user/default/workflows/` me, tu Internet dzi nyatakakadzraɖoƒea ɖo eye nàʋu wo to Workflow → Browse Workflows dzi.
Ne èle T2I me la, ɖeko nàtrɔ asi le nuŋɔŋlɔ nyui ŋu; ne èle T3V me la, nàɖe kamela ƒe ʋunyaʋunya hã (le kpɔɖeŋu me "dzigbɔɖui si nɔa anyi vivivi").
Ne èdi be yeakpɔ video la, te ɖe Ctrl+B dzi le LoadImage me le 'image-to-video' ƒuƒoƒo me ne nàɖe asi le eŋu eye nàda foto gbãtɔ.

## Ele be woawɔ nu

ComfyUI 0.34.0+, VRAM 12 GB (8 GB wɔa dɔ ɖe kpekpeme/ɖe dzedzeme ʋĩi dzi), RAM 32 GB, disk si ƒe GB 35 le Windows alo Linux ŋu.

## Ŋɔŋlɔwo

- Le 720p / 20 afɔɖoɖoa me la, RAM sesẽ wu VRAM; ne RAM mede ame si o la, ate ŋu ana mɔ̃ bliboa natɔ.
- Wotsɔ nuŋlɔɖi siwo me nyawo medze edzi o (le kpɔɖeŋu me, wo dometɔ 121 nye esiwo dze le agbalẽa ƒe nuwuwu) ɖo kpe nyateƒe dzi.

## Mɔɖeɖe & Gaɖenɔnɔ

[MIT](../../../LICENSE); woƒe agbalẽnyala siwo le nu siawo ŋlɔm la tɔe nye woƒe kpɔɖeŋu ƒe mɔ̃wo dzi kpɔ DZIŊUÐE kple docs/models.md.

---

Ne èdi numeɖeɖe bubuwo, screenshots kple agbalẽ bliboa la, kpɔ [Kpeɖodzi si me nyawo le bɔbɔe wu](../../../README.md)

