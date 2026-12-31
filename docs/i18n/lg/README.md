[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Okukunganya emirimu gya ComfyUI mu butuufu egyagezeseddwa ku laptop ya 12 GB VRAM: 2 ebiwandiiko-ku-kifaananyi + 3 ebiwandiiko-ku-vidiyo workflows nga tukozesa ComfyUI core nodes zokka — tewali custom node packs, just download the models and import the JSON.

## Ebintu

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image ekironderwa
- 02 Z-Image Turbo Fast: direct 10242 ku biwandiiko, ~ 24 s/ekifaananyi ekirondeddwa
- 03/04/05 Wan2.2 TI2V-5B vidiyo: 720p/20 emitendera ~8 min, 480p/16 emitendera ~3 min 40 s, 720p/6 emitendera + Turbo LoRA ~3 min 25 s
- Ekyawandiikibwa-ku vidiyo mu buzaale; unbypass LoadImage okukyusa ku kifaananyi-ku vidiyo. Tiled VAE decoding ewansa okukozesa VRAM
- Kizingiramu ekitabo ky'omulembe eky'okuwanula eky'okulabirako n'ebiseera ebituufu eby'okugezesebwa (si kutunula)

## Okutandika Amangu

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB okuva mu ModelScope, esobola okuddamu okukozesebwa).
Koppa fayiro za JSON okuva mu `workflows/` okudda mu `<ComfyUI>/user/default/workflows/`, wezza buggya web UI era ogiggule ng'okozesa Workflow → Browse Workflows.
Ku T2I, buuza obugambo obutuufu; ku T2V era yogera ku ntambula ya kamera (ng'ekyokulabirako 'slow horizontal pan').
Ku kifaananyi-ku vidiyo, ppa Ctrl+B ku LoadImage mu kibiina 'ekifaananyi-ku-video' okukijjako n'okussaako ekifaananyi ekisooka.

## Ebisaanyizo

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ekola ku sipiidi ya waggulu/ekya wansi), 32 GB RAM ekkirizibwa, ~35 GB disk; Windows oba Linux.

## Ebimu ku byo

- Ku 720p / 20 emitendera gy'enkola RAM eba ntono okusinga VRAM; RAM etamala esobola okuyimiriza ekyuma kyonna.
- Enkola ez'enjawulo ezalemererwa (ng'ekibanja 121) ziteekebwako ebiwandiiko ebituufu ku nkomerero ya README ey'omu China.

## License & Credits

[MIT](../../../LICENSE); copyrights ez'ebifaananyi byazo ziri mu bitabo byabwe, laba NOTICE ne docs/models.md.

---

Okumanya ebisingawo, ebifaananyi by'ekizikiza n'ebitabo byonna, laba [ENKULU EY'OBUCHINJA Obwanguyiddwa](../../../README.md)

