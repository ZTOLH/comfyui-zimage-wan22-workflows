[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Wurtinol kugalji ComfyUI je footi footi foondi ha laptop VRAM 12 GB: 2 kugalji je wurtina bindol-to-binndol + 3 kugalji wurtina-to-video je ɗon naftirta ComfyUI core nodes tan ⁇ wala paɗe nodes je ɓe jaɓɓa, jaɓɓu misaaluji be importugo JSON.

## Feddeeji

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 ngam taskaramji, ~ 24 sec/image foondirɗum
- 03/04/05 Wan2.2 TI2V-5B vidio'en: 720p/20 dabareji ~8 min, 480p/16 dabareji~3 min 40 s, 720p/6 dabareji + Turbo LoRA ~3 min 25 s
- Text-to-video ha default; unbypass LoadImage ngam waylaago to image-to-video. Tiled VAE decoding ɗon lessa VRAM naftoraaki
- Hauti be resumable model download script be timings je footi foonda (wala limtol)

## Fedde fuɗɗam

Download modelji: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB diga ModelScope, je footi fuɗɗita).
Lustin JSON files diga `workflows/` ha `<ComfyUI>/user/default/workflows/`, refresh web UI be maɓɓitugo gal Workflow → Browse Workflows.
Ngam T2I sey a wayla ko haani; ngam T2V bo'o winda jahal kamera (bana 'slow horizontal pan').
Ngam foto-go-video, maɓɓu Ctrl+B ha LoadImage ha nder geeɓe 'foto-go-video' ngam ittuki e ɗowugo frame arande.

## Kootol

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ɗon nafota ngam jaawal/laaw-res), 32 GB RAM ɗo saklana, ~35 GB disk; Windows ko Linux.

## Nootaaji

- Ha 720p / 20 step system RAM ɓuri VRAM; RAM je heɓaaka footi maɓɓita masin fu.
- Wattindirolji je wala jaɓɓugo (bana 121 frame) ɗon winda ha ragare Readme Cayna.

## License & Credits

[MIT](../../../LICENSE); model copyright je ɗon ha jabandooɓe maɓɓe, ndaaru NOTICE be docs/models.md.

---

Ngam ɓeydiindi, fotooji e dokimintaaji fuu, ndaaruki [Fulfulde README Chinese Simplified](../../../README.md)

