[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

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

[MIT](../../../LICENSE); modellərin müəllif hüquqları müvafiq nəşrçilərə məxsusdur, NOTICE və docs/models.md-ə baxın.

---

Bütün detallar, ekran görüntüləri və texniki qeydlər üçün baxın [Tam Çin sənədləri](../../../README.md)

