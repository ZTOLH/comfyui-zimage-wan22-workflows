[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI iş akşama üýçesi · Z-Imej Turbo T2I + Wan2.2 5B T2V

ComfyUI iş akyşlarynyň bir topary 12 GB VRAM laptopynda synaldy: 2 tekst-tüsme + 3 tekst-tüsüme video iş akşamy diňe ComfyUI esasy gapmaçlary ulanýar ⁇ hiç bir özleşdirilen gapmaç paketleri ýok, ýöne modelleri indir we JSON import ediň.

## Öňki aýratynlyklar

- 01 Z-Türbo suraty Seret: 10242 → gizlin 1,5× → täzeden nusga → RealESRGAN 4× → 30722, ~57 s/s / surat ölçenildi
- 02 Z-Images Turbo Fast: düzüm usuly üçin 10242 düzüm, ~ 24 s/s/s
- 03/04/05 Wan2.2 TI2V-5B videolary: 720p/20 ädimleri ~8 min, 480p/16 ädimleri~3 min 40 s, 720p/6 ädimleri + Turbo LoRA ~3 min 25 s
- Defaultly metin-video; LoadImage-i taşlap, suratdan-videosyna geçmek üçin. Tilt VAE dekod etmegi VRAM ulanmagy düşürýär
- Öňden gaýd edilýän nusga indirmek skriptini we hakyky ölçenilen wagtlary (mehletler däl) içer

## Tizden başlamak

Modelderi indir: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope-dan 35 GB, ýene-de başlap biler).
`workflows/`-dan JSON faýlyny `<ComfyUI>/user/default/workflows/`-de nusgalap, web interfeysini täzeden döret we iş akymy → Araşmak iş akymy arkaly aç.
T2I üçin diňe müsbet görkezmä düzelt; T2V üçin kameranyň hereketini (mesel. "gysy uzyn pan") hem beýan ediň.
Resim-video üçin "resim-video" toparynda LoadImage-de Ctrl+B basyp, ony ýatyrmak we ilkinji çaryny yüklemek.

## Çykgytlar

ComfyUI 0.34.0+, 12 GB VRAM (8 GB tiz / az çözünürlik üçin işleýär), 32 GB RAM, ~ 35 GB disk; Windows ýa-da Linux.

## Ýapyklamalar

- 720p / 20 ädimli sistemada RAM VRAM-dan çäkli; ýeterlikli RAM bütin maşynny donudýar.
- Çynlakaýda "Hazyr" (Çin) kitabynyň soňunda 121 çaryş bilen işlenmedik konfigurasiýalar beýan edilýär.

## Lisans we kreditler

[MIT](../../../LICENSE); nusga haklary öz çapçylaryna degişli, GÜNELME we doks/models.md-i gör

---

Galyberse - de, bu barada köpräk bilmek üçin [Gümraçlanan Çinçe okamak](../../../README.md)

