[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Pōpō o ka ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ka pōpō o ka pōpō o ka ComfyUI, e hālau ai i ka pōpō o ka pōpō o ka pōpō o ka pōpō: 2 pōpō o ka pōpō ma ka pōpō o ka pōpō, 3 pōpō o ka pōpō o ka pōpō, e hālau ai i ka pōpō o ka pōpō o ka pōpō — e mālama i ka pōpō o ka pōpō, e kūpuna i ka pōpō o ka pōpō ma ka pōpō o ka pōpō

## Nā Hiʻohiʻona

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 1024² for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Kākou i lē pōpōhia; i kaua i lē pōpōhia LoadImage i lē pōpōhia i lē pōpōhia i lē pōpōhia. Pōpōhia VAE i lē tātai e mālama ai i lē VRAM
- I ka hāpau i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē kākou i lē

## Ka hoʻomaka wikiwiki

Pālai ka model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ma ModelScope, i ka pālai).
Pāʻu ka mea JSON i `workflows/` i `<ComfyUI>/user/default/workflows/`, pāʻu ka wāhine o ka holo me nui i ka holo, me nui i ka holo i ka holo.
I ka hōʻihiʻi i ka pōpōhia i lē; i ka hōʻihiʻi i ka pōpōhia i lē, i ka hōʻihiʻi i ka pāʻa (e.g. 'pāʻa pōhia hōʻihiʻi').
I ka holo i ka lāʻau, i wāʻa e kōkē i ka 'image-to-video' i ka 'LoadImage' i ka holo i ka lāʻau, i wāʻa e kōkē i ka lāʻau i ka holo i ka lāʻau.

## Nā pono

ComfyUI 0.34.0+, 12 GB VRAM (8 GB e ka holo i lē pāpā, 32 GB RAM e ka holo i lē, ~35 GB o ka pālā; Windows i lē, Linux

## Nā Mana

- I 720p / 20 pāʻa, he wāhine o le mauna o le RAM i le VRAM; he pāʻa e mālama i le RAM e mālama i le pāʻa i le mauna.
- ʻO le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea e mālama i le mea

## Kaʻana like & Credits

[MIT](../../../LICENSE); ke kaua i ka pākīkī o ka modeli i ka pāpā, ua hōʻihaʻi i ka NOTICE ma ka docs/models.md.

---

No nā kiko'ī hou aʻe, screenshots a me ka palapala piha, e nānā i [Full Chinese hoʻohālike README](../../../README.md)

