[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Koleksi alur kerja ComfyUI sing bener dites ing laptop VRAM 12 GB: 2 teks-kanggo-gambar + 3 alur kerja teks-kangga-video nggunakake mung simpul inti ComfyUI ⁇ ora ana paket simpul khusus, mung ndownload model lan ngimpor JSON.

## Fitur

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image diukur
- 02 Z-Image Turbo Fast: langsung 10242 kanggo rancangan komposisi, ~ 24 s / gambar diukur
- 03/04/05 Wan2.2 TI2V-5B video: 720p / 20 langkah ~ 8 min, 480p / 16 langkah ~ 3 min 40 s, 720p / 6 langkah + Turbo LoRA ~ 3 min 25 s
- Teks-kanggo-video kanthi standar; unbypass LoadImage kanggo ngalih menyang gambar-kanggo video. Dekoding VAE sing dipasang mudhunake panggunaan VRAM
- Kalebu resumable model download script lan nyata diukur timings (ora prakiraan)

## Wiwit cepet

Ngundhuh model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB saka ModelScope, resumable).
Salin file JSON saka `workflows/` menyang `<ComfyUI>/user/default/workflows/`, refresh UI web lan bukak liwat Workflow → Browse Workflows.
Kanggo T2I mung sunting pituduh positif; kanggo T2V uga njlèntrèhaké gerakan kamera (contone 'pan horisontal alon').
Kanggo gambar-kanggo-video, pencet Ctrl + B ing LoadImage ing grup 'gambar-kanggo video' kanggo mbatalake lan ngunggah pigura pisanan.

## Syarat

ComfyUI 0.34.0+, 12 GB VRAM (8 GB bisa digunakake kanggo resolusi cepet / rendah), 32 GB RAM sing disaranake, ~ 35 GB disk; Windows utawa Linux.

## Cathetan

- Ing 720p / 20 langkah sistem RAM luwih kenceng tinimbang VRAM; RAM sing ora cukup bisa beku kabeh mesin.
- Konfigurasi sing gagal mbukak (contone 121 bingkai) didokumentasikake kanthi jujur ing pungkasan README Cina.

## Lisensi & Kredit

[MIT](../../../LICENSE); hak cipta model kagungane penerbit masing-masing, waca PENGETAHUAN lan docs/models.md.

---

Kanggo rincian liyane, gambar layar lan dokumentasi lengkap, deleng [README Cina sing Diprasajahi Lengkap](../../../README.md)

