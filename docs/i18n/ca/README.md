[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Suite de workflows de ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Una col·lecció de workflows de ComfyUI realment provats en un laptop amb 12 GB de VRAM: 2 workflows de text a imatge + 3 workflows de text a vídeo, utilitzant només nodes bàsics de ComfyUI — sense paquets de nodes personalitzats, només descarregar els models i importar els JSON

## Característiques

- 01 Qualitat Turbo Z-Image: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/imatge mesurat
- 02 Z-Image Turbo Ràpid: directe 1024² per a bosques de composició, ~24 s/imatge mesurat
- Videos Wan2.2 TI2V-5B: 720p/20 passos ~8 min, 480p/16 passos ~3 min 40 s, 720p/6 passos + Turbo LoRA ~3 min 25 s
- Per defecte text a vídeo; desactiva LoadImage per passar a imatge a vídeo. Decodificació VAE en quadres redueix l'ús de VRAM
- Inclou un script de descàrrega de model reparable i temps mesurats realment (no estimacions)

## Un començament ràpid

Descarregar models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB des del ModelScope, reparable)
Copiar els fitxers JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, actualitzar l'interfície web i obrir via Workflow → Browse Workflows
Per T2I només edita la prompt positiu; per T2V també descriu el moviment de càmera (per exemple: 'pan horitzontal lent')
Per imatge a vídeo, prem Ctrl+B al LoadImage dins el grup 'imatge a vídeo' per desactivar-lo i carregar la primera imatge

## Requisits

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funciona per a ràpids/baix resolució), 32 GB RAM recomanat, ~35 GB disc; Windows o Linux

## Notes

- A 720p / 20 passos la memòria RAM és més estreta que la VRAM; una RAM insuficient pot fer que l'equip es bloqueje
- Configuracions que no han pogut executar (per exemple, 121 marques) són documentades de manera honesta al final del README en xinès

## Licència i crèdits

[MIT](../../../LICENSE); els drets d'autor del model pertanyen a els seus editors respectius, veure NOTICE i docs/models.md.

---

Per més detalls, captures d'escrí i documentació completa, consulteu el [Completa lectura simplificada xinesa](../../../README.md)

