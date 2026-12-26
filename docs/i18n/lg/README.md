[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ekitundu ky'emirimu gya ComfyUI egikebeddwa ku kompyuta ey'ekika kya VRAM eya 12 GB: 2 text-to-image + 3 text-to -video workflows nga bakozesa comfyUI core nodes zokka ⁇ tewali packs za node ezikoleddwa, download the models and import the json.

## Ebintu

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image meshed
- 02 Z-Image Turbo Fast: 10242 omutuufu ku bikwata ku by'okuteeka mu nkola, ~ 24 s/image
- 03/04/05 Wan2.2 TI2V-5B vidiyo: 720p/20 ebiteeso ~8 min, 480p/16 ebiteeso~3 min 40 s, 720p/6 ebiteeso + Turbo LoRA ~3 min 25 s
- Text-to-video nga ky'oyinza okuteeka; buusa LoadImage osobole okukyusa ku image-to-videos.
- Ekimu ku bintu ebikwataganyizibwa n'ebirala bye biyinza okuggibwawo mu nkola y'ekitabo ekirina omutwe ogugamba nti:

## Okutandika Amangu

`python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB okuva ku ModelScope, ekikyasobola okuddaabirizibwa).
Kopya fayiro za JSON okuva ku `workflows/` okutuuka ku `<ComfyUI>/user/default/workflows/`, omutereezeze omukutu gwa web UI era oguleko nga wayita mu Workflow → Browse Workflows.
Ku T2I, mutegeka obubonero obw'omugaso; ku T2V era n'otegeeza ekikukutu ky'ekizikiza (ng'eky'okulabirako " slow horizontal pan ").
Ku kifaananyi-ku vidiyo, tunyweza Ctrl+B ku LoadImage mu kibiina 'ekifaananyi-ku-vidiyo' okugibuukamu n'okussaako ekitundu ekisooka.

## Ebisaanyizo

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ekola ku bangu/ebikukusa), 32 GB RAM ekiragiddwa, ~ 35 GB disk; Windows oba Linux.

## Ebimu ku byo

- Ku 720p / 20 steps system RAM yeeyongedde okukaluubirira okusinga VRAM; obutasobola kuba na RAM eyetaagisa kisobola okuggya ekikonde kyonna.
- Enkola ez'okuteekawo ebitundu eby'enjawulo ku bitabo by'ebitabo byaffe (e.g., ebipande 121) ziraga nti ebitundu ebyo byali bikyali bya bulijjo.

## License & Credits

[MIT](../../../LICENSE); ebitabo eby'obukulembeze byabyo byebyakolebwa abafulumizi baabwe, laba ENDEBE n'ebiwandiiko/ebitabo.md.

---

Okumanya ebisingawo, ebifaananyi by'ekizikiza n'ebitabo byonna, laba [ENKULU EY'OBUCHINJA Obwanguyiddwa](../../../README.md)

