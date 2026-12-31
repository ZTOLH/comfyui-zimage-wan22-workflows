[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI workflow batzuk, 12 GB VRAMeko laptop batean egiten diren, zehaztutakoak dira: 2 text-to-image + 3 text-to-video workflow, ComfyUI erdiko nodoen bidez — ez dagoen nodoen paketeak, baina modeloak deskargatu eta JSONa importatu behar ditu.

## Berezitasunak

- 01 Z-Image Turbo Kalitatea: 1024² → latente 1.5× → berrezarri → RealESRGAN 4× → 3072², ~57 s/izena egiten dugu
- 02 Z-Image Turbo Hiru: 1024² direkzioa komposizioen proiektuak erabiltzeko, ~24 s/izena egiten dugu
- Wan2.2 TI2V-5B videoak: 720p/20 pasoa ~8 min, 480p/16 pasoa ~3 min 40 seg, 720p/6 pasoa + Turbo LoRA ~3 min 25 seg
- Testua videoa daude; LoadImagea ez dagoelako aldatu behar da, irudi-egoera batean. Tiled VAE deskribatzailea VRAM erabilera txiki bat egiten du
- Modelen deskargak erabiltzen ditu eta aurreikustea ez du, ez da egiazkoak

## Azkar hasi

Modelen deskarga: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope-tik, berriz deskargatzeko)
`workflows/`-tik JSON fita kopiatu `<ComfyUI>/user/default/workflows/`-ra, web UIa berrezarri eta Workflow → Browse Workflows bidez ireki
T2I edo T2V edo irudi-egoera batean, positibo prompta editatu; T2V edo irudi-egoera batean, kamera-mugimendua deskribatu (adibidez: 'horizontala zehar mugitu')
Irudi-egoera videoan, LoadImagea 'irudi-egoera videoa' grupoan Ctrl+B presioa aplikatuz, ez dagoelako aldatu eta lehen irudi bat aurreikustu

## Beharrezkoak

ComfyUI 0.34.0+, 12 GB VRAM (8 GB arrakastarazko/txikiak, 32 GB RAM erabiltzen dugu, ~35 GB disko; Windows edo Linux

## Oharrak

- 720p / 20 pasoan, sistema RAMa zeharkatzen da VRAM bidez; RAM falta daitezkeen, egiazkoak ez dira
- Ez dagoela jokatu dauden konfigurazioak (adibidez, 121 irudi) Chineseari esker dokumentatuta dago, READMEaren aurretik.

## Lizentzia eta kredituak

[MIT](../../../LICENSE); model copyrighten pertsona zorionak dituzte, gauzatu NOTICE eta docs/models.md.

---

Informazio gehiago, pantaila-irudiak eta dokumentazio osoa [Txinatar Hizkuntza Sinplifikatuaren Irakurketa](../../../README.md)

