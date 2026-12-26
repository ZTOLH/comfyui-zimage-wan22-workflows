[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Igba Turbo T2I + Wan2.2 5B T2V

Ajọpọ awọn iṣẹ ṣiṣe ComfyUI ti a ṣe idanwo ni otitọ lori kọǹpútà alágbèéká VRAM 12 GB: 2 ọrọ-si aworan + 3 ọrọ-si fidio ṣiṣan ṣiṣẹ nipa lilo nikan ComfyUI core nodes ⁇ ko si awọn paaki node adani, kan mu awọn awoṣe wa kuro ati gbe JSON wọle.

## Àwọn Àmì

- 01 Z-Ifoto Turbo Ànímọ́: 10242 → latent 1.5× → àtúnṣe ayẹwo → RealESRGAN 4× → 30722, ~57 s/ìwòrán ti a ti npa
- 02 Z-Image Turbo Fast: 10242 taara fun awọn agbese ti iṣelọpọ, ~ 24 s / aworan ti a ti wiwọn
- 03/04/05 Wan2.2 TI2V-5B fidio: 720p/20 igbesẹ ~8 min, 480p/16 igbesẹ~3 min 40 s, 720p/6 igbesẹ + Turbo LoRA ~3 min 25 s
- Text-to-video ní àpilẹ̀kọ; yọ LoadImage kúrò láti yí padà sí image-to-video.
- Ó ní àwọn àbájáde ìmúṣẹ tí ó ṣeé ṣe láti túnṣe ṣe, àti àkókò díwọ̀n gidi (kò sí iye iye tó yẹ)

## Ẹsẹ̀kẹsẹ̀ Yí Iṣẹ́ Dání

Àwọn àdàkọ:`python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB láti ModelScope, ó lè tún padà wọlé).
Kọ́ àwọn faili JSON láti `workflows/` sí `<ComfyUI>/user/default/workflows/`, mú UI ìkànnì ayelujara tuntun ṣẹ̀ṣẹ̀ ṣí nípa lílọ sí Iṣẹ → Ṣàwárí Iṣẹ.
Fun T2I ṣatunkọ ọrọ ti o ni itọsọna; fun T2V tun ṣe apejuwe iṣipopada kamẹra (fun apẹẹrẹ "ipele ti o rọọrun").
Fún àwòrán sí fídíò, tẹ Ctrl+B lórí LoadImage nínú àwùjọ 'àwòrán sí fídíó' láti yọ̀ǹda rẹ̀ kí o sì gbé àtẹ́kọ̀ọ́ àkọ́kọ́ sórí.

## Àwọn Ohun Tí A Nílò

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ṣiṣẹ fun iyara / kekere-res), 32 GB RAM ti a ṣe iṣeduro, ~ 35 GB disk; Windows tabi Linux.

## Àwọn àlàyé

- Ní 720p / 20 igbesẹ ètò RAM jẹ ti o nipọn ju VRAM; insufficient RAM le tutu gbogbo ẹrọ.
- Àwọn ìsọ̀rí tí kò ṣiṣẹ́ (bí àpẹẹrẹ, àwọn àwòrán 121) ni a kọ ní pẹ̀lú òtítọ́ ní òpin ìwé README ti èdè Ṣáínà.

## Ètò àti Àǹfààní

[MIT](../../../LICENSE); àwọn ẹ̀tọ́ àdàkọ ti àwọn oníṣègùn wọn, wo ÌṢÀNÀ àti dokísì/models.md.

---

Fún ìsọfúnni síwájú sí i, àwọn àwòrán àpapọ̀ àti ìwé tó kún fún ẹ̀rí, wo [ÀWỌN Ẹ̀SÍ TÓ WÒ DÁKÙTÚ Lórí èdè Ṣáínà](../../../README.md)

