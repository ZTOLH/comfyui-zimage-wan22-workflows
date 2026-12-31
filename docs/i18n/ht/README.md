[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Yon koleksyon nan workflows ComfyUI aktyèlman teste sou yon 12 GB VRAM laptop: 2 tèks-a-imag + 3 tèks-to-videyo workflows lè l sèvi avèk sèlman ComfyUI nwaye nòt ⁇ pa gen okenn pake Custom node, jis telechaje modèl yo ak enpòte JSON la.

## Karakteristik

- 01 Z-Image Turbo Kalite: 10242 → laten 1.5× → resample → RealESRGAN 4× → 30722, ~57 s / imaj mezire
- 02 Z-Image Turbo Fast: dirèk 10242 pou desen konpozisyon, ~ 24 s / imaj mezire
- 03/04/05 Wan2.2 TI2V-5B videyo: 720p/20 etap ~ 8 min, 480p/16 etap ~ 3 min 40s, 720p/6 etap + Turbo LoRA ~ 3 min 25s
- Tèks-a-videyo pa default; revoke LoadImage pou chanje nan imaj-a-vidyo. Tiled VAE dekodi diminye itilizasyon VRAM
- Gen ladan scripts download modèl resumable ak tan mezire reyèl (pa estimasyon)

## Kòmanse rapid

Download modèl: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB soti nan ModelScope, resumable).
Kopi JSON dosye soti nan `workflows/` nan `<ComfyUI>/user/default/workflows/`, refresh entènèt UI a ak louvri atravè Workflow → Navigasyon Workflows.
Pou T2I jis modifye pwomèt la pozitif; pou T2V tou dekri mouvman kamera (egzanp "lòt pan orizontal").
Pou imaj-a-videyo, peze Ctrl + B sou LoadImage nan gwoup la 'image-to-video' pou revoke li epi telechaje yon premye kad.

## Rechèch

ComfyUI 0.34.0+, 12 GB VRAM (8 GB travay pou vit / ki ba-resolisyon), 32 GB RAM rekòmande, ~ 35 GB disk; Windows oswa Linux.

## Nòt

- Nan 720p / 20 etap sistèm RAM se pi sere pase VRAM; RAM ensifizan ka frèt machin nan tout antye.
- Konfigurasyon ki pa kouri (egzanp 121 ankadreman) yo dokimante onètman nan fen README Chinwa a.

## Lisans & Kredi

[MIT](../../../LICENSE); modèl copyright yo posede pa piblikatè respektif yo, gade NOTICE ak docs/models.md.

---

Pou plis detay, ekran ak dokiman konplè, gade [README Chinwa Senplifye konplè](../../../README.md)

