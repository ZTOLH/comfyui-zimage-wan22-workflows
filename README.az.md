[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · **Azərbaycan** · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI İş Axını Dəsti · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM-lı noutbukda həqiqətən sınaqdan keçirilmiş ComfyUI iş axınları: yalnız ComfyUI əsas düyünləri ilə 2 text-to-image + 3 text-to-video — xüsusi düyün paketləri yoxdur, modelləri yükləyib JSON-u idxal edin.

## Əsas Xüsusiyyətlər

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ölçülüb ~57 s/şəkil
- 02 Z-Image Turbo Fast: kompozisiya eskizləri üçün birbaşa 1024², ölçülüb ~24 s/şəkil
- 03/04/05 Wan2.2 TI2V-5B videoları: 720p/20 addım ~8 dəq, 480p/16 addım ~3 dəq 40 s, 720p/6 addım + Turbo LoRA ~3 dəq 25 s
- Standart olaraq text-to-video; image-to-video üçün LoadImage bypass-ını qaldırın. Plitəli VAE dekodlaşdırma VRAM istifadəsini azaldır
- Bərpa oluna bilən model yükləmə skripti və həqiqətən ölçülmüş vaxtlar (təxmin deyil) daxildir

## Sürətli Başlanğıc

Modelləri yükləyin: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope-dan ~35 GB, bərpa oluna bilər).
`workflows/` qovluğundan JSON fayllarını `<ComfyUI>/user/default/workflows/` qovluğuna kopyalayın, veb interfeysi yeniləyin və Workflow → Browse Workflows ilə açın.
T2I üçün yalnız müsbət promptu redaktə edin; T2V üçün kamera hərəkətini də təsvir edin (məs. 'slow horizontal pan').
image-to-video üçün 'image-to-video' qrupundakı LoadImage üzərində Ctrl+B basıb bypass-ı qaldırın və ilk kadrı yükləyin.

## Sistem Tələbləri

ComfyUI 0.34.0+, 12 GB VRAM (sürətli/aşağı keyfiyyətli rejimlər üçün 8 GB kifayət), 32 GB RAM tövsiyə, ~35 GB disk; Windows və ya Linux.

## Qeydlər

- 720p / 20 addımda sistem RAM-ı VRAM-dan daha sıxdır; çatışmayan RAM bütün maşını dondura bilər.
- İşə düşməyən konfiqurasiyalar (məs. 121 kadr) Çin README-nin sonunda vicdanla qeyd edilmişdir.

## Lisenziya və Kreditlər

[MIT](LICENSE); modellərin müəllif hüquqları müvafiq nəşrçilərə məxsusdur, NOTICE və docs/models.md-ə baxın.

---

Bütün detallar, ekran görüntüləri və texniki qeydlər üçün baxın [Tam Çin sənədləri](README.md)

