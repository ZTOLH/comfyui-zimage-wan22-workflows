[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Unha colección de fluxos de traballo ComfyUI realmente probado nun portátil VRAM 12 GB: 2 texto-a-imagen + 3 fluxos de trabajo texto-a video usando só nós principais ComfyUI ⁇ ningún paquete de nós personalizados, simplemente descarga os modelos e importa o JSON.

## Características

- 01 Z-Image Turbo Calidade: 10242 → latente 1,5× → reanálisis → RealESRGAN 4× → 30722, ~57 s/imagen medido
- 02 Z-Image Turbo Fast: directo 10242 para os rastros de composición, ~ 24 s/imagen medido
- 03/04/05 Wan2.2 TI2V-5B vídeos: 720p/20 pasos ~ 8 min, 480p/16 pasos ~ 3 min 40 s, 720p/6 pasos + Turbo LoRA ~ 3 min 25 s
- De texto a vídeo por defecto; desviar LoadImage para cambiar a imaxe a vídeo.
- Incluír scripts de descarga de modelos reutilizables e tempos medidos reais (non estimacións)

## Comezo rápido

Modelos de descarga: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB desde ModelScope, reiniciable).
Copia arquivos JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, refresca a interface web e abre a través do fluxo de traballo → navega por fluxos de traballo.
Para T2I, só se pode editar o prompt positivo; para T2V tamén describir o movemento da cámara (por exemplo, "pan horizontal lento").
Para a imaxe-a-vídeo, presione Ctrl+B en LoadImage no grupo 'imagen-a-video' para desvialo e cargar un primeiro fotograma.

## Requisitos

ComfyUI 0.34.0+, 12 GB de VRAM (8 GB funciona para alta/baxa resolución), 32 GB de RAM recomendada, ~ 35 GB de disco; Windows ou Linux.

## Notas

- A 720p / 20 pasos RAM do sistema é máis estreita que VRAM; non RAM suficiente pode congelar toda a máquina.
- As configuracións que non funcionaron (por exemplo, 121 fotogramas) están documentadas honestamente no final do README chinés.

## Licencias e créditos

[MIT](../../../LICENSE); os dereitos de autor do modelo pertencen aos seus respectivos editores, ver NOTICE e docs/models.md.

---

Para máis detalles, capturas de pantalla e documentación completa, consulte o [Completo README en chino simplificado](../../../README.md)

