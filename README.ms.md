[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · **Bahasa Melayu** · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Set Aliran Kerja ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Koleksi aliran kerja ComfyUI yang benar-benar diuji pada komputer riba 12 GB VRAM: 2 text-to-image + 3 text-to-video menggunakan nod teras ComfyUI sahaja — tiada pakej nod tersuai, cuma muat turun model dan import JSON.

## Ciri Utama

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/imej diukur
- 02 Z-Image Turbo Fast: terus 1024² untuk draf komposisi, ~24 s/imej diukur
- 03/04/05 video Wan2.2 TI2V-5B: 720p/20 langkah ~8 min, 480p/16 langkah ~3 min 40 s, 720p/6 langkah + Turbo LoRA ~3 min 25 s
- Lalai text-to-video; nyahpintas LoadImage untuk image-to-video. Penyahkodan VAE berjubin mengurangkan penggunaan VRAM
- Termasuk skrip muat turun model yang boleh disambung semula dan masa yang benar-benar diukur (bukan anggaran)

## Mula Pantas

Muat turun model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB daripada ModelScope, boleh disambung semula).
Salin fail JSON daripada `workflows/` ke `<ComfyUI>/user/default/workflows/`, muat semula antara muka web dan buka melalui Workflow → Browse Workflows.
Untuk T2I cuma sunting prompt positif; untuk T2V terangkan juga pergerakan kamera (contoh 'slow horizontal pan').
Untuk image-to-video tekan Ctrl+B pada LoadImage dalam kumpulan 'image-to-video' untuk menyahtapisan dan memuat naik bingkai pertama.

## Keperluan Sistem

ComfyUI 0.34.0+, 12 GB VRAM (8 GB berfungsi untuk mod pantas/resolusi rendah), 32 GB RAM disyorkan, ~35 GB cakera; Windows atau Linux.

## Nota

- Pada 720p / 20 langkah memori sistem lebih ketat daripada VRAM; RAM tidak mencukupi boleh membekukan seluruh mesin.
- Konfigurasi yang gagal dijalankan (contoh 121 bingkai) didokumentasikan dengan jujur di akhir README Cina.

## Lesen & Penghargaan

[MIT](LICENSE); hak cipta model milik penerbit masing-masing, lihat NOTICE dan docs/models.md.

---

Untuk butiran lengkap, tangkapan skrin dan nota teknikal, lihat [Dokumentasi penuh bahasa Cina](README.md)

