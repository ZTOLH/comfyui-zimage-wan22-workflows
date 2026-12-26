[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

He kohinga o nga mahinga mahi a ComfyUI i whakamatauria i runga i te rorohiko 12 GB VRAM: 2 kuputuhi-ki-whakaahua + 3 kuputuhi ki-ataata mahi e whakamahi ana i nga whaainga matua o ComfyUI anake ⁇ kaore he paaka whaainga ritenga, tiki noa iho nga tauira ka kawemai i te JSON.

## Ngā āhuatanga

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image i whanganga
- 02 Z-Image Turbo Fast: tika 10242 mō ngā whakatakotoranga hanganga, ~ 24 s/image i whanganga
- 03/04/05 Wan2.2 TI2V-5B ataata: 720p/20 taahiraa ~8 min, 480p/16 taahiraa~3 min 40 s, 720p/6 taahiraa + Turbo LoRA ~3 min 25 s
- Te kuputuhi ki te ataata i te taunoa; whakakorea LoadImage hei whakawhiti ki te whakaahua ki te riipene whakaata. Ka heke te waehere VAE tiiled VRAM
- Kei roto i te tauira whakahoutia download tuhinga me te wā pānga tūturu (kore tatauranga)

## Te Tīmata Tere

Ko nga tauira tikiake: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB mai i ModelScope, ka taea te whakahou).
Tārua kōnae JSON i `workflows/` ki `<ComfyUI>/user/default/workflows/`, whakahoutia te UI tukutuku me whakatuwhera mā Workflow → Arotake Workflows.
Mo te T2I, whakatika noa i te tono tōtika; mo te T2V, whakaahuahia hoki te nekehanga o te kaamera (hei tauira, "pan horizontal slow").
Mo te whakaahua ki te ataata, pēhi i te Ctrl+B i runga i LoadImage i roto i te rōpū 'image-to-video' ki te whakakore i a ia me te tuku i te anga tuatahi.

## Ngā whakaritenga

ComfyUI 0.34.0+, 12 GB VRAM (8 GB mahi mō te tere / iti-whakaputa), 32 GB RAM tūtohutia, ~ 35 GB kōpae; Windows Linux ranei.

## Ngā mōhiohio

- I te 720p / 20 taahiraa pūnaha RAM he uaua atu i VRAM; kore e taea te whakarewa i te mīhini katoa RAM ranea.
- Ko nga whirihoranga i kore e whakahaere (hei tauira, 121 nga anga) ka tuhia tika i te mutunga o te README Hainamana.

## Raihana & Ngā Kaupapa

[MIT](../../../LICENSE); he mana pupuri tauira ki o raatau kaiwhakaputa, tirohia te PANUI me nga tuhinga/models.md.

---

Mō ētahi atu taipitopito, pikitia me te tuhinga katoa, tirohia te [TE Pānui Kīngari Whakapaipai](../../../README.md)

