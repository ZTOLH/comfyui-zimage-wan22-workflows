[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Una colleccion de fluxes de trabalh ComfyUI testats sus un ordinator portable de 12 Go VRAM: 2 fluxes de trabalh tèxte-a-imatge + 3 tèxte-a-vidèo en utilizant sonque de nœuds de còr ComfyUI — pas de paquets de nœuds personalizats, basta de telecargar los modèls e d'importar lo JSON.

## Caracteristicas

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/imatge mesurat
- 02 Z-Image Turbo Fast: 10242 dirècte pels borrolhons de composicion, ~24 s/imatge mesurat
- 03/04/05 Wan2.2 TI2V-5B vidèos: 720p/20 pas ~8 min, 480p/16 pas ~3 min 40 s, 720p/6 pas + Turbo LoRA ~3 min 25 s
- Tèxte-vidèo per defaut; descontornar LoadImage per passar a imatge-a-vidèo. Lo decodatge VAE de mosaïc redusís l'utilizacion de VRAM
- Inclutz l'escript de telecargament de modèl reprenable e los moments mesurats reals (pas d'estimacions)

## Començament rapid

Modèls de telecargament: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 Go dempuèi ModelScope, reprenable).
Copiatz los fichièrs JSON de `workflows/` dins `<ComfyUI>/user/default/workflows/`, actualizatz l'IU web e dobrissètz via Flux de trabalh → Navigar pels fluxes de trabalh.
Per T2I sufís de modificar l'invitacion positiva; per T2V descrivètz tanben lo movement de la camèra (p. ex. 'panorama orizontala lenta').
Per imatge-a-vidèo, quichatz Ctrl+B sus LoadImage dins lo grop 'imatge-a-vidèo' per lo descontornar e mandar un primièr imatge.

## Requèstas

ComfyUI 0.34.0+, 12 Go de VRAM (8 Go fonciona per la resolucion rapida/bassa), 32 Go de RAM recomandat, ~35 Go de disc; Windows o Linux.

## Notas

- A 720p / 20 pas la RAM del sistèma es mai estrecha que la VRAM; una RAM insufisenta pòt gelar tota la maquina.
- Las configuracions que capitèron pas d'executar (per exemple 121 imatges) son documentadas onèstament a la fin del README chinés.

## Licéncia e credits

[MIT](../../../LICENSE); los dreches d'autor del modèl apartenon a lors editors respectius, veire NOTICE e docs/models.md.

---

Per mai de detalhs, caps d'escrans e documentacion complèta, véder lo [Completa README chinesa simplificada](../../../README.md)

