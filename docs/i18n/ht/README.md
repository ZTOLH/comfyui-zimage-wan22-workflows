[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Yon koleksyon workflows ComfyUI aktyèlman teste sou yon laptop VRAM 12 GB: 2 tèks-a-imaj + 3 workflows tèks-a-videyo lè l sèvi avèk sèlman nœuds debaz ComfyUI - pa gen okenn pake ne koutim, jis telechaje modèl yo epi enpòte JSON la.

## Karakteristik

- 01 Z-Imaj Turbo Kalite: 1024² → inaktif 1.5× → reechantiyon → RealESRGAN 4× → 3072², ~ 57 s/imaj mezire
- 02 Z-Image Turbo Fast: dirèk 1024² pou konpozisyon bouyon, ~ 24 s / imaj mezire
- 03/04/05 Wan2.2 TI2V-5B videyo: 720p/20 etap ~8 min, 480p/16 etap ~3 min 40 s, 720p/6 etap + Turbo LoRA ~3 min 25 s
- Tèks-a-videyo pa default; unbypass LoadImage pou chanje nan imaj-a-videyo. Tiled VAE dekodaj diminye itilizasyon VRAM
- Gen ladann script rezime telechaje modèl ak tan reyèl mezire (pa estimasyon)

## Kòmanse rapid

Telechaje modèl: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB soti nan ModelScope, rezime).
Kopi fichye JSON ki soti nan `workflows/` nan `<ComfyUI>/user/default/workflows/`, rafrechi UI entènèt la epi ouvri atravè Workflow → Browse Workflows.
Pou T2I jis edite èd memwa pozitif la; pou T2V tou dekri mouvman kamera (egzanp 'pan orizontal ralanti').
Pou imaj-a-videyo, peze Ctrl+B sou LoadImage nan gwoup 'imaj-a-videyo' pou dekontourne li epi telechaje yon premye ankadreman.

## Rechèch

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ap travay pou rapid/ba-rez), 32 GB RAM rekòmande, ~ 35 GB disk; Windows oswa Linux.

## Nòt

- Nan 720p / 20 etap RAM sistèm pi sere pase VRAM; ensifizan RAM ka friz machin nan tout antye.
- Konfigirasyon ki echwe pou yo kouri (egzanp 121 ankadreman) yo dokimante onètman nan fen README Chinwa a.

## Lisans & Kredi

[MIT](../../../LICENSE); dwadotè modèl apatni a piblikatè respektif yo, gade AVI ak docs/models.md.

---

Pou plis detay, ekran ak dokiman konplè, gade [README Chinwa Senplifye konplè](../../../README.md)

