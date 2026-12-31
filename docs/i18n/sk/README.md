[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kolekcia pracovných tokov ComfyUI skutočne testovaná na notebooku s 12 GB VRAM: 2 pracovné toky text-to-image + 3 text-to-video využívajúce iba základné uzly ComfyUI – žiadne vlastné balíčky uzlov, stačí stiahnuť modely a importovať JSON.

## Vytváranie

- 01 Z-Image Turbo kvalita: 1024² → latentný 1,5× → prevzorkovanie → RealESRGAN 4× → 3072², namerané ~57 s/obrázok
- 02 Z-Image Turbo Fast: priama 1024² pre návrhy kompozície, namerané ~24 s/obrázok
- 03/04/05 Wan2.2 TI2V-5B videá: 720p/20 krokov ~8 min, 480p/16 krokov ~3 min 40 s, 720p/6 krokov + Turbo LoRA ~3 min 25 s
- Predvolene prevod textu na video; zrušte obídenie LoadImage a prepnite na prechod z obrázka na video. Tiled VAE dekódovanie znižuje využitie VRAM
- Zahŕňa obnoviteľný skript na stiahnutie modelu a skutočné namerané načasovanie (nie odhady)

## Rýchly začiatok

Stiahnite si modely: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB z ModelScope, obnoviteľné).
Skopírujte súbory JSON zo `workflows/` do `<ComfyUI>/user/default/workflows/`, obnovte webové používateľské rozhranie a otvorte cez Workflow → Browse Workflows.
Pre T2I stačí upraviť kladnú výzvu; pre T2V tiež opísať pohyb kamery (napr. „pomalé horizontálne panorámovanie“).
Ak chcete prejsť z obrázka na video, stlačte Ctrl+B na LoadImage v skupine „image-to-video“, čím ho zrušíte a nahráte prvú snímku.

## Požiadavky

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funguje pre rýchle/nízke rozlíšenie), odporúča sa 32 GB RAM, ~35 GB disk; Windows alebo Linux.

## Poznámky

- Pri 720p / 20 krokoch je systémová RAM užšia ako VRAM; nedostatočná RAM môže zamrznúť celý stroj.
- Konfigurácie, ktoré sa nepodarilo spustiť (napr. 121 snímok), sú poctivo zdokumentované na konci čínskeho README.

## Licencia a kreditné prostriedky

[MIT](../../../LICENSE); autorské práva na model patria ich príslušným vydavateľom, pozrite si OZNÁMENIE a docs/models.md.

---

Ďalšie podrobnosti, screenshoty a úplná dokumentácia nájdete v [Úplné zjednodušené čínske čítačky](../../../README.md)

