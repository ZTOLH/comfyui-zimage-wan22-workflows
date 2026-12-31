[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Lisanga ya misala ya ComfyUI oyo emekamaki na ordinateur portable ya 12 GB VRAM: 2 text-to-image + 3 workflows text-to video esaleli kaka ba nœuds de base ya Comfy UI ⁇ ba packs ya nœud te, kende ko télécharger ba modèles mpe ko importer JSON.

## Bizaleli

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image oyo emekamaki
- 02 Z-Image Turbo Fast: direct 10242 mpo na ba compositions, ~ 24 s/image oyo emekami
- 03/04/05 Wan2.2 TI2V-5B: 720p/20 matambe ~8 min, 480p/16 matambe ~3 min 40 s, 720p/6 matambe + Turbo LoRA ~3 min 25 s
- Makomi-na-video na ndenge ya default; kolongola LoadImage mpo na kobaluka na elilingi-na-vidéo. Décodage ya VAE oyo esalemi na ba carreaux ekitisaki kosalela VRAM
- Esangisi scénario ya kozwa ba modèles oyo ekoki kozongelama mpe ngonga ya solo (ezali te ba estimations)

## Kobanda mbangu

Ba modèles ya ko télécharger: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB na ModelScope, ekoki kozongelama).
Kopesa ba fichiers JSON ya `workflows/` na `<ComfyUI>/user/default/workflows/`, kofandisa web UI mpe kofungola na nzela ya Workflow → Browse Workflows.
Mpo na T2I, bongisa kaka elembo ya malamu; mpo na T2V, lakisa mpe ndenge kamera ezali kotambola (na ndakisa "pan horizontal lent").
Mpo na image-to-video, finá Ctrl+B na LoadImage na etuluku 'image-to-vide' mpo na kolongola yango mpe kotia eteni ya yambo.

## Masɛngami

ComfyUI 0.34.0+, 12 GB VRAM (8 GB esalaka mpo na fast/low-res), 32 GB RAM esengami, ~35 GB disque; Windows to Linux.

## Ba notes

- Na 720p / 20 étapes RAM ya système ezali makasi koleka VRAM; RAM oyo ekoki te ekoki kokangisa masini mobimba.
- Ba configurations oyo ezangaki ko fonctionner (na ndakisa 121 images) ezo documenter na bosembo nyonso na suka ya README chinois.

## Licence & Credits

[MIT](../../../LICENSE); ba copyrights ya ba modèles ezali ya bakomi na bango, tala NOTICE mpe docs/models.md.

---

Mpo na koyeba makambo mosusu, ba screenshots mpe mikanda nyonso, talá [LITEYA ya ordinatɛrɛ mobimba na monɔkɔ ya Chinois](../../../README.md)

