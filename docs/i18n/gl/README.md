[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Unha colección de fluxos de traballo ComfyUI realmente probados nun portátil VRAM de 12 GB: 2 fluxos de texto a imaxe + 3 de texto a vídeo usando só os nodos principais de ComfyUI ⁇ sen paquetes de nodos personalizados, simplemente descarga os modelos e importa o JSON.

## Características

- 01 Z-Image Turbo Calidade: 10242 → latente 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imagen medida
- 02 Z-Image Turbo Fast: directo 10242 para borradores de composición, ~ 24 s/imagen medida
- 03/04/05 Wan2.2 TI2V-5B vídeos: 720p/20 pasos ~8 min, 480p/16 pasos ~3 min 40 s, 720p/6 pasos + Turbo LoRA ~3 min 25 s
- Text-to-video por defecto; unbypass LoadImage para cambiar a imagen-a-vídeo.
- Incluíndo o script de descarga do modelo reanudable e os tempos medidos reais (non as estimacións)

## Comezo rápido

Descargar modelos: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB de ModelScope, reanudable).
Copia os ficheiros JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, actualiza a interface web e abre a través de Workflow → Browse Workflows.
Para T2I só é necesario editar o sinal positivo; para T2V tamén describir o movemento da cámara (por exemplo, "pan horizontal lento").
Para converter imaxe a vídeo, premer Ctrl+B en LoadImage no grupo 'image-to-video' para desvialo e cargar un primeiro fotograma.

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funciona para resolución rápida / baixa), 32 GB RAM recomendado, ~ 35 GB de disco; Windows ou Linux.

## Notas

- A 720p / 20 pasos, a memoria RAM do sistema é máis compacta que a VRAM; a memoria RAM insuficiente pode congelar toda a máquina.
- As configuracións que non funcionaron (por exemplo, 121 fotogramas) están documentadas honestamente ao final do README chinés.

## Licencias e créditos

[MIT](../../../LICENSE); os dereitos de autor dos modelos pertencen aos seus respectivos editores, véxase NOTICE e docs/models.md.

---

Para máis detalles, capturas de pantalla e documentación completa, consulte o [Completo README en chino simplificado](../../../README.md)

