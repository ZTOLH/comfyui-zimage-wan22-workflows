[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Yon koleksyon ComfyUI workflows aktyèlman teste sou yon laptop 12 GB VRAM: 2 tèks-a-imaj + 3 tèks-an-videyo workflows lè l sèvi avèk sèlman ComfyUI nwayo nwayo ⁇ pa gen okenn pake nò koutim, jis telechaje modèl yo ak enpòte JSON la.

## Karakteristik

- 01 Z-Image Turbo Kalite: 10242 → laten 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / imaj mezire
- 02 Z-Image Turbo Fast: dirèk 10242 pou konpozisyon bouyon, ~ 24 s / imaj mezire
- 03/04/05 Wan2.2 TI2V-5B videyo: 720p / 20 etap ~ 8 min, 480p / 16 etap ~ 3 minit 40 s, 720p / 6 etap + Turbo LoRA ~ 3 minit 25 s
- Tèks-a-videyo pa default; unbypass LoadImage pou chanje nan imaj-a-video. Dekode VAE mozayik diminye VRAM itilize
- Gen ladan resumable modèl download script ak reyèl mezire timings (pa estimasyon)

## Kòmanse rapid

Téléchargez modèl: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB soti nan ModelScope, rezime).
Kopi dosye JSON nan `workflows/` nan `<ComfyUI>/user/default/workflows/`, rafrechi UI entènèt la epi louvri via Workflow → Browse Workflows.
Pou T2I jis edite pozitif la; pou T2V tou dekri mouvman kamera (egzanp 'pan orizontal dousman').
Pou imaj-a-videyo, peze Ctrl+B sou LoadImage nan gwoup 'image-to-video' pou anile li epi telechaje yon premye ankadreman.

## Rechèch

ComfyUI 0.34.0+, 12 GB VRAM (8 GB travay pou vit / ba-rezolisyon), 32 GB RAM rekòmande, ~ 35 GB disk; Windows oswa Linux.

## Nòt

- Nan 720p / 20 etap sistèm RAM se pi sere pase VRAM; RAM ensifizan ka friz machin nan tout antye.
- Konfigurasyon ki echwe pou kouri (egzanp 121 ankadreman) yo dokimante onètman nan fen README Chinwa a.

## Lisans & Kredi

[MIT](../../../LICENSE); modèl copyright yo ki dwe nan piblikatè respektif yo, gade NOTICE ak docs/models.md.

---

Pou plis detay, ekran ak dokiman konplè, gade [README Chinwa Senplifye konplè](../../../README.md)

