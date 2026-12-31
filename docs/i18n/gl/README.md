[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Colección de workflows do ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Unha colección de workflows do ComfyUI realmente probados nun portátil de 12 GB de VRAM: 2 workflows de texto a imaxe + 3 workflows de texto a vídeo usando só nodos do núcleo do ComfyUI — sen packs de nodos personalizados, só descarga os modelos e importa os JSON.

## Características

- 01 Calidade Turbo Z-Image: 1024² → latente 1.5× → reempadronado → RealESRGAN 4× → 3072², ~57 s/imaxe medido
- 02 Z-Image Turbo Rápido: directo 1024² para bocas de composición, ~24 s/imaxe medido
- 03/04/05 Wan2.2 TI2V-5B vídeos: 720p/20 pasos ~8 min, 480p/16 pasos ~3 min 40 s, 720p/6 pasos + Turbo LoRA ~3 min 25 s
- Por defecto texto a vídeo; desactiva cargar imaxe para cambiar a imaxe a vídeo. Decodificación do VAE en mosaico reduce o uso de VRAM
- Inclúe script de descarga resumible de modelos e tiempos reais medidos (non estimados)

## Comezo rápido

Descargar modelos: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB desde ModelScope, resumible).
Copia os ficheiros JSON de `workflows/` en `<ComfyUI>/user/default/workflows/`, refresca a interface web e abre mediante Workflow → Browse Workflows.
Para T2I só edita o prompt positivo; para T2V tamén descibe o movemento da cámara (por exemplo: 'pan horizontal lento').
Para imaxe a vídeo, premi Ctrl+B no cargar imaxe no grupo de "imaxe a vídeo" para desactivar e subir unha primeira franxa.

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funciona para velocidade/low-res), 32 GB RAM recomendado, ~35 GB disco; Windows ou Linux.

## Notas

- A 720p / 20 pasos o uso da RAM do sistema é máis estreito que o de VRAM; unha RAM insuficiente pode congelar toda a máquina.
- Configuracións que non se executaron (por exemplo, 121 frases) están documentadas de forma honesta no final do README en chinés.

## Licencias e créditos

[MIT](../../../LICENSE); os dereitos de autor do modelo pertencen aos seus respectivos editores, vea a NOTA e docs/models.md.

---

Para máis detalles, capturas de pantalla e documentación completa, consulte o [Completo README en chino simplificado](../../../README.md)

