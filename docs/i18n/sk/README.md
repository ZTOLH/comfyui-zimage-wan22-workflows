[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Zbierka pracovných postupov ComfyUI bola skutočne testovaná na portfóliách VRAM s rozlohou 12 GB: 2 text-to-image + 3 text-to -video pracovné postupy pomocou iba jadrových uzlov ComfyUI ⁇ žiadne vlastné uzly, stačí stiahnuť modely a importovať JSON.

## Vytváranie

- 01 Z-Image Turbo Kvalita: 10242 → latenčné 1,5× → opätovné vzorky → RealESRGAN 4× → 30722, ~57 s/obraz meraný
- 02 Z-Image Turbo Fast: priame 10242 pre návrhy kompozície, merané ~ 24 s/obraz
- 03/04/05 Wan2.2 TI2V-5B videá: 720p/20 kroky ~ 8 min, 480p/16 kroky ~ 3 min 40 s, 720p/6 kroky + Turbo LoRA ~ 3 min 25 s
- Text-to-video predvolene; prejsť LoadImage pre prechod na obrázok-to-video.
- Zahŕňa opätovne preberateľný modelový stiahnutie skript a skutočné merané načasovanie (nie sú odhady)

## Rýchly začiatok

Modelky pre stiahnutie: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB z ModelScope, opätovné).
Kopírovať súbory JSON z `workflows/` do `<ComfyUI>/user/default/workflows/`, osviežiť webový UI a otvoriť cez Workflow → Prehľadávať pracovné postupy.
V prípade T2I jednoducho upravte pozitívny bod; v prípade T2V tiež popíšte pohyb fotoaparátu (napr. "pomalá horizontálna panel").
Ak chcete obrázok na video, stlačte tlačidlo Ctrl+B v skupine LoadImage v časti "obraz na video", aby ste ho odbočili a nahráli prvý rámec.

## Požiadavky

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funguje pre rýchle/ nízke rozlíšenie), odporúčané 32 GB RAM, disky s objemom ~ 35 GB; Windows alebo Linux.

## Poznámky

- Pri 720p / 20 krokov je systém RAM prísnejší ako VRAM; nedostatočný RAM môže zmraziť celý stroj.
- Konfigurácie, ktoré sa nevyvinuli (napr. 121 rámov), sú čestne dokumentované na konci čínskeho README.

## Licencia a kreditné prostriedky

[MIT](../../../LICENSE); autorské práva na vzor patria ich príslušným vydavateľom, pozri POZNÁVANIE a doklady/models.md.

---

Ďalšie podrobnosti, screenshoty a úplná dokumentácia nájdete v [Úplné zjednodušené čínske čítačky](../../../README.md)

