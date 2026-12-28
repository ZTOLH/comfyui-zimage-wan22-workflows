[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Nchịkọta nke ComfyUI arụ ọrụ na-anwale n'ezie na laptọọpụ 12 GB VRAM: 2 ederede-ka-onyinyo + 3 ederede-na-video workflows na-eji naanị ComfyUI isi ọnụ ⁇ ọ dịghị omenala node ngwugwu, dị nnọọ ibudata ụdị na mbubata JSON.

## Ihe Ndị Dị Mkpa

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image tụrụ
- 02 Z-Image Turbo Fast: kpọmkwem 10242 maka ihe odide drafts, ~ 24 s / image tụrụ
- 03/04/05 Wan2.2 TI2V-5B vidiyo: 720p / 20 nzọụkwụ ~ 8 min, 480p / 16 nzọụkwụ ~ 3 min 40 s, 720p / 6 nzọụkwụ + Turbo LoRA ~ 3 min 25 s
- Ederede-na-vidiyo site na ndabara; unbypass LoadImage ka ịgbanwee gaa oyiyi-na-video. Tiled VAE decoding lowers VRAM use
- Gụnyere resumable nlereanya download edemede na n'ezie tụrụ timings (ọ bụghị atụmatụ)

## Malite Ngwa ngwa

Nbudata ụdị: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB site na ModelScope, resumable).
Detuo faịlụ JSON site na `workflows/` n'ime `<ComfyUI>/user/default/workflows/`, melite ntanetị weebụ ma mepee site na Workflow → Browse Workflows.
Maka T2I naanị dezie ihe ngosi dị mma; maka T2V kọwaa mmegharị igwefoto (dịka 'slow horizontal pan').
Maka foto-na-video, pịa Ctrl+B na LoadImage n'ime 'foto-na-vidiyo' ìgwè iji kpochapụ ya ma bulite etiti mbụ.

## Ihe Ndị A Chọrọ

ComfyUI 0.34.0+, 12 GB VRAM (8 GB na-arụ ọrụ maka ngwa ngwa / obere-res), 32 GB RAM na-atụ aro, ~ 35 GB disk; Windows ma ọ bụ Linux.

## Ihe odide

- Na 720p / 20 nzọụkwụ usoro RAM bụ tight karịa VRAM; ezughi oke RAM nwere ike ifriizi dum igwe.
- Nhazi nke na-agba ọsọ (dịka 121 okpokolo agba) ka edere n'eziokwu na njedebe nke Chinese README.

## Akwụkwọ ikike & Ebe E Si Nweta

[MIT](../../../LICENSE); ikike nwebisiinka nke ihe nlereanya bụ nke ndị na-ebipụta ha, lee NOTICE na docs/models.md.

---

Maka nkọwa ndị ọzọ, nseta ihuenyo na akwụkwọ zuru ezu, lee [Ịgụ Ihe Ndị Dịịrị Ọgụgụ Chinese](../../../README.md)

