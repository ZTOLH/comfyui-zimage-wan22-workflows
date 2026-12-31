[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Wurtinol kugalji ComfyUI je footi foondi ha laptop VRAM 12 GB: kugalji 2 je wurtinta bindol be foto + 3 je wurtina bindol be vidio je ɗon huwida be ComfyUI core nodes tan ⁇ wala paɗe nodes je larni, hoo'a jaholji e nastina JSON.

## Feddeeji

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 ngam taskaramji, ~24 s/image je foondama
- 03/04/05 Wan2.2 TI2V-5B vidio'en: 720p/20 dabareji ~8 min, 480p/16 dabareji~3 min 40 s, 720p/6 dabareji + Turbo LoRA ~3 min 25 s
- Text-to-video ha default; unbypass LoadImage ngam waylaago to image-to-video. Tiled VAE decoding ɗon lessa VRAM huwugo
- Hauti be resumable model download script be real measured timings (wala estimates)

## Fedde fuɗɗam

Download modelji: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB diga ModelScope, je footi fuɗɗita).
Bindi fileji JSON diga `workflows/` ha nder `<ComfyUI>/user/default/workflows/`, refresh web UI be maɓɓugo gal Workflow → Browse Workflows.
Ngam T2I footi taska jaɓɓorgoji; ngam T2V bo'o tinndina ko kamera ɗon yahda (bana 'slow horizontal pan').
Ngam foto-to-video, maɓɓu Ctrl+B ha LoadImage ha nder geeɓe 'foto-to-video' ngam ittuki be uploading frame aranol.

## Kootol

ComfyUI 0.34.0+, 12 GB VRAM (GB 8 ɗon huwa ngam jaawal/laaw-res), 32 GB RAM ɗo saklana, ~35 GB disk; Windows ko Linux.

## Nootaaji

- Ha 720p / 20 step system RAM ɓuri VRAM; RAM je heɓaaka footi maɓɓo masin fu.
- Configurationji je fotaayi yahugo (bana 121 frames) windaama be goonga ha ragare Readme Cayna.

## License & Credits

[MIT](../../../LICENSE); model copyright je ɗon ha jaayndeji maɓɓe, ndaaru NOTICE be docs/models.md.

---

Ngam ɓeydiindi, fotooji e dokimintaaji fuu, ndaaruki [Fulfulde README Chinese Simplified](../../../README.md)

