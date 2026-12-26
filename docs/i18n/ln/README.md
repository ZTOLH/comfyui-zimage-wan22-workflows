[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Lisangá ya misala ya ComfyUI emekamaki na ordinatɛrɛ ya VRAM ya 12 GB: 2 text-to-image + 3 text-to‐video workflows oyo esalemi bobele na ba nœuds de base ya Comfy UI ⁇ ata ba packs ya ba nœud te, kende kaka kokoma ba modèles mpe importé JSON.

## Bizaleli

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image mesami
- 02 Z-Image Turbo Fast: direct 10242 pour les projets de composition, ~ 24 s/image mesurée
- 03/04/05 Wan2.2 TI2V-5B bavideo: 720p/20 biteni ~8 min, 480p/16 biteni ~3 min 40 s, 720p/6 biteni + Turbo LoRA ~3 min 25 s
- Text-to-video na ndenge ya liboso; botika LoadImage mpo na kokende image-to-videos.
- Ezali na script ya kopota ya modèle oyo ekoki kozongisama mpe ntango ya solo (esengeli te kozala ba estimates)

## Kobanda mbangu

Ba modele ya kozwa: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB na ModelScope, oyo ekoki kozongisama lisusu).
Kopaka ba fichiers JSON na `workflows/` na `<ComfyUI>/user/default/workflows/`, kofandisa interface ya web mpe kofungola via Workflow → Browse Workflows.
Mpo na T2I, bosala kaka kobongisa elembo ya malamu; mpo na T2V, bólobela mpe ndenge oyo kamera ezali kotambola (na ndakisa "pan horizontale lent").
Mpo na image-to-video, tyá Ctrl+B na LoadImage na etuluku 'image-to-video' mpo na kolongola yango mpe kotombola frame ya liboso.

## Masɛngami

ComfyUI 0.34.0+, 12 GB VRAM (8 GB esalaka mpo na makasi makasi/ ya moke), 32 GB RAM ezali kopesa toli, disque ya 35 GB; Windows to Linux.

## Ba notes

- Na 720p / 20 step system RAM ezali makasi koleka VRAM; kozanga RAM ekoki kokanga masini mobimba.
- Ba configures oyo ezangaki kobima (na ndakisa ba frame 121) ekomamaki na bosembo nyonso na nsuka ya README ya Chine.

## Licence & Credits

[MIT](../../../LICENSE); babimisi na bango bazali na lotomo ya kosala ba modèles, talá NOTICE mpe docs/models.md.

---

Mpo na koyeba makambo mosusu, ba screenshots mpe mikanda nyonso, talá [LITEYA ya ordinatɛrɛ mobimba na monɔkɔ ya Chinois](../../../README.md)

