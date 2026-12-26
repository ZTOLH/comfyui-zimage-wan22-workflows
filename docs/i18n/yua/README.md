[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Le software ku ts'aik jump'éel interfaz usuario intuitiva yéetel le funcionalidades avanzadas.

Una colección u flujos de trabajo ComfyUI probados ti' un portátil con 12 GB VRAM: 2 flujos texto-a-imagen + 3 flujos text-to-video utilizando solamente nodos centrales ComfyIU — sin paquetes nodo personalizados, simplemente descargar los modelos e importar el JSON.

## Características

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: directo 1024² utia'al borradores composición, ~24 s/imagen medido
- 03/04/05 Wan2.2 TI2V-5B videos: 720p / 20 pasos ~8 min, 480p/16 pasos ~3 minutos 40 s, 710p + Turbo LoRA ~3 min 25 s
- Texto-ti'-vídeo por defecto; desactiva LoadImage utia'al u cambiar ti' imagen-ti’-ví decodificación VAE en mosaico reduce el uso del VRAM
- Incluye le script descarga resumable u modelo yéetel tiempos reales medidos (no estimaciones)

## Inicio rápido

Descargar modelos: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ti' ModelScope, reanudable).
Copiar archivos JSON ti' `workflows/` u `<ComfyUI>/user/default/workflows/`, actualizar le interfaz web yéetel abierto vía Workflow → Browse Workflows.
T2I, editar le mensaje positivo; utia'al u T2V, describir le movimiento cámara (por ejemplo 'panorámica horizontal lenta').
Para u imagen-ti'-vídeo, presione Ctrl+B ti' LoadImage en el grupo 'imagen-ti’-víd...

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funciona utia'al u rápido/bajo-res), 32 GB RAM recomendado, ~35 GB disco; Windows wa Linux.

## Notas

- A 720p / 20 pasos le RAM u sistema jach más apretada ti' VRAM; insuficiente RAM ku puede congelar toda la máquina.
- Le configuraciones ku nook'okok u ejecutar (por ejemplo, 121 marcos) ku documentan honestamente ti' le final del chino README.

## Licencia & Créditos

[MIT](../../../LICENSE); le derechos u autor ti' le modelo ku pertenecen a sus respectivos editores, vea NOTICE y docs/models.md.

---

Para u ma'alo'ob detalles, capturas pantalla yéetel documentación completa, consulte le [Chino simplificado completo README](../../../README.md)

