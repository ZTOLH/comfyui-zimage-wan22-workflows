[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Suite de flux de treball ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Una col·lecció de fluxos de treball ComfyUI provats en un ordinador portàtil VRAM de 12 GB: 2 fluxos de treball de text a imatge + 3 de text a vídeo utilitzant només nodes bàsics de ComfyUI; no hi ha paquets de nodes personalitzats, només cal que baixeu els models i importeu el JSON.

## Característiques

- 01 Qualitat Turbo d'Imatge Z: 1024² → 1,5× latent → torna a mostrejar → RealESRGAN 4× → 3072², ~57 s/imatge mesurada
- 02 Z-Image Turbo Fast: directe 1024² per a esborranys de composició, ~24 s/imatge mesurats
- 03/04/05 Vídeos Wan2.2 TI2V-5B: 720p/20 passos ~8 min, 480p/16 passos ~3 min 40 s, 720p/6 passos + Turbo LoRA ~3 min 25 s
- Text a vídeo per defecte; anul·leu LoadImage per canviar a imatge a vídeo. La descodificació VAE enrajolat redueix l'ús de VRAM
- Inclou un script de descàrrega de models reprèn i temps reals mesurats (no estimacions)

## Un començament ràpid

Descarregar models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB de ModelScope, reprèn).
Copieu fitxers JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, actualitzeu la interfície d'usuari web i obriu-los mitjançant Flux de treball → Explora els fluxos de treball.
Per a T2I, només cal editar el missatge positiu; per a T2V també descriu el moviment de la càmera (per exemple, "panorama horitzontal lenta").
Per a la imatge a vídeo, premeu Ctrl+B a LoadImage al grup "imatge a vídeo" per desviar-lo i carregar un primer fotograma.

## Requisits

ComfyUI 0.34.0+, 12 GB de VRAM (8 GB funciona per a ràpida/baixa resolució), 32 GB de RAM recomanada, ~35 GB de disc; Windows o Linux.

## Notes

- A 720p / 20 passos, la memòria RAM del sistema és més ajustada que la VRAM; una memòria RAM insuficient pot congelar tota la màquina.
- Les configuracions que no s'han pogut executar (per exemple, 121 fotogrames) es documenten honestament al final del README xinès.

## Licència i crèdits

[MIT](../../../LICENSE); els drets d'autor dels models pertanyen als seus respectius editors, vegeu AVIS i docs/models.md.

---

Per més detalls, captures d'escrí i documentació completa, consulteu el [Completa lectura simplificada xinesa](../../../README.md)

