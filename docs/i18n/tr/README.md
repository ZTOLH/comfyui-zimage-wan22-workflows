[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI İş Akışı Paketi · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM'lı dizüstü bilgisayarda gerçekten test edilmiş ComfyUI iş akışları koleksiyonu: yalnızca ComfyUI çekirdek düğümleriyle 2 metinden-görsele + 3 metinden-videoya iş akışı — özel düğüm paketi yok, modelleri indirip JSON'u içe aktarmanız yeterli.

## Ana Özellikler

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → yeniden örnekleme → RealESRGAN 4× → 3072², ölçülen ~57 s/görsel
- 02 Z-Image Turbo Fast: kompozisyon taslağı için doğrudan 1024², ölçülen ~24 s/görsel
- 03/04/05 Wan2.2 TI2V-5B videoları: 720p/20 adım ~8 dk, 480p/16 adım ~3 dk 40 s, 720p/6 adım + Turbo LoRA ~3 dk 25 s
- Varsayılan metinden-videoya; görselden-videoya geçmek için LoadImage bypass'ını kaldırın. Döşemeli VAE çözümlemesi VRAM kullanımını azaltır
- Sürdürülebilir model indirme betiği ve gerçek ölçülmüş süreler (tahmin değil) içerir

## Hızlı Başlangıç

Modelleri indirin: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope'dan ~35 GB, sürdürülebilir).
`workflows/` içindeki JSON dosyalarını `<ComfyUI>/user/default/workflows/` klasörüne kopyalayın, web arayüzünü yenileyin ve Workflow → Browse Workflows ile açın.
T2I için yalnızca positive prompt'u düzenleyin; T2V için kamera hareketini de tarif edin (ör. 'slow horizontal pan').
Görselden-videoya için 'image-to-video' grubundaki LoadImage üzerinde Ctrl+B'ye basıp bypass'ı kaldırın ve ilk kareyi yükleyin.

## Sistem Gereksinimleri

ComfyUI 0.34.0+, 12 GB VRAM (hızlı/düşük çözünürlük için 8 GB da çalışır), 32 GB RAM önerilir, ~35 GB disk; Windows veya Linux.

## Notlar

- 720p / 20 adımda sistem RAM'i VRAM'dan daha dar olur; yetersiz RAM tüm makineyi dondurabilir.
- Çalıştırılamayan yapılandırmalar (ör. 121 kare) Çince README'nin sonunda dürüstçe belgelenmiştir.

## Lisans ve Katkılar

[MIT](../../../LICENSE); model telif hakları ilgili yayıncılarına aittir, bkz. NOTICE ve docs/models.md.

---

Tüm ayrıntılar, ekran görüntüleri ve teknik notlar için bkz. [Tam Çince Belgeler](../../../README.md)

