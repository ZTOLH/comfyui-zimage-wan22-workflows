[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Koleksi alur kerja ComfyUI sing bener-bener dites ing laptop VRAM 12 GB: 2 teks menyang gambar + 3 alur kerja teks menyang video nggunakake mung simpul inti ComfyUI ⁇ ora ana paket node khusus, mung download model lan ngimpor JSON.

## Fitur

- 01 Z-Image Turbo Quality: 10242 → laten 1.5× → resampling → RealESRGAN 4× → 30722, ~57 s/image diukur
- 02 Z-Image Turbo Fast: langsung 10242 kanggo draf komposisi, ~ 24 s/gambar diukur
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 langkah ~8 min, 480p/16 langkah ~3 menit 40 s, 720p/6 langkah + Turbo LoRA ~3 menit 25 s
- Teks menyang video kanthi default; ngliwati LoadImage kanggo ngalih menyang gambar menyang video. Dekoding VAE sing ditata nyuda panggunaan VRAM
- Kalebu skrip download model sing bisa diulang lan wektu pangukuran nyata (ora ana perkiraan)

## Wiwit cepet

Download model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB saka ModelScope, bisa diuripake maneh).
Salin file JSON saka `workflows/` menyang `<ComfyUI>/user/default/workflows/`, gawe anyar UI web lan bukak liwat Workflow → Browse Workflows.
Kanggo T2I mung sunting prompt positif; kanggo T2V uga nerangake gerakan kamera (eg "pan horisontal alon").
Kanggo gambar menyang video, penet Ctrl + B ing LoadImage ing klompok 'image-to-video' kanggo ngliwati lan upload pigura pisanan.

## Syarat

ComfyUI 0.34.0+, 12 GB VRAM (8 GB bisa kanggo cepet / kurang-resolusi), 32 GB RAM dianjurake, ~ 35 GB disk; Windows utawa Linux.

## Cathetan

- Ing 720p / 20 langkah sistem RAM luwih ketat tinimbang VRAM; kurang RAM bisa beku kabeh mesin.
- Konfigurasi sing gagal mbukak (contone 121 pigura) didokumentasikake kanthi jujur ing pungkasan README Cina.

## Lisensi & Kredit

[MIT](../../../LICENSE); hak cipta model duweni penerbit masing-masing, delengen PENGERMAN lan DOC/models.md.

---

Kanggo rincian liyane, gambar layar lan dokumentasi lengkap, deleng [README Cina sing Diprasajahi Lengkap](../../../README.md)

