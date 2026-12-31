[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI iş akymlary 12 GB VRAM laptopynda synaldy: 2 metin-surata + 3 metin-video iş akymy diňe ComfyUI özek baglaryny ulanyp ⁇ adat bag paketleri ýok, diňe nusgalary ýükle we JSON'y dahyl et.

## Öňki aýratynlyklar

- 01 Z-suraty Turbo Kalite: 10242 → gizlin 1.5 × → resampling → RealESRGAN 4 × → 30722, ~57 s/surata ölçen
- 02 Z-Image Turbo Fast: düzüm taslamalary üçin 10242 direksiýa, ~24 s/surata ölçen
- 03/04/05 Wan2.2 TI2V-5B wideolar: 720p/20 ädim ~8 min, 480p/16 ädim ~3 min 40 s, 720p/6 ädim + Turbo LoRA ~3 min 25 s
- Öň bellenen düzümde metin-video; görüntülere geçmek üçin LoadImage aşak salma.
- Täzelemeli nusga ýüklemek skripti we çaklamalar däl-de, hakyky ölçenilen wagtlary girýär

## Tizden başlamak

Modelleri ýükle: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope'dan ~35 GB, gaýdyp açylýan).
`workflows/`-den `<ComfyUI>/user/default/workflows/`-a JSON faýllary nusgalanyň, web UI-ni täzeläň we Workflow → Browse Workflows arkaly açyň.
T2I üçin diňe gowy teklibi düzelt; T2V üçin kamera hereketini hem suratlandyr (meselem, "ýuwaş üsti açyk aýlaw").
Resimden wideo-a geçmek üçin, ony aýryşmak we birinji kadany ýüklemek üçin "resimden wideo" toparynda Ctrl+B düymesini basyň.

## Çykgytlar

ComfyUI 0.34.0+, 12 GB VRAM (8 GB tiz/aýry çözünçli üçin işleýär), 32 GB RAM maslahat berilýär, ~35 GB disk; Windows ýa Linux.

## Ýapyklamalar

- 720p / 20 ädim sistemasy RAM VRAM-dan has çylşyrymly; ýeterlikli däl RAM bütin maşyny buzlap biler.
- Çinji README-iň soňunda çaltlyk bilen görkezilen (121 kadr) başarmaýan konfiguratsiýalar.

## Lisans we kreditler

[MIT](../../../LICENSE); nusga haklary öz çykaryjylarynyňkydyr, BAGLAWARLYK we docs/models.md seret.

---

Galyberse - de, bu barada köpräk bilmek üçin [Gümraçlanan Çinçe okamak](../../../README.md)

