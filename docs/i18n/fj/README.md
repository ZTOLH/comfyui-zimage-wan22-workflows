[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

E dua na iwiliwili ni cakacaka ni ComfyUI e vakatovolei sara ga ena dua na komipiuta ki na 12 GB VRAM: 2 text-to-image + 3 text-to -video workflows ka vakayagataki ga na core nodes ni Comfy UI ⁇ sega ni dua na packs ni node, lavetaka ga na modules ka import the JSON.

## iTuvatuva

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image
- 02 Z-Image Turbo Fast: 10242 vakadodonu me baleta na droini ni icolacola, ~ 24 s/image
- 03/04/05 Wan2.2 TI2V-5B vidio: 720p/20 ikalawa ~8 min, 480p/16 ikalawa ~3 min 40 s, 720p/6 ikalawa + Turbo LoRA ~3 min 25 s
- Text-to-video by default; vakavoutaka na LoadImage mo lai veisau kina image-to-vide. Na Tiled VAE decoding e vakalailaitaka na vakayagataki ni VRAM
- E okati kina na kena lavetaki tale na tikinivolatabu ni ivakaraitaki kei na gauna dina e cakacakataki (sega ni wiliki me vaka na vakatutu)

## Tekivu totolo

Na ivakarau ni lavetaki: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB mai na ModelScope, rawa ni tekivu tale).
Copy JSON files from `workflows/` to `<ComfyUI>/user/default/workflows/`, vakavoui na UI ni web ka dolava ena cakacaka ni livaliva → Vakasaqarai ni livaliwa.
Ena T2I, me vaka na kena iwali ni vakatutu; ena T2V e vakamacalataki tale ga kina na toso ni kamera (me vaka na "low horizontal pan").
Me baleta na iyaloyalo ki na vidio, tabaka na Ctrl+B ena LoadImage ena iwasewase 'iYaloyalo ki Na Vidio' me kua ni vakalivaliva ka vakauta cake kina e dua na i matai ni frame.

## Na ka e gadrevi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB e cakacaka ena totolo/low-resolution), 32 GB RAM e tukuni, ~ 35 GB ni diski; Windows se Linux.

## iVakamacala

- Ena 720p / 20 step na ivakarau ni RAM e kaukauwa cake mai VRAM; sega ni rauta na RAM ena rawa ni dromu kina na misini taucoko.
- Na kena sega ni caka rawa na kena vakacuruilavo (me vaka na 121 na ivolanikalou) e volai vakadodonu ena ivakataotioti ni README mai Jaina.

## Laivani & iTaukei

[MIT](../../../LICENSE); na dodonu ni kena vakadewataki e nodra dauvolaivola, raica NA KARUA kei na DOC/models.md.

---

Me ikuri ni ivakamacala, iyaloyalo kei na ivolatukutuku taucoko, raica na [WASE VAKARUA NI VOSA VAKAIVOLATABU](../../../README.md)

