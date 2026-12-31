[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Suite sruth oibre · Z-Image Turbo T2I + Wan2.2 5B T2V

Taispeántar sraith oibre ComfyUI i ndáiríre ar ríomhaire glúine VRAM 12 GB: 2 téacs-le-íomhá + 3 sruth oibre téacs-leo-vídeó ag baint úsáide as nónnótha bunúsacha ComfyUI amháin ⁇ gan pacáistí nóda saincheaptha, ach na samhlacha a íoslódáil agus an JSON a allmhairí.

## Features

- 01 Z-Image Turbo Cáilíocht: 10242 → latent 1.5× → athchúrsáil → RealESRGAN 4× → 30722, ~57 s/imreoir
- 02 Z-Image Turbo Fast: díreach 10242 do dhraghsanna comhdhéanta, ~ 24 s/imreoir
- 03/04/05 Wan2.2 TI2V-5B físeáin: 720p/20 céimeanna ~ 8 min, 480p/16 céimeanna ~ 3 min 40 s, 720p/6 céimeanna + Turbo LoRA ~ 3 min 25 s
- Teachtaireacht chuig físeán de réir réamhshocraithe; déaglaigh LoadImage chun aistriú go grianghraf-go-vídeo. Tilt VAE decoding laghdaíonn úsáid VRAM
- Cuimsíonn scripte íoslódála samhail athsheolmhaithe agus amanna tomharta fíor (ní meastóireachtaí)

## Tosaíocht Ceart

Mhodhanna íoslódála: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ó ModelScope, athnuaite).
Copiáil comhaid JSON ó `workflows/` go `<ComfyUI>/user/default/workflows/`, athnuachan UI an gréasáin agus oscailt trí Workflow → Browse Workflows.
I gcás T2I, déan an t-ordú dearfach a eisiúint; i gcás T2V, déan cur síos freisin ar ghluaiseacht an chamara (mar shampla "pan horisontach íseal").
Chun íomhá-le-vídeo a fháil, brúigh Ctrl+B ar LoadImage sa ghrúpa 'imreoir-le-video' chun é a dhíol agus an chéad chraobh a uaslódáil.

## Requirements

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ag obair le haghaidh tapa / íseal-réasúnacht), 32 GB RAM molta, ~ 35 GB diosc; Windows nó Linux.

## Nótaí

- Ag 720p / 20 céim is crasta RAM an córas ná VRAM; ní féidir le RAM go leor a chur ar fáil don fheiste ar fad.
- Tá na comhsheasmhachtaí a d'éirigh gan rith (m.sh. 121 bhrabhs) clúdaithe go honnóideach ag deireadh an README Shíonaigh.

## Ceadúnas & Creidtí

[MIT](../../../LICENSE); tá cóipchearta samhlacha ag a bhfoilseacháin faoi seach, féach NOTICE agus docs/models.md.

---

Le haghaidh tuilleadh sonraí, grianghraifí scáileán agus doiciméadú iomlán, féach an [Cluiche Aistriúcháin Shínis Simplified README](../../../README.md)

