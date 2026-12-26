[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Una colleccion de flumes de trabalh ComfyUI en realitat testats sus un laptop VRAM de 12 GB: 2 flums de trabalh text-to-image + 3 text-to‐video utilizant pas que los nòds centraus ComfyUI ⁇ pas cap de pacs de nòds personalizats, basta descargar los modèls e importar lo JSON.

## Caracteristicas

- 01 Z-Image Turbo Qualitat: 10242 → latent 1,5× → reesamplament → RealESRGAN 4× → 30722, ~57 s/imatge mesurat
- 02 Z-Image Turbo Fast: dirècte 10242 per los dessenhs de composicion, ~ 24 s/imatge mesurat
- 03/04/05 Wan2.2 TI2V-5B vidèos: 720p/20 passes ~ 8 min, 480p/16 passes ~ 3 min 40 s, 720p/6 passes + Turbo LoRA ~ 3 min 25 s
- Tèxte a video per defaut; desvirar LoadImage per cambiar a imatge a video.
- Inclutz lo scripte de descarga del modèl resumable e los temps mesurats reals (pas estimats)

## Començament rapid

Modèls de descargament: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB de ModelScope, resumable).
Copia de fichièrs JSON de `workflows/` en `<ComfyUI>/user/default/workflows/`, refrejèt l'interfaça web e o desvolopèt via Workflow → Browse Workflows.
Per T2I, basta de modificar lo prompt positiu; per T2V descriu tanben lo movement de la camèra (per exemple "pan horizontal lent").
Per imagen a video, pressionar Ctrl+B sus LoadImage dins lo grop 'image-to-video' per lo desviar e cargar un primièr quadre.

## Requèstas

ComfyUI 0.34.0+, 12 GB de VRAM (8 GB fonciona per la rapiditat/bassa resolucion), 32 GB de RAM recomandada, ~35 GB de disc; Windows o Linux.

## Notas

- A 720p / 20 passes, la RAM del sistèma es mai estricta que la VRAM; una RAM insufís pòt congelhar tota la maquina.
- Las configuracions que se son pas executadas (p. ex., 121 quadres) son documentadas de biais onest a la fin del README chinés.

## Licéncia e credits

[MIT](../../../LICENSE); los dreches d'autor del modèl apartenon a lors respectives editors, veire NOTICE e docs/models.md.

---

Per mai de detalhs, caps d'escrans e documentacion complèta, véder lo [Completa README chinesa simplificada](../../../README.md)

