[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

“ComfyUI” iş akymlarynyň ýygyndysy hakykatda 12 GB VRAM noutbukda synag edildi: diňe “ComfyUI” ýadro düwünlerini ulanyp, 2 tekstden-şekil + 3 tekst-wideo iş prosesi - ýörite düwün paketleri ýok, diňe modelleri göçürip alyň we JSON-ny import ediň.

## Öňki aýratynlyklar

- 01 Z-Image Turbo Hil: 1024² → gizlin 1.5 × ample nusga → RealESRGAN 4 × → 3072², ~ 57 s / surat ölçenildi
- 02 Z-Image Turbo Çalt: kompozisiýa garalamalary üçin gönüden-göni 1024², ölçegi ~ 24 s / surat
- 03/04/05 Wan2.2 TI2V-5B wideolar: 720p / 20 ädim ~ 8 min, 480p / 16 ädim ~ 3 min 40 s, 720p / 6 ädim + Turbo LoRA ~ 3 min 25 s
- Düzgüne tekst-wideo; surata-wideo geçmek üçin LoadImage-i açyň. Kafel VAE kodlamagy VRAM ulanylyşyny peseldýär
- Dikeldilip bilinýän model göçürip alma skriptini we hakyky ölçenen wagtlary öz içine alýar (çaklamalar däl)

## Tizden başlamak

Modelleri göçürip alyň: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope-dan GB 35 GB, dowam edip biler).
JSON faýllaryny `workflows/`-den `<ComfyUI>/user/default/workflows/`-e göçüriň, web UI-ni täzeläň we Workflow through Iş akymlaryna göz aýlaň.
T2I üçin diňe oňyn teklibi redaktirläň; T2V üçin kameranyň hereketini hem suratlandyrýar (meselem, 'haýal gorizontal pan').
Surata-wideo üçin, “surat-wideo” toparyndaky LoadImage-de Ctrl + B basyň, ony açmak we birinji çarçuwany ýüklemek üçin.

## Çykgytlar

ComfyUI 0.34.0+, 12 GB VRAM (8 GB çalt / pes res üçin işleýär), 32 GB RAM maslahat berilýär, GB 35 GB disk; Windows ýa-da Linux.

## Ýapyklamalar

- 720p / 20 basgançakda RAM RAM VRAM-dan has berkdir; RAM ýeterlik däl bolsa, tutuş enjamy doňduryp biler.
- Işläp bilmedik konfigurasiýalar (meselem, 121 ramka) Hytaý README-iň ahyrynda dogruçyl resminamalaşdyrylýar.

## Lisans we kreditler

[MIT] (LICENSE); nusgawy awtorlyk hukuklary degişli neşirçilere degişlidir, BELLIK we resminamalar / modeller.md serediň.

---

Galyberse - de, bu barada köpräk bilmek üçin [Gümraçlanan Çinçe okamak](../../../README.md)

