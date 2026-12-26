[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Pachet de fluxuri ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

O colecție de fluxuri ComfyUI testate efectiv pe un laptop cu 12 GB VRAM: 2 text-to-image + 3 text-to-video folosind doar nodurile de bază ComfyUI — fără pachete de noduri personalizate, doar descarcă modelele și importă JSON.

## Funcții principale

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/imagine măsurat
- 02 Z-Image Turbo Fast: direct 1024² pentru schițe de compoziție, ~24 s/imagine măsurat
- 03/04/05 videoclipuri Wan2.2 TI2V-5B: 720p/20 pași ~8 min, 480p/16 pași ~3 min 40 s, 720p/6 pași + Turbo LoRA ~3 min 25 s
- Implicit text-to-video; dezactivează bypass-ul LoadImage pentru image-to-video. Decodarea VAE în dale reduce utilizarea VRAM
- Include script de descărcare resumabilă a modelelor și timpi măsurați efectiv (nu estimări)

## Pornire rapidă

Descarcă modelele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB de pe ModelScope, resumabil).
Copiază fișierele JSON din `workflows/` în `<ComfyUI>/user/default/workflows/`, reîmprospătează interfața web și deschide prin Workflow → Browse Workflows.
Pentru T2I modifică doar promptul pozitiv; pentru T2V descrie și mișcarea camerei (de ex. 'slow horizontal pan').
Pentru image-to-video apasă Ctrl+B pe LoadImage în grupul 'image-to-video' pentru a elimina bypass-ul și a încărca primul cadru.

## Cerințe de sistem

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funcționează pentru moduri rapide/rezoluție mică), 32 GB RAM recomandat, ~35 GB disc; Windows sau Linux.

## Note

- La 720p / 20 pași memoria sistemului este mai limitată decât VRAM; RAM insuficient poate îngheța întreaga mașină.
- Configurațiile care nu au rulat (de ex. 121 de cadre) sunt documentate onest la finalul README-ului chinezesc.

## Licență și credite

[MIT](../../../LICENSE); drepturile de autor asupra modelelor aparțin editorilor lor, vezi NOTICE și docs/models.md.

---

Pentru detalii complete, capturi de ecran și note tehnice, consultați [Documentație completă în chineză](../../../README.md)

