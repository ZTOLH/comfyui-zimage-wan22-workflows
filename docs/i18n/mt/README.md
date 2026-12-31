[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Il-Workflow Suite ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Ġabra ta' flussi ta' xogħol ComfyUI li fil-fatt ġew ittestjati fuq laptop b'VRAM ta' 12 GB: 2 fluss ta' ħidma minn test għal immaġni + 3 minn test għal vidjow bl-użu biss tal-nodes ewlenin ta' ComfyUI ⁇ l-ebda pakketti ta' nodi tad-dwana, sempliċement niżżel il-mudelli u timporta l-JSON.

## Karatteristiċi

- 01 Z-Image Turbo Kwalità: 10242 → latenti 1.5 × → resample → RealESRGAN 4 × → 30722, ~57 s/immaġni mkejla
- 02 Z-Image Turbo Fast: dirett 10242 għal abbozzi ta' kompożizzjoni, ~ 24 s/immaġni mkejla
- 03/04/05 Wan2.2 TI2V-5B vidjows: 720p / 20 passi ~ 8 min, 480p / 16 passi ~ 3 minuti 40 s, 720p / 6 passi + Turbo LoRA ~ 3 minuti 25 s
- Text-to-video default; unbypass LoadImage biex taqleb għal image-to- video. Tiled VAE decoding inaqqas l-użu tal-VRAM
- Jinkludi skript ta' download tal-mudell li jista' jerġa' jinġieb u ħinijiet imkejla reali (mhux stimi)

## Bidu malajr

Niżżel il-mudelli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB minn ModelScope, li jistgħu jerġgħu jinfetħu).
Ikopja fajls JSON minn `workflows/` għal `<ComfyUI>/user/default/workflows/`, iġġedded l-UI tal-web u ftaħ permezz ta' Workflow → Browse Workflows.
Għal T2I sempliċement iddatta l-prompt pożittiv; għal T2V iddeskrivi wkoll il-moviment tal-kamera (eż. "panoramija orizzontali bil-mod").
Għall-immaġni għal vidjo, agħfas Ctrl+B fuq LoadImage fil-grupp 'immaġni għall-vidjo' biex tevitaha u tqabbad l-ewwel qafas.

## Rekwiżiti

ComfyUI 0.34.0+, 12 GB VRAM (8 GB jaħdem għal riżoluzzjoni mgħaġġla / baxxa), 32 GB RAM rakkomandat, ~ 35 GB disk; Windows jew Linux.

## Noti

- F'720p / 20 pass, ir-RAM tas-sistema hija aktar stretta mill-VRAM; RAM insuffiċjenti tista' tiffriża l-magna kollha.
- Il-konfigurazzjonijiet li ma rnexxilhomx jitħaddmu (eż. 121 fotogramma) huma ddokumentati b'mod onest fit-tmiem tar-README Ċiniż.

## Il-liċenzja u l-krediti

[MIT](../../../LICENSE); id-drittijiet tal-awtur tal-mudelli jappartjenu għall-pubblikaturi rispettivi tagħhom, ara NOTICE u docs/models.md.

---

Għal aktar dettalji, skrinshots u dokumentazzjoni sħiħa, ara l- [QREDIJA KBISA Semplifikata taċ-Ċiniż](../../../README.md)

