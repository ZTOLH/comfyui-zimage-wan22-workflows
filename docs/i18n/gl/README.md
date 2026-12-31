[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Unha colección de fluxos de traballo ComfyUI realmente probados nun portátil VRAM de 12 GB: 2 fluxos de traballo de texto a imaxe + 3 de texto a vídeo usando só os nodos principais de ComfyUI; sen paquetes de nodos personalizados, só hai que descargar os modelos e importar o JSON.

## Características

- 01 Calidade Turbo Z-Image: 1024² → latente 1,5× → remostra → RealESRGAN 4× → 3072², ~57 s/imaxe medido
- 02 Z-Image Turbo Fast: directo 1024² para borradores de composición, ~24 s/imaxe medido
- 03/04/05 Vídeos Wan2.2 TI2V-5B: 720p/20 pasos ~8 min, 480p/16 pasos ~3 min 40 s, 720p/6 pasos + Turbo LoRA ~3 min 25 s
- Texto a vídeo por defecto; anular LoadImage para cambiar a imaxe a vídeo. A decodificación VAE en mosaico reduce o uso de VRAM
- Inclúe script de descarga de modelos reanudables e tempos reais medidos (non estimacións)

## Comezo rápido

Descargar modelos: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB de ModelScope, reanudable).
Copia ficheiros JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, actualice a IU web e ábrese mediante Fluxo de traballo → Explorar fluxos de traballo.
Para T2I só edita o indicador positivo; para T2V tamén describe o movemento da cámara (por exemplo, "panorama horizontal lento").
Para a imaxe a vídeo, preme Ctrl+B en LoadImage no grupo "imaxe a vídeo" para anulalo e cargar un primeiro fotograma.

## Requisitos

ComfyUI 0.34.0+, 12 GB de VRAM (8 GB funciona para rápida/baixa resolución), 32 GB de RAM recomendado, ~35 GB de disco; Windows ou Linux.

## Notas

- A 720p / 20 pasos a RAM do sistema é máis restrinxida que a VRAM; RAM insuficiente pode conxelar toda a máquina.
- As configuracións que non se executaron (por exemplo, 121 fotogramas) están documentadas honestamente ao final do README chinés.

## Licencias e créditos

[MIT](../../../LICENSE); os dereitos de autor dos modelos pertencen aos seus respectivos editores, consulte AVISO e docs/models.md.

---

Para máis detalles, capturas de pantalla e documentación completa, consulte o [Completo README en chino simplificado](../../../README.md)

