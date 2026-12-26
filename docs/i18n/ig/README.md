[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

A collection of ComfyUI workflows actually tested on a 12 GB VRAM laptọọpụ: 2 ederede-to-image + 3 ederede-to video workflows using only ComfyUI core nodes ⁇ no custom node packs, just download the models and import the JSON.

## Ihe Ndị Dị Mkpa

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image tụrụ
- 02 Z-Image Turbo Fast: kpọmkwem 10242 maka mejupụtara drafts, ~ 24 s / oyiyi tụrụ
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 nzọụkwụ ~8 min, 480p/16 nzọụkwụ ~3 min 40 s, 720p/6 nzọụkwụ + Turbo LoRA ~3 min 25 s
- Text-to-video ndabara; unbypass LoadImage iji gbanwee ka oyiyi-to-vidiyo. Tiled VAE decoding belata VRAM ojiji
- Gụnyere resumable nlereanya download edemede na n'ezie tụrụ oge (bụghị atụmatụ)

## Malite Ngwa ngwa

Download ụdị: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB si ModelScope, resumable).
Detuo faịlụ JSON site na `workflows/` gaa na `<ComfyUI>/user/default/workflows/`, melite UI weebụ ma mepee ya site na Workflow → Browse Workflows.
Maka T2I nanị dezie ihe ngosi dị mma; maka T2V kọwaa mmegharị igwefoto (dịka "mgbidi na-adịghị anya").
Maka onyonyo na vidiyo, pịa Ctrl + B na LoadImage na 'onyonyo na vidiyo' otu iji wepu ya ma bulite etiti mbụ.

## Ihe Ndị A Chọrọ

ComfyUI 0.34.0+, 12 GB VRAM (8 GB na-arụ ọrụ maka ngwa ngwa / obere mkpebi), 32 GB RAM tụrụ aro, ~ 35 GB disk; Windows ma ọ bụ Linux.

## Ihe odide

- Na 720p / 20 nzọụkwụ usoro RAM bụ tighter karịa VRAM; ezughị ezu RAM nwere ike freeze dum igwe.
- A na-edepụta nhazi ndị na-emezughị (dịka 121 etiti) n'ụzọ ziri ezi na njedebe nke Chinese README.

## Akwụkwọ ikike & Ebe E Si Nweta

[MIT](../../../LICENSE); ihe nlereanya ndị a na-ebipụta bụ nke ndị mbipụta akwụkwọ ha, lee NOTICE na docs/models.md.

---

Maka nkọwa ndị ọzọ, nseta ihuenyo na akwụkwọ zuru ezu, lee [Ịgụ Ihe Ndị Dịịrị Ọgụgụ Chinese](../../../README.md)

