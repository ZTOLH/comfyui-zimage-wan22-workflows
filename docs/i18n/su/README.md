[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Komplikasi ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kumpulan workflow ComfyUI yang sebenarnya diuji di laptop 12 GB VRAM: 2 workflow text-to-image + 3 workflow text-to-video, muna gunaan node dasar ComfyUI — tanpa paket node khusus, cuma unduh model sareng impor JSON.

## Fitur-fitur

- 01 Z-Image Turbo Kualitas: 1024² → latens 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/gambar diukur
- 02 Z-Image Turbo Cepat: langsung 1024² untuksketsa komposisi, ~24 s/gambar diukur
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 langkah ~8 menit, 480p/16 langkah ~3 menit 40 detik, 720p/6 langkah + Turbo LoRA ~3 menit 25 detik
- Default teks ke video; unblock LoadImage utuk beralih ke gambar ke video. Deksoding VAE berbentuk petak mengurangi penggunaan VRAM
- Mengandung skrip unduhan model yang bisa dihentikan dan waktu eksekusi nyata (bukan perkiraan)

## Mimiti Gancang

Unduh model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB dari ModelScope, bisa dihentikan).
Salin file JSON dari `workflows/` ke `<ComfyUI>/user/default/workflows/`, segarkan antarmuka web, lalu buka melalui Workflow → Browse Workflows.
Untuk T2I hanya ubah prompt positif; untuk T2V juga deskripsikan gerakan kamera (misalnya 'pan horizontal perlahan').
Untuk gambar ke video, tekan Ctrl+B di LoadImage pada kelompok 'image-to-video' untuk melewatinya dan unggah frame pertama.

## Syarat

ComfyUI 0.34.0+, 12 GB VRAM (8 GB cukup untuk cepat/rendah resolusi), 32 GB RAM disarankan, ~35 GB disk; Windows atau Linux.

## Catetan

- Pada 720p / 20 langkah, memori sistem lebih ketat dibandingkan VRAM; memori yang tidak cukup bisa membuat mesin berhenti bekerja.
- Konfigurasi yang gagal dijalankan (misalnya 121 frame) dicatat secara jujur di akhir README bahasa Tiongkok.

## Lisénsi & Kredit

[MIT](../../../LICENSE); hak cipta model milik penerbit masing-masing, lihat NOTICE sareng docs/models.md.

---

Pikeun leuwih jéntré, screenshots jeung dokuméntasi lengkep, tingali [Bacaan Basa Cina Nu Dibasajankeun](../../../README.md)

