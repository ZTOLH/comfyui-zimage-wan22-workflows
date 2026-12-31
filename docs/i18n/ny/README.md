[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

A mndandanda wa ComfyUI workflows kwenikweni anayesedwa pa 12 GB VRAM laputopu: 2 lemba-ndi-chithunzi + 3 lemba-ndi kanema workflows ntchito yekha ComfyUI pachimake mfundo ⁇ palibe mwambo mfundo mapaketi, basi kukopera zitsanzo ndi kuitanitsa JSON.

## Zinthu Zake

- 01 Z-Image Turbo Quality: 10242 → zobisika 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / chithunzi anayeza
- 02 Z-Image Turbo Fast: mwachindunji 10242 kwa mapangidwe a zojambula, ~ 24 s / chithunzi choyesedwa
- 03/04/05 Wan2.2 TI2V-5B mavidiyo: 720p / 20 masitepe ~ 8 mphindi, 480p / 16 masitepe - 3 mphindi 40 masekondi, 720p / 6 masitepe + Turbo LoRA - 3 mphindi 25 masekondi
- Text-kuti kanema ndi kusakhulupirika; unbypass LoadImage kusinthana kwa fano kuti kanema. tile VAE decoding lowers VRAM ntchito
- Kuphatikizapo resumable chitsanzo Download script ndi zenizeni anayeza timings (osati ziwerengero)

## Yambani Mwamsanga

Tsitsani zitsanzo: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB kuchokera ku ModelScope, yoyambiranso).
Koperani JSON owona ku `workflows/` mu `<ComfyUI>/user/default/workflows/`, kutsitsimutsa ukonde UI ndi kutsegula kudzera Workflow → Sakatulani Workflows.
Kwa T2I ingosinthani mawu abwino; kwa T2V fotokozani kayendedwe ka kamera (mwachitsanzo 'pang'onopang'ono pang'onopang ').
Kuti chithunzi-ndi-kanema, akanikizire Ctrl + B pa LoadImage mu 'chithunzi-ndi-Kanema' gulu kuti unbypass izo ndi kukweza woyamba chimango.

## Zofunika

ComfyUI 0.34.0+, 12 GB VRAM (8 GB imagwira ntchito mwachangu / otsika-res), 32 GB RAM ikulimbikitsidwa, ~ 35 GB disk; Windows kapena Linux.

## Zosonyeza

- Pa 720p / 20 masitepe dongosolo RAM ndi zolimba kuposa VRAM; osakwanira RAM akhoza kuzizira makina lonse.
- Mawonekedwe omwe adalephera kuyendetsa (mwachitsanzo mafelemu 121) amalembedwa moona mtima kumapeto kwa README yaku China.

## Chilolezo & Zopatsidwa

[MIT](../../../LICENSE); zolembedwazo ndi za ofalitsa awo, onani ZOYENERA ndi docs/models.md.

---

Kuti mudziwe zambiri, zithunzi ndi zolemba zonse, onani [Kuwerenga Kachichepere Kokwanira](../../../README.md)

