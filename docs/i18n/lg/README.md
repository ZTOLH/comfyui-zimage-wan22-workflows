[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ekiwandiiko kya ComfyUI workflows ekigezeseddwa ku laptop ya 12 GB VRAM: 2 text-to-image + 3 text-to video workflows nga bakozesa ComfyUI core nodes yokka ⁇ no custom node packs, just download the models and import the JSON.

## Ebintu

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B vidiyo: 720p/20 emitendera ~8 min, 480p/16 emitendera ~3 min 40 s, 720p/6 emitendera + Turbo LoRA ~3 min 25 s
- Ekyawandiikibwa-ku-vidyo mu buzaale; unbypass LoadImage okukyusa ku kifaananyi-ku-vidiyo. Tiled VAE decoding ekendeeza VRAM usage
- Kizingiramu resumable model download script ne real measured timings (tebiteberezebwa)

## Okutandika Amangu

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB okuva mu ModelScope, esobola okuddamu okukozesebwa).
Koppa fayiro za JSON okuva mu `workflows/` okudda mu `<ComfyUI>/user/default/workflows/`, olongoose web UI era ogiggule ng'okozesa Workflow → Browse Workflows.
Ku T2I, buusa obugambo obwesigika; ku T2V era yogera ku ntambula ya kkamera (e.g., 'slow horizontal pan').
Ku kifaananyi-ku vidiyo, ppa Ctrl+B ku LoadImage mu 'kifaananyi-ku-video' ekibinja okugiyingiramu n'okussaako ekitundu ekisooka.

## Ebisaanyizo

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ekola ku sipiidi ya waggulu/entono), 32 GB RAM ekubiddwa, ~35 GB disk; Windows oba Linux.

## Ebimu ku byo

- Ku 720p / emitendera 20 RAM y'enteekateeka eba nnywevu okusinga VRAM; RAM etamala esobola okukomya ekyuma kyonna.
- Entegeka ezalemererwa okutambuzibwa (ng'ekifaananyi 121) ziwandiikiddwa mu bwesimbu ku nkomerero ya README ey'omu China.

## License & Credits

[MIT](../../../LICENSE); copyrights ez'ebifaananyi by'empisa za bannannyinizo, laba NOTICE ne docs/models.md.

---

Okumanya ebisingawo, ebifaananyi by'ekizikiza n'ebitabo byonna, laba [ENKULU EY'OBUCHINJA Obwanguyiddwa](../../../README.md)

