[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · **Bahasa Indonesia** · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Paket Alur Kerja ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Kumpulan alur kerja ComfyUI yang benar-benar diuji pada laptop VRAM 12 GB: 2 teks-ke-gambar + 3 teks-ke-video hanya memakai node inti ComfyUI — tanpa paket node kustom, cukup unduh model dan impor JSON.

## Fitur Utama

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², terukur ~57 s/gambar
- 02 Z-Image Turbo Fast: langsung 1024² untuk draf komposisi, terukur ~24 s/gambar
- 03/04/05 Video Wan2.2 TI2V-5B: 720p/20 langkah ~8 menit, 480p/16 langkah ~3 menit 40 s, 720p/6 langkah + Turbo LoRA ~3 menit 25 s
- Default teks-ke-video; untuk gambar-ke-video nonaktifkan bypass LoadImage. Dekode VAE bertile mengurangi pemakaian VRAM
- Termasuk skrip unduh model yang dapat dilanjutkan dan waktu terukur nyata (bukan perkiraan)

## Mulai Cepat

Unduh model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB dari ModelScope, dapat dilanjutkan).
Salin berkas JSON dari `workflows/` ke `<ComfyUI>/user/default/workflows/`, segarkan UI web dan buka lewat Workflow → Browse Workflows.
Untuk T2I cukup ubah positive prompt; untuk T2V juga jelaskan gerakan kamera (mis. 'slow horizontal pan').
Untuk gambar-ke-video tekan Ctrl+B pada LoadImage di grup 'image-to-video' untuk melepas bypass dan unggah bingkai pertama.

## Persyaratan Sistem

ComfyUI 0.34.0+, VRAM 12 GB (8 GB masih bisa untuk cepat/resolusi rendah), RAM 32 GB disarankan, disk ~35 GB; Windows atau Linux.

## Catatan

- Pada 720p / 20 langkah, RAM sistem lebih ketat daripada VRAM; RAM kurang dapat membekukan seluruh mesin.
- Konfigurasi yang gagal dijalankan (mis. 121 bingkai) didokumentasikan jujur di akhir README bahasa Tionghoa.

## Lisensi & Kredit

[MIT](LICENSE); hak cipta model milik masing-masing penerbit, lihat NOTICE dan docs/models.md.

---

Untuk detail lengkap, tangkapan layar dan catatan teknis, lihat [Dokumentasi lengkap bahasa Mandarin](README.md)

