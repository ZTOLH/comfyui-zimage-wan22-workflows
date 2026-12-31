[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Koolol golle ComfyUI ɗon teska dow laptop VRAM 12 GB: 2 text to image + 3 text to video ɗo huutoroo ko nodes core ComfyUI ⁇ walaa packs node custom, soɓu models e import JSON.

## Feddeeji

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image meeti
- 02 Z-Image Turbo Fast: direct 10242 for composition drafts, ~ 24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video default; taƴa LoadImage ngam yahde to image-to-video. VAE decoding tiil lowra huutore VRAM
- Hokkaama dow laabi modellaaji ngam jaɓɓude script e wakkatiji je ɗon maaki (taa ɗum haani)

## Fedde fuɗɗam

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB diga ModelScope, resumable).
Koppi fayl JSON diga `workflows/` haa `<ComfyUI>/user/default/workflows/`, ɓesda UI web nden waylita to Workflow → Browse Workflows.
Ngam T2I tan haɓɓitaaki tagdi jaɓande; ngam T2V kadi holla ko kamera ɗon yi'a (misaal "gootol laabi").
Ngam foto-to-video, sakkuki Ctrl+B dow LoadImage nder 'foto-to-video' bandirde ngam ƴettude ɗum e ɗamugo fotde arande.

## Kootol

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ɗon huwti ngam saffugo/ low-resolutions), 32 GB RAM ɗon haani, ~ 35 GB disk; Windows malla Linux.

## Nootaaji

- Nder 720p / 20 step system RAM ɓurtii ɓesngu VRAM; RAM naa' heewa waawi sakkinde masin fuu.
- Konfigureji ɗi ɓe mbaɗataay (misaal 121 fannu) ɗon haalaa e nder jaaynde README CINESE.

## License & Credits

[MIT](../../../LICENSE); hakkeeji jaaynde ɗi'e jeyaaɓe maɓɓe, ndaari NOTICE e docs/models.md.

---

Ngam ɓeydiindi, fotooji e dokimintaaji fuu, ndaaruki [Fulfulde README Chinese Simplified](../../../README.md)

