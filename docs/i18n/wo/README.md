[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Jëfandikukat yu jëfandikoo ComfyUI ñu seetlu ci laptop VRAM bu tollook 12 GB: 2 text-to-image + 3 text-to -video workflows yi di jëfandikoo solo comfyUI core nodes ⁇ amul ay paak yu jëfandikook, daal rekk modèles yi te import JSON bi.

## Xët yi ci wàll gi

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measure
- 02 Z-Image Turbo Fast: direct 10242 ci wàll yuy jëfekaay, ~ 24 s/image measure
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 step ~8 min, 480p/16 step ~3 min 40 s, 720p/6 step + Turbo LoRA ~3 min 25 s
- Text-to-video ci default; di dëddu LoadImage ngir jàll image-to-vide.
- Am na ci jëfekaay yi ñu mën a wàcc ngir mujj, ak jamonoy yu ñu ràññee (duñu tax)

## Jëfandikukat bu mucc

Modèle yi ñu wàcc: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ci ModelScope, mën a koy jëfandikoo).
Jëfandikoo fayl yi ci JSON ci `workflows/` ci `<ComfyUI>/user/default/workflows/`, dëjle web UI bi te ubbi ci Workflow → Browse Workflows.
Ci T2I, di sàkku lu baax rekk; ci T2V, di làqu kamera (meexal "slow horizontal pan").
Ci foto-video, dëddu Ctrl+B ci LoadImage ci jëfandikukat "foto-video" ngir bañ ko àgg te fey benn foto.

## Yëfandikukat yi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB jëfandikoo ngir mucc/ñii-reel), 32 GB RAM la ñu rafet, ~ 35 GB disk; Windows walla Linux.

## Xët yi ci wàll gi

- Ci 720p / 20 step, RAM bi gën a dëgër ci VRAM; RAM bu ñàkk mën na di dëddu makina bi gépp.
- Ñi ñu bañ a jëfandikoo (p.d. 121 féew) di dëj ci mujug README bu Siin bi.

## Lisans ak cox-cox

[MIT](../../../LICENSE); ci alal yi, sañ-sañu jaamuwaay yi bokk na ci seen xët yu mujj, seet NAÑSUU ak docs/models.md.

---

Ci yeneen xët, foto yi ak wàll gi, xool [Kàddu ci Chinéen wu bare](../../../README.md)

