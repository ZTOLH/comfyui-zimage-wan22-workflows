[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kumpulan alur kerja ComfyUI anu sabenerna diuji dina laptop VRAM 12 GB: 2 alur kerja teks-ka-gambar + 3 alur kerja téks-ka-video ngagunakeun ngan ukur simpul inti ComfyUI ⁇ teu aya pak simpul khusus, ngan saukur ngaunduh modél sareng ngimpor JSON.

## Fitur-fitur

- 01 Z-Gambar Turbo Quality: 10242 → laten 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/gambar diukur
- 02 Z-Gambar Turbo Fast: langsung 10242 pikeun draf komposisi, ~ 24 s / gambar diukur
- 03/04/05 Wan2.2 TI2V-5B video: 720p / 20 hambalan ~ 8 mnt, 480p / 16 hambalan ~ 3 min 40 s, 720p / 6 hambalan + Turbo LoRA ~ 3 mnt 25 s
- Téks-to-video sacara standar; unbypass LoadImage pikeun pindah ka gambar-to-videona.
- Ngawengku resumable modél download naskah jeung real diukur timings (teu perkiraan)

## Mimiti Gancang

Ngundeur modél: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ti ModelScope, resumable).
Nyalin payil JSON ti `workflows/` kana `<ComfyUI>/user/default/workflows/`, nyegerkeun UI wéb sareng buka via Workflow → Browse Workflows.
Pikeun T2I ngan ngédit ajakan positif; pikeun T2V ogé ngajelaskeun gerak kaméra (misalna 'pan horizontal lambat').
Pikeun gambar-ka-video, pencét Ctrl+B dina LoadImage di grup 'gambar-ka-videona' pikeun unbypass jeung ngamuat hiji pigura kahiji.

## Syarat

ComfyUI 0.34.0+, 12 GB VRAM (8 GB dianggo pikeun gancang / résolusi rendah), 32 GB RAM disarankeun, ~ 35 GB disk; Windows atanapi Linux.

## Catetan

- Dina 720p / 20 léngkah sistem RAM langkung ketat tibatan VRAM; RAM anu henteu cekap tiasa beku sadayana mesin.
- Konfigurasi anu gagal dijalankeun (misalna 121 pigura) didokumentasikeun sacara jujur dina tungtung README Cina.

## Lisénsi & Kredit

[MIT](../../../LICENSE); hak cipta modél milik penerbit masing-masing, tingali PERHATOSAN jeung docs/models.md.

---

Pikeun leuwih jéntré, screenshots jeung dokuméntasi lengkep, tingali [Bacaan Basa Cina Nu Dibasajankeun](../../../README.md)

