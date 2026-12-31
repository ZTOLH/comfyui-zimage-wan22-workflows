[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B

Zbierka pracovných postupov ComfyUI skutočne testovaných na 12 GB VRAM notebooku: 2 text-to-image + 3 text-to video pracovné postupy s použitím iba základných uzlov ComfyUI ⁇ žiadne vlastné balíky uzlov, stačí stiahnuť modely a importovať JSON.

## Vytváranie

- 01 Z-Image Turbo Kvalita: 10242 → latentné 1,5× → resampling → RealESRGAN 4× → 30722, ~57 s/zmeraný obraz
- 02 Z-Image Turbo Fast: priame 10242 pre kompozičné návrhy, ~ 24 s/zmeraný obraz
- 03/04/05 Wan2.2 TI2V-5B videá: 720p / 20 krokov ~ 8 min, 480p / 16 krokov ~ 3 min 40 s, 720p / 6 krokov + Turbo LoRA ~ 3 min 25 s
- Text-to-video v predvolenom nastavení; vynechajte LoadImage, aby ste prešli na obraz-to-videu. Dekódovanie VAE s dlaždicami znižuje spotrebu VRAM
- Zahŕňa obnoviteľný skript na stiahnutie modelu a skutočné namerané časové intervaly (nie odhady)

## Rýchly začiatok

Stiahnuť modely: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB z ModelScope, obnoviteľné).
Kopírujte súbory JSON z `workflows/` do `<ComfyUI>/user/default/workflows/`, obnovte webové používateľské rozhranie a otvorte ich prostredníctvom Workflow → Browse Workflows.
Pre T2I stačí upraviť pozitívny výzvač; pre T2V opíšte aj pohyb kamery (napr. "pomalé horizontálne posunutie").
Ak chcete obrázok na video, stlačte kláves Ctrl+B na položku LoadImage v skupine "obrátenie obrazu na video", aby ste ho vynechali a nahrali prvý rám.

## Požiadavky

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funguje pre rýchle/nízke rozlíšenie), 32 GB RAM odporúčané, ~35 GB disk; Windows alebo Linux.

## Poznámky

- Pri 720p / 20 krokoch je systémová pamäť RAM tesnejšia ako VRAM; nedostatočná pamäť RAM môže zmraziť celý stroj.
- Konfigurácie, ktoré sa nepodarilo spustiť (napr. 121 rámcov), sú úprimne zdokumentované na konci čínskeho README.

## Licencia a kreditné prostriedky

[MIT](../../../LICENSE); autorské práva na modely patria ich príslušným vydavateľom, pozri UPOZORNENIE a docs/models.md.

---

Ďalšie podrobnosti, screenshoty a úplná dokumentácia nájdete v [Úplné zjednodušené čínske čítačky](../../../README.md)

