[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Berhevokek karûbarên ComfyUI bi rastî li ser laptopek 12 GB VRAM-ê hatî ceribandin: 2 karûbarên nivîs-bi-wêne + 3 karûbarên nivîs-ber-vîdyoyê ku tenê girêkên bingehîn ên ComfyUI bikar tînin - tu pakêtên girêkên xwerû tune, tenê modelan dakêşin û JSON-ê derxînin.

## Taybetî

- 01 Z-Image Turbo Quality: 10242 → latent 1.5 × → resample → RealESRGAN 4 × → 30722, ~57 s / image pîvandî
- 02 Z-Image Turbo Fast: rasterast 10242 ji bo pêşniyarên tevgerê, ~ 24 s / image pîvandin
- 03/04/05 Wan2.2 TI2V-5B videos: 720p / 20 gavan ~ 8 min, 480p / 16 gavan ~ 3 min 40 s, 720p / 6 gavan + Turbo LoRA ~ 3 min 25 s
- Text-to-video bi default; unbypass LoadImage to switch to image-to-vide. Tiled VAE decoding lowers VRAM use
- Di nav de resumable model download script û real pîvandin timings (ne texmînên)

## Destpêkirina Zû

Modêlên daxistinê: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ji ModelScope, dikare were nû kirin).
Pelên JSON ji `workflows/` nav `<ComfyUI>/user/default/workflows/` kopî bikin, web UI nûve bikin û bi rêya Workflow ve vekin → Browse Workflows.
Ji bo T2I bi tenê ji bo guherandina pozîtîfê; ji bo T2V jî tevgera kamerayê binav bikin (mînak: 'pan horizontal hêdî).
Ji bo wêne-ji-video, Ctrl + B li ser LoadImage di koma 'image-to-video' de bitikîne da ku ew paşve bikşîne û çarçoveya yekemîn bar bike.

## Pêdiviyên

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ji bo bilez / kêm-res dixebite), 32 GB RAM tê pêşniyarkirin, ~ 35 GB disk; Windows an Linux.

## Notên

- Li 720p / 20 gavên sîstema RAM ji VRAMê zûtir e; RAM ne bes dikare tevahiya makîneyê sar bike.
- Konfigurasyonên ku bi ser neketin (wek nimûne 121 çarçoveyan) di dawiya README ya Çînî de bi awayekî durustî hatine belgekirin.

## License & Credits

[MIT](../../../LICENSE); mafên nivîskariya modelê ji weşanxaneyên xwe re ne, bibînin NOTICE û docs/models.md.

---

Ji bo hûrgilîyên bêhtir, screenshots û belgeyên temam, li ser [README Çînî ya Bi Serûbî](../../../README.md)

