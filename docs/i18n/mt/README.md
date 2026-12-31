[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kollezzjoni ta 'flussi tax-xogħol ComfyUI attwalment ittestjati fuq laptop VRAM ta' 12 GB: 2 flussi tax-xogħol minn test għal immaġni + 3 flussi ta 'xogħol minn test għal vidjo li jużaw biss nodi ewlenin ComfyUI - l-ebda pakketti ta' nodi tad-dwana, tniżżel il-mudelli u timporta l-JSON.

## Karatteristiċi

- 01 Z-Image Turbo Kwalità: 1024² → moħbija 1.5× → kampjun mill-ġdid → RealESRGAN 4× → 3072², ~57 s/immaġini mkejla
- 02 Z-Image Turbo Fast: dirett 1024² għall-abbozzi tal-kompożizzjoni, ~24 s/immaġini mkejla
- 03/04/05 Wan2.2 Vidjows TI2V-5B: 720p/20 passi ~8 min, 480p/16 passi ~3 min 40 s, 720p/6 passi + Turbo LoRA ~3 min 25 s
- Test-to-video awtomatikament; unbypass LoadImage biex taqleb għal immaġni għal vidjo. Id-dekodifikazzjoni VAE bil-madum inaqqas l-użu tal-VRAM
- Jinkludi skript tat-tniżżil tal-mudell li jista' jerġa' jibda u ħinijiet reali mkejla (mhux stimi)

## Bidu malajr

Niżżel il-mudelli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB minn ModelScope, jerġa' jibda).
Ikkopja fajls JSON minn `workflows/` f'`<ComfyUI>/user/default/workflows/`, aġġorna l-UI tal-web u tiftaħ permezz Workflow → Browse Workflows.
Għal T2I biss editja l-pront pożittiv; għal T2V iddeskrivi wkoll il-moviment tal-kamera (eż. 'pan orizzontali bil-mod').
Għal immaġni għal vidjo, agħfas Ctrl+B fuq LoadImage fil-grupp 'immaġini għal vidjo' biex tneħħiha u ttella' l-ewwel qafas.

## Rekwiżiti

ComfyUI 0.34.0+, 12 GB VRAM (8 GB jaħdem għal fast/low-res), 32 GB RAM rakkomandat, ~ disk 35 GB; Windows jew Linux.

## Noti

- F'720p / 20 passi sistema RAM hija aktar stretta minn VRAM; RAM insuffiċjenti tista 'tiffriża l-magna kollha.
- Konfigurazzjonijiet li naqsu milli jaħdmu (eż. 121 frame) huma dokumentati b'mod onest fl-aħħar tar-README Ċiniż.

## Il-liċenzja u l-krediti

[MIT](../../../LICENSE); id-drittijiet tal-awtur tal-mudell jappartjenu lill-pubblikaturi rispettivi tagħhom, ara AVVIŻ u docs/models.md.

---

Għal aktar dettalji, skrinshots u dokumentazzjoni sħiħa, ara l- [QREDIJA KBISA Semplifikata taċ-Ċiniż](../../../README.md)

