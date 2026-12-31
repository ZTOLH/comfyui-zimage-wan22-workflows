[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B

Una col·lecció de fluxos de treball ComfyUI realment provats en un ordinador portàtil VRAM de 12 GB: 2 fluxos de text a imatge + 3 fluxos de feina de text a vídeo utilitzant només els nodes centrals de ComfyUI ⁇ cap paquet de nodes personalitzats, només descarregueu els models i importa el JSON.

## Característiques

- 01 Z-Image Turbo Qualitat: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imatge mesurat
- 02 Z-Image Turbo Fast: directe 10242 per a esborranys de composició, ~ 24 s/imatge mesurat
- 03/04/05 Wan2.2 TI2V-5B vídeos: 720p / 20 passos ~ 8 min, 480p / 16 passos ~ 3 min 40 s, 720p / 6 passos + Turbo LoRA ~ 3 min 25 s
- Text-a-vídeo per defecte; desvia LoadImage per canviar a imatge-a-video.
- Inclou el guió de descàrrega del model que es pot reprendre i els temps mesurats reals (no estimacions)

## Un començament ràpid

Descarregar models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB de ModelScope, reanudable).
Copia els fitxers JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, actualitza la interfície web i obre a través de Workflow → Browse Workflows.
Per a T2I, només cal editar el missatge positiu; per a T2V, descriure també el moviment de la càmera (per exemple, "panoràmica horitzontal lenta").
Per a imatge-vídeo, premeu Ctrl+B en LoadImage al grup 'imatge-vídeo' per desviar-lo i carregar un primer fotograma.

## Requisits

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funciona per a resolució ràpida / baixa), 32 GB RAM recomanat, ~ 35 GB de disc; Windows o Linux.

## Notes

- A 720p / 20 passos la RAM del sistema és més estret que la VRAM; la RAM insuficient pot congelar tota la màquina.
- Les configuracions que no van funcionar (per exemple, 121 fotogrames) es documenten honestament al final del README xinès.

## Licència i crèdits

[MIT](../../../LICENSE); els drets d'autor dels models pertanyen als seus respectius editors, vegeu NOTICE i docs/models.md.

---

Per més detalls, captures d'escrí i documentació completa, consulteu el [Completa lectura simplificada xinesa](../../../README.md)

