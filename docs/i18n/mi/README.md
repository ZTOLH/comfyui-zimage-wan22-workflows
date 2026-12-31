[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kāore te whakauru o te whakauru o te ComfyUI, kia tūhono ki te whakauru o te whakauru o te whakauru o te whakauru o te whakauru o te whakauru — kia tūhono ki te whakauru o te whakauru o te whakauru, me te whakauru o te whakauru o te whakauru.

## Ngā āhuatanga

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 1024² for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Tōtōhito kia tūhono; whakapāwhara LoadImage i te whakauru ki te tūhono o te pātai. Whakauru VAE e hāngai ana ki te whakauru o te VRAM
- Kī ai te whakauru whakapāwhara o te model, me ngā whakauru e whakauru ana (e whakauru ana)

## Te Tīmata Tere

Whakauru te models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB i ModelScope, whakauru whakapāwhara).
Whakauru te JSON files i `workflows/` ki `<ComfyUI>/user/default/workflows/`, whakauru te tīmata o te web UI, me whakauru i te Workflow → Browse Workflows.
Mō te T2I, āhua kia hāngai te whakauru pātai; mō te T2V, āhua kia hāngai te whakauru o te tīmata (e whakauru ana, e whakauru ana).
Mō te tūhono i te video, whakapāwhara te Ctrl+B i LoadImage i te whakauru o te 'tūhono i te video' i te whakauru, me whakauru te pātai mō te tīmata.

## Ngā whakaritenga

ComfyUI 0.34.0+, 12 GB VRAM (8 GB works for fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Ngā mōhiohio

- I te 720p / 20 steps, whakauru o te RAM i te tīmata o te VRAM; whakauru o te RAM e hāngai ana ki te whakauru o te tīmata.
- Kī ai te whakauru o ngā whakauru e whakauru ana (e whakauru ana, e whakauru ana) i te āhua o te Chinese README.

## Raihana & Ngā Kaupapa

[MIT](../../../LICENSE); kāore i tūhono te whakauru o te model, e hāngai ana ki te whakapua, kua tīmata i te NOTICE me te docs/models.md.

---

Mō ētahi atu taipitopito, pikitia me te tuhinga katoa, tirohia te [TE Pānui Kīngari Whakapaipai](../../../README.md)

