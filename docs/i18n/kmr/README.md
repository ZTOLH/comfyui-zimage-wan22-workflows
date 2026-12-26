[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Komek ji pêvajoyên xebatê yên ComfyUI bi rastî li ser laptopeke 12 GB VRAM test kirin: 2 text-to-image + 3 text-to -video workflows bi tenê nodeyên core ComfyUI ⁇ no custom node packs, tenê download modêl û import JSON.

## Taybetî

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s / image pîvand
- 02 Z-Image Turbo Fast: 10242 dirûst ji bo projeyên komîsyonê, ~ 24 s / image pîvandin
- 03/04/05 Wan2.2 TI2V-5B videos: 720p / 20 gav ~ 8 min, 480p / 16 gav ~ 3 min 40 s, 720p / 6 gav + Turbo LoRA ~ 3 min 25 s
- Text-to-video bi default; bypass LoadImage ji bo veguherîna image-to-Video. Tiled VAE decoding kêmkirina bikaranîna VRAM
- Di nav de rewşên download model resumable script û demên real pîvandin (ne texmîn)

## Destpêkirina Zû

Modela download: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ji ModelScope, resumable).
Dosyayên JSON ji `workflows/` ji `<ComfyUI>/user/default/workflows/` re kopî bikin, UI-ya webê nûjen bikin û bi rêya Workflow → Browse Workflows vekirin.
Ji bo T2I tenê ji bo guherandina prompt positive; ji bo T2V jî destnîşan tevgera camera (ji p.m. 'slow horizontal pan').
Ji bo image-to-video, li ser LoadImage di 'image-to-Video' de ji bo derkevin û upload frame yekem bişîne Ctrl + B.

## Pêdiviyên

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ji bo Fast / low-res dixebite), 32 GB RAM pêşniyarkirin, ~ 35 GB disk; Windows an Linux.

## Notên

- Di 720p / 20 gavên pergala RAM ji VRAMê re zor e; RAMê nefikirî dikare hemû makîneyê deş bike.
- Konfigurasyonên ku nehatine meşandin (ji bo nimûne 121 frame) bi rastî di dawiya README ya Çînî de tê belge kirin.

## License & Credits

[MIT](../../../LICENSE); mafên berhemanîna modela xwe ji weşanxaneyên wan yên têkildarî, dibînin NOTICE û docs/models.md.

---

Ji bo hûrgilîyên bêhtir, screenshots û belgeyên temam, li ser [README Çînî ya Bi Serûbî](../../../README.md)

