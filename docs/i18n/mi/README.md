[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

He kohinga o nga mahinga mahi ComfyUI i whakamatautauria i runga i te pona 12 GB VRAM: 2 tuhinga-ki-ahua + 3 tuhinga-ki te riipene ataata ma te whakamahi noa i nga kopae matua a ComfyUI ⁇ kaore he kohinga kopae ritenga, tango noa i nga tauira ka kawemai i te JSON.

## Ngā āhuatanga

- 01 Z-Image Turbo Kounga: 10242 → ngaro 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / whakaahua i whangangahia
- 02 Z-Image Turbo Tere: tika 10242 mo nga tuhinga hanga, ~ 24 s / whakaahua i whangangahia
- 03/04/05 Wan2.2 TI2V-5B ataata: 720p / 20 kaupae ~ 8 meneti, 480p / 16 kaupae ~ 3 min 40 s, 720p / 6 kaupae + Turbo LoRA ~ 3 min 25 s
- Tuhinga-ki-ata na te taunoa; unbypass LoadImage ki te whakawhiti ki te whakaahua-ki- ataata. Ka whakaheke i te VAE taatai ka whakaiti i te whakamahinga VRAM
- Kei roto i te tauira whakahoutia download tuhinga me te wā tūturu inenga (e kore e tatauranga)

## Te Tīmata Tere

Tikiake tauira: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB mai i ModelScope, ka taea te whakahou).
Tārua ngā kōnae JSON i `workflows/` ki `<ComfyUI>/user/default/workflows/`, whakahou i te UI tukutuku me te whakatuwhera mā te Rere Mahi → Tirotiro Rere Mahi.
Mo te T2I whakatika noa i te tono pai; mo te T2V whakaahua hoki i te nekehanga kāmera (hei tauira 'panorangi horopaki puhoi').
Mo te whakaahua-ki-ataata, pēhi i Ctrl + B ki runga i te LoadImage i roto i te rōpū 'whakaahua-ki- ataata' ki te whakakore i a ia me te tuku i tetahi anga tuatahi.

## Ngā whakaritenga

ComfyUI 0.34.0+, 12 GB VRAM (8 GB mahi mo te tere / iti-res), 32 GB RAM taunaki, ~ 35 GB kōpae; Matapihi Linux ranei.

## Ngā mōhiohio

- I te 720p / 20 nga kaupae he kaha ake te RAM punaha i te VRAM; kaore e ranea te RAM ka taea te whakarewa i te miihini katoa.
- Ko nga whirihoranga kaore i taea te whakahaere (hei tauira 121 nga anga) ka tuhia ki te mutunga o te README Hainamana.

## Raihana & Ngā Kaupapa

[MIT](../../../LICENSE); kei o ratou kaiwhakaputa ake te mana pupuri tauira, tirohia te PANUI me nga tuhinga / tauira.md.

---

Mō ētahi atu taipitopito, pikitia me te tuhinga katoa, tirohia te [TE Pānui Kīngari Whakapaipai](../../../README.md)

