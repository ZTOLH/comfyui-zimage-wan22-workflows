[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI lan-fluxuaren suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI lan-fluxuen bilduma bat benetan probatu zen 12 GBko VRAM ordenagailuan: 2 testu-irudi + 3 testu-bideo-lan-fluxu ComfyUI core nodeak bakarrik erabiliz ⁇ ez dago modu egokirik, ereduak deskargatu eta JSON inporta ezazu.

## Berezitasunak

- 01 Z- Irudiaren Turbo kalitatea: 10242 → latentea 1.5× → berrantolatzea → RealESRGAN 4× → 30722, ~57 s/irudia neurtzen
- 02 Z-Image Turbo Fast: zuzenean 10242 konposatu zirriborroetarako, ~ 24 s/irudian neurtzen da
- 03/04/05 Wan2.2 TI2V-5B bideoak: 720p/20 urrats ~8 min, 480p/16 urrats ~3 min 40 s, 720p/6 urrats + Turbo LoRA ~3 min 25 s
- Teksto-bideoaren bidez, ez da beharrezkoa LoadImage-a gainditzea irudi-bideoan pasatzeko.
- Modeloaren deskarga-eskriptura berreskuragarria eta neurtu diren denbora errealak barne hartzen ditu (ez da estimatzen).

## Azkar hasi

Deskarga egiteko moduluak: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ModelScope-tik, berreraiki daiteke).
JSON fitxategiak `workflows/`tik `<ComfyUI>/user/default/workflows/`ra kopiatu, webeko interfazea berritzen eta Workflow → Browse Workflows bidez ireki.
T2I-rako, besterik gabe, erantzuna zuzendu; T2V-rentzat, kamera mugimendua ere deskribatu (adibidez, "pan horizontala motza").
Irudi-bideoak egiteko, sakatu Ctrl+B LoadImage 'irudi-bideo' taldean eta lehenengo fotograma igo.

## Beharrezkoak

ComfyUI 0.34.0+, 12 GB VRAM (8 GB azkarra/resoluzio baxukoak), 32 GB RAM gomendatua, ~ 35 GB disko; Windows edo Linux.

## Oharrak

- 720p / 20 pausoetan sistema RAM VRAM baino estuagoa da; RAM nahikorik gabe makina osoa izoztu daiteke.
- Ez ziren konfigurazioak (adibidez, 121 fotograma) dokumentatuta daude zintzo Txinako READMEaren amaieran.

## Lizentzia eta kredituak

[MIT](../../../LICENSE); ereduen egile eskubideak beren argitaletxeei dagozkie, ikusi Oharra eta docs/models.md.

---

Informazio gehiago, pantaila-irudiak eta dokumentazio osoa [Txinatar Hizkuntza Sinplifikatuaren Irakurketa](../../../README.md)

