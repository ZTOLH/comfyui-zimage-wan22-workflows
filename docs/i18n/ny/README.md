[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Gulu la ntchito za ComfyUI zomwe zidayesedwa pa laputopu ya 12 GB ya VRAM: 2 zolemba kuchokera pachithunzi + 3 zolemba kuchokera pavidiyo pogwiritsa ntchito ma node a ComfyUI okha ⁇ palibe mapaketi osinthidwa, ingotsitsani zitsanzozo ndikuitanitsa JSON.

## Zinthu Zake

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image anayeza
- 02 Z-Image Turbo Fast: direct 10242 kwa kapangidwe ka zojambula, ~ 24 s/images
- 03/04/05 Wan2.2 TI2V-5B mavidiyo: 720p/20 masitepe ~8 min, 480p/16 masitepe~3 min 40 s, 720p/6 masitepe + Turbo LoRA ~3 min 25 s
- Text-to-video monga kusakhulupirika; unbypass LoadImage kuti musinthe ku image-to-videos. Kulemba VAE kwa Tiled kumachepetsa kugwiritsa ntchito VRAM
- Zimaphatikizapo resumable chitsanzo kukopera script ndi zenizeni kuyeza nthawi (osati estimates)

## Yambani Mwamsanga

Download zitsanzo: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB kuchokera ModelScope, resumable).
Koperani mafayilo a JSON kuchokera ku `workflows/` kupita ku `<ComfyUI>/user/default/workflows/`, tsitsimutsani UI ya intaneti ndikutsegula kudzera pa Workflow → Browse Workflows.
Kwa T2I kungosintha positi prompt; kwa T2V komanso kufotokoza kamera kayendedwe (mwachitsanzo "m'munsi pang'onopang'ono pan horizontal").
Kuti chithunzi-ku-kanema, dinani Ctrl + B pa LoadImage mu gulu 'chithunzi-ku- kanema' kuti unbypass ndi kukweza woyamba chimango.

## Zofunika

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ntchito mofulumira / otsika-kufotokozera), 32 GB RAM analimbikitsa, ~ 35 GB chimbale; Mawindo kapena Linux.

## Zosonyeza

- Pa 720p / 20 sitepe dongosolo RAM ndi tighter kuposa VRAM; zosakwanira RAM akhoza kuzizira makina lonse.
- Zosintha zomwe sizinayambe (mwachitsanzo, mafremu 121) zimalembedwa moona mtima kumapeto kwa README yaku China.

## Chilolezo & Zopatsidwa

[MIT](../../../LICENSE); zitsanzo za ufulu waumwini ndi a m'magazini awo, onani ZINTHUZI ndi ma doc/models.md.

---

Kuti mudziwe zambiri, zithunzi ndi zolemba zonse, onani [Kuwerenga Kachichepere Kokwanira](../../../README.md)

