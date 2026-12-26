[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kumpulan alur kerja ComfyUI anu leres-leres diuji dina laptop VRAM 12 GB: 2 téks ka gambar + 3 alur kerja téks ka video nganggo ngan ukur simpul inti ComfyUI ⁇ henteu aya paket node khusus, ngan ukur unduh modél sareng ngimpor JSON.

## Fitur-fitur

- 01 Z-Image Turbo Quality: 10242 → laten 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image diukur
- 02 Z-Image Turbo Fast: langsung 10242 pikeun draf komposisi, ~ 24 s/gambar diukur
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 léngkah ~8 min, 480p/16 léngkah~3 min 40 s, 720p/6 léngkah + Turbo LoRA ~3 min 25 s
- Téks-to-video sacara standar; unbypass LoadImage pikeun ngalih ka gambar-to-vidiyo. Tiled VAE decoding ngurangan pamakéan VRAM
- Kaasup deui scripts model download jeung real timings diukur (teu estimasi)

## Mimiti Gancang

Modél unduh: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ti ModelScope, bisa dibalikan deui).
Salin file JSON ti `workflows/` kana `<ComfyUI>/user/default/workflows/`, refresh web UI jeung muka via Workflow → Browse Workflows.
Pikeun T2I ngan saukur ngédit prompt positif; pikeun T2V ogé ngajelaskeun gerakan kaméra (misalna "pan horizontal slow").
Pikeun gambar ka video, pencét Ctrl+B dina LoadImage di grup 'image-to-video' pikeun ngalirkeunana sareng unggah pigura munggaran.

## Syarat

ComfyUI 0.34.0+, 12 GB VRAM (8 GB dianggo pikeun gancang / résolusi rendah), 32 GB RAM disarankeun, ~ 35 GB disk; Windows atanapi Linux.

## Catetan

- Dina 720p / 20 léngkah sistem RAM langkung ketat tibatan VRAM; kurangna RAM tiasa ngabeku sadaya mesin.
- Konfigurasi anu gagal ngajalankeun (misalna 121 pigura) didokumentasikeun jujur di ahir README Cina.

## Lisénsi & Kredit

[MIT](../../../LICENSE); hak cipta modél milik penerbit masing-masing, tingali PERNATAKAN jeung docs/models.md.

---

Pikeun leuwih jéntré, screenshots jeung dokuméntasi lengkep, tingali [Bacaan Basa Cina Nu Dibasajankeun](../../../README.md)

