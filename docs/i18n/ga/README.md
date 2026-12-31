[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Suite Sreabhadh Oibre ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Bailiúchán de shreafaí oibre ComfyUI a ndearnadh tástáil iarbhír ar ríomhaire glúine 12 GB VRAM: 2 shreabhadh oibre téacs-go-íomhá + 3 sreabhadh oibre téacs-go-físeán ag baint úsáide as nóid lárnacha ComfyUI amháin - gan aon phacáistí nód saincheaptha, níl le déanamh ach na samhlacha a íoslódáil agus an JSON a allmhairiú.

## Features

- 01 Cáilíocht Turbo Z-Íomhá: 1024² → folaigh 1.5× → athshampla → RealESRGAN 4× → 3072², ~57 s/íomhá tomhaiste
- 02 Z-Image Turbo Fast: díreach 1024² le haghaidh dréachtaí cumadóireachta, ~24 s/íomhá tomhaiste
- 03/04/05 Físeáin Wan2.2 TI2V-5B: 720p/20 céim ~8 nóim, 480p/16 céimeanna ~3 nóim 40 s, 720p/6 chéim + Turbo LoRA ~3 nóim 25 s
- Téacs-go-físeán de réir réamhshocraithe; dísheachaint LoadImage chun athrú go híomhá go físeán. Laghdaíonn díchódú Tílithe VAE úsáid VRAM
- Áirítear script íoslódála samhaltach in-athshuite agus uainiúcháin fhíor-thomhais (ní meastacháin)

## Tosaíocht Ceart

Samhlacha íoslódáil: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ó ModelScope, in-athshuite).
Cóipeáil comhaid JSON ó `workflows/` go `<ComfyUI>/user/default/workflows/`, athnuachan an Chomhéadain Gréasáin agus oscail trí Shreabhadh Oibre → Brabhsáil Sreafaí Oibre.
Do T2I níl le déanamh ach an leid dearfach a chur in eagar; le haghaidh T2V déan cur síos freisin ar ghluaiseacht ceamara (m.sh. ‘pan cothrománach mall’).
Le haghaidh íomhá-go-físeán, brúigh Ctrl+B ar LoadImage sa ghrúpa 'íomhá go físeán' chun é a dhísheachaint agus an chéad fhráma a uaslódáil.

## Requirements

ComfyUI 0.34.0+, 12 GB VRAM (Oibríonn 8 GB le haghaidh tapa / íseal-res), 32 GB RAM molta, ~ diosca 35 GB; Windows nó Linux.

## Nótaí

- Ag 720p / 20 córas céimeanna tá RAM níos déine ná VRAM; is féidir le RAM neamhleor an meaisín iomlán a reoite.
- Déantar cumraíochtaí nár éirigh leo a rith (m.sh. 121 fráma) a dhoiciméadú go hionraic ag deireadh README na Síne.

## Ceadúnas & Creidtí

[MIT](../../../LICENSE); is lena gcuid foilsitheoirí faoi seach cóipchearta samhlacha, féach NOTICE agus docs/models.md.

---

Le haghaidh tuilleadh sonraí, grianghraifí scáileán agus doiciméadú iomlán, féach an [Cluiche Aistriúcháin Shínis Simplified README](../../../README.md)

