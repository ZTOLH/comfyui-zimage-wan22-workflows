[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Àkójọ àwọn ìtòlẹ́sẹẹsẹ iṣẹ́ ComfyUI tí wọ́n dán wò ní tòótọ́ lórí kọ̀ǹpútà alágbèéká VRAM 12 GB: 2 ìtòlẹ̣sẹẹsẹ-sí- àwòrán + 3 ìtòlẹ̀sẹẹsẹ ọrọ-sí-fidio tí ó ń lo kìkì àwọn kókó ìpilẹ̀ṣẹ̀ ComfyUI ⁇ kò sí àpapọ̀ ìdìpọ̀ òpó oníṣe, kàn gba àwọn àpẹrẹ náà sílẹ̀ kí o sì gbé JSON wọlé.

## Àwọn Àmì

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image ti wọn
- 02 Z-Image Turbo Fast: direct 10242 fun awọn akojọpọ akọọlẹ, ~ 24 s / aworan ti a wiwọn
- 03/04/05 Wan2.2 TI2V-5B fidio: 720p / 20 igbesẹ ~ 8 min, 480p / 16 igbesẹ~ 3 min 40 s, 720p / 6 igbesẹ + Turbo LoRA ~ 3 min 25 s
- Text-to-video nipa aiyipada; unbypass LoadImage lati yipada si aworan-si-fidio. Tiled VAE decoding dinku lilo VRAM
- O wa pẹlu resumable awoṣe download iwe afọwọkọ ati gidi wiwọn timings (kii ṣe iṣiro)

## Ẹsẹ̀kẹsẹ̀ Yí Iṣẹ́ Dání

Ṣe igbasilẹ awọn awoṣe: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB lati ModelScope, tun bẹrẹ).
Ṣe àdàkọ àwọn fáìlì JSON láti `workflows/` sínú `<ComfyUI>/user/default/workflows/`, mú ojú-ọ̀nà ìwúlò orí ayélujára tuntun kí o sì ṣí i nípasẹ̀ Ọ̀nà Ìṣiṣẹ́ → Ṣàbẹwò Àwọn Ọ̀nà Iṣẹ́.
Fun T2I o kan ṣatunkọ awọn rere prompt; fun T2V tun se apejuwe kamẹra išipopada (e.g. 'slow horisontal pan').
Fun aworan-si fidio, tẹ Ctrl+B lori LoadImage ninu ẹgbẹ 'image-to-video' lati yọkuro rẹ ki o fi fireemu akọkọ sii.

## Àwọn Ohun Tí A Nílò

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ṣiṣẹ fun iyara / kekere-res), 32 GB Ramu ti a ṣe iṣeduro, ~ 35 GB disk; Windows tabi Linux.

## Àwọn àlàyé

- Ni 720p / 20 igbesẹ eto Ramu jẹ tighter ju VRAM; insufficient Ramu le fi gbogbo ẹrọ.
- Awọn iṣeto ti o kuna lati ṣiṣẹ (fun apẹẹrẹ awọn fireemu 121) ni a ṣe akọsilẹ ni otitọ ni opin README Kannada.

## Ètò àti Àǹfààní

[MIT](../../../LICENSE); awọn ẹtọ aṣẹ-lori awoṣe jẹ ti awọn onisewe wọn, wo AKIYESI ati docs/models.md.

---

Fún ìsọfúnni síwájú sí i, àwọn àwòrán àpapọ̀ àti ìwé tó kún fún ẹ̀rí, wo [ÀWỌN Ẹ̀SÍ TÓ WÒ DÁKÙTÚ Lórí èdè Ṣáínà](../../../README.md)

