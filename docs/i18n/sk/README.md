[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Súbor ComfyUI workflowov, ktoré boli skutočne testované na laptopi s 12 GB VRAM: 2 workflowy text-to-image a 3 workflowy text-to-video pomocou len základných uzlov ComfyUI – bez vlastných balíkov uzlov, stačí stiahnuť modely a importovať JSON.

## Vytváranie

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image merané
- 02 Z-Image Turbo Rýchle: priamo 1024² pre návrhy, ~24 s/image merané
- 03/04/05 Wan2.2 TI2V-5B videá: 720p/20 krokov ~8 min, 480p/16 krokov ~3 min 40 s, 720p/6 krokov + Turbo LoRA ~3 min 25 s
- Predvolené je text na video; odstránenie LoadImage pre prehľadanie na obrázok na video. Tiled VAE dekódovanie zníži použitie VRAM
- Zahŕňa skript pre obnovenie stiahnutia modelu a skutočne merané časy (nie odhady)

## Rýchly začiatok

Stiahnutie modelov: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB z ModelScope, obnoviteľné)
Skopírujte JSON súbory z `workflows/` do `<ComfyUI>/user/default/workflows/`, obnovte webový rozhranie a otvoríte cez Workflow → Prehľad pracovných postupov
Pre T2I stačí upraviť pozitívny prompt; pre T2V je potrebné opísať pohyb kamery (napr. „pozdný horizontálny pohyb“)
Pre obrázok na video stlačte Ctrl+B v LoadImage v skupine „obrázok na video“, aby ste odstránili blok a nahrali prvú rámec

## Požiadavky

ComfyUI 0.34.0+, 12 GB VRAM (8 GB je dostatočné pre rýchle/nižšiu rozlíšenie), 32 GB RAM odporúčané, ~35 GB disku; Windows alebo Linux

## Poznámky

- Pri 720p / 20 krokoch je pamäť systému úzkejší ako VRAM; nedostatočná pamäť môže zastaviť celý počítač
- Konfigurácie, ktoré sa nepodarilo spustiť (napr. 121 rámec), sú pravdivy opísané na konci čínskej README

## Licencia a kreditné prostriedky

[MIT](../../../LICENSE); autorské práva modelov patrí ich výrobcům, pozrite si NOTICE a súbor docs/models.md.

---

Ďalšie podrobnosti, screenshoty a úplná dokumentácia nájdete v [Úplné zjednodušené čínske čítačky](../../../README.md)

