[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Una colleccion de workflows ComfyUI testats sus un laptop VRAM de 12 GB: 2 text-to-image + 3 text-to video workflows utilizant sonque los nòdes centralas de ComfyUI ⁇ pas de paquets de nòde personalizats, basta descargar los modèls e importar lo JSON.

## Caracteristicas

- 01 Z-Image Turbo Qualitat: 10242 → latent 1.5× → resamplar → RealESRGAN 4× → 30722, ~57 s/imatge mesurat
- 02 Z-Image Turbo Fast: dirècte 10242 per los esbòces de composicion, ~24 s/imatge mesurat
- 03/04/05 Wan2.2 TI2V-5B vidèos: 720p/20 pas ~8 min, 480p/16 pas ~3 min 40 s, 720p/6 pas + Turbo LoRA ~3 min 25 s
- Text-to-video per defaut; unbypass LoadImage per cambiar a imagen-a-vidèo. Tiled VAE decoding redusís l'usatge de VRAM
- Inclutz lo script de telecargament del modèl que se pòt reünir e los temps mesurats reals (pas d'estimatas)

## Començament rapid

Descargar los modèls: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB de ModelScope, resumable).
Copiar los fichièrs JSON de `workflows/` dins `<ComfyUI>/user/default/workflows/`, refrescar l'interfàcia web e dobrir via Workflow → Browse Workflows.
Per T2I basta de modificar lo prompt positiu; per T2V descriu tanben lo movement de la camèra (per exemple "panèl lent orizontal").
Per l'imatge en video, pressionatz Ctrl+B sus LoadImage dins lo grop 'image-to-video' per lo desviar e cargar un primièr quadre.

## Requèstas

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fonciona per rapid/bassa resolucion), 32 GB RAM recomandat, ~35 GB disc; Windows o Linux.

## Notas

- A 720p / 20 passes, la RAM del sistèma es mai fòrta que la VRAM; una RAM insufisenta pòt blocar tota la maquina.
- Las configuracions que capitèron pas de foncionar (per exemple 121 fotogramas) son documentadas a la fin del README chinés.

## Licéncia e credits

[MIT](../../../LICENSE); los dreches d'autor dels modèls apartenon als editorials respectius, veire NOTICE e docs/models.md.

---

Per mai de detalhs, caps d'escrans e documentacion complèta, véder lo [Completa README chinesa simplificada](../../../README.md)

