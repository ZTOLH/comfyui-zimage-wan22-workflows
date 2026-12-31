[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Bailiúchán de shreabhadh oibre ComfyUI a thástáladh i ndáiríre ar ríomhaire glúine VRAM 12 GB: 2 shreabhán oibre téacs-le-íomhá + 3 shreabháil oibre téacs le físe ag baint úsáide as nóid lárnacha ComfyUI amháin ⁇ gan pacáistí nóid saincheaptha, ní gá ach na samhlacha a íoslódáil agus an JSON a allmhairiú.

## Features

- 01 Z-Image Turbo Cáilíocht: 10242 → latente 1.5 × → athshampla → RealESRGAN 4 × → 30722, ~ 57 s / íomhá tomhaiste
- 02 Z-Image Turbo Fast: díreach 10242 le haghaidh dréachtaithe comhdhéanta, ~ 24 s / íomhá tomhaiste
- 03/04/05 Wan2.2 Físeáin TI2V-5B: 720p / 20 céimeanna ~ 8 nóiméad, 480p / 16 céimeanna ~ 3 nóiméad 40 s, 720p / 6 céimeanna + Turbo LoRA ~ 3 nóiméad 25 s
- Téacs go físeán de réir réamhshocraithe; unbypass LoadImage chun aistriú chuig íomhá go físeán. Íoslaghdaíonn díchódáil VAE tiled úsáid VRAM
- Cuimsíonn sé scripte íoslódála samhlacha a d'fhéadfaí a athdhearbhú agus amanna tomhais iarbhír (ní meastacháin)

## Tosaíocht Ceart

Múnlaí a íoslódáil: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ó ModelScope, in-athnuaite).
Cóipeáil comhaid JSON ó `workflows/` go `<ComfyUI>/user/default/workflows/`, athnuachan an UI gréasáin agus oscail trí Sreabhadh Oibre → Sreabháin Oibre Brabhsála.
I gcás T2I ní gá ach an t-iarratas dearfach a chur in eagar; i gcás T2V déan cur síos freisin ar ghluaiseacht na ceamara (e.g. 'pan cothrománach mall').
Chun íomhá a chur ar fhíseán, brúigh Ctrl + B ar LoadImage sa ghrúpa 'íomhá a thabhairt ar fhíseáin' chun é a sheachaint agus an chéad fráma a uaslódáil.

## Requirements

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ag obair le haghaidh tapa / íseal-res), 32 GB RAM molta, ~ 35 GB diosca; Windows nó Linux.

## Nótaí

- Ag 720p / 20 céim tá RAM córas níos dlúithe ná VRAM; is féidir le RAM neamhleor an meaisín iomlán a reo.
- Déantar comhdhéanamh nach d'éirigh leo a reáchtáil (e.g. 121 fráma) a dhoiciméadú go hionraic ag deireadh an README Sínis.

## Ceadúnas & Creidtí

[MIT](../../../LICENSE); is le foilsitheoirí faoi seach a bhaineann cóipchearta na múnlaí, féach NOTICE agus docs/models.md.

---

Le haghaidh tuilleadh sonraí, grianghraifí scáileán agus doiciméadú iomlán, féach an [Cluiche Aistriúcháin Shínis Simplified README](../../../README.md)

