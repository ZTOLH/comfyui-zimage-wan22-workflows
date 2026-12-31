[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Seòmar Sruth-obrach ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Cruinneachadh de shruth-obrach ComfyUI air a dhearbhadh gu dearbh air laptop 12 GB VRAM: 2 shruth-obrach teacsa-gu-ìomhaigh + 3 teacsa-gu-bhidio a’ cleachdadh dìreach prìomh nodan ComfyUI - gun phasgan nodan àbhaisteach, dìreach luchdaich sìos na modalan agus cuir a-steach an JSON.

## Feartan

- 01 Z-Image Càileachd Turbo: 1024² → falaichte 1.5 × → ath-shampall → RealESRGAN 4 × → 3072², ~ 57 s / ìomhaigh air a thomhas
- 02 Z-Image Turbo Fast: dìreach 1024² airson dreachan sgrìobhaidh, ~ 24 s / ìomhaigh air a thomhas
- 03/04/05 Bhideothan Wan2.2 TI2V-5B: 720p / 20 ceum ~ 8 mion, 480p / 16 ceumannan ~ 3 mion 40 s, 720p / 6 ceumannan + Turbo LoRA ~ 3 mion 25 s
- Teacs-gu-bhidio gu bunaiteach; unbypass LoadImage gus atharrachadh gu ìomhaigh gu bhidio. Bidh dì-chòdachadh VAE leacach a’ lughdachadh cleachdadh VRAM
- A’ toirt a-steach sgriobt luchdachadh sìos modail ath-ghabhail agus amannan tomhais fìor (chan e tuairmsean)

## Tòisich luath

Luchdaich sìos modalan: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB bho ModelScope, ath-thòiseachadh).
Dèan lethbhreac de fhaidhlichean JSON bho `workflows/` gu `<ComfyUI>/user/default/workflows/`, ùraich an eadar-aghaidh lìn agus fosgail tro Sruth-obrach → Dèan brobhsadh air sruthan-obrach.
Airson T2I dìreach deasaich am brosnachadh adhartach; airson T2V cuideachd thoir cunntas air gluasad camara (me ‘pan còmhnard slaodach’).
Airson dealbh-gu-bhideo, brùth Ctrl+B air LoadImage anns a’ bhuidheann ‘image-to-video’ gus faighinn seachad air agus a’ chiad fhrèam a luchdachadh suas.

## Riatanasan

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ag obair airson luath / ìosal), 32 GB RAM air a mholadh, ~ diosc 35 GB; Windows no Linux.

## Notaichean

- Aig 720p / 20 ceumannan siostam tha RAM nas teinne na VRAM; faodaidh gu leòr RAM an inneal gu lèir a reothadh.
- Tha rèiteachaidhean nach do ruith (me 121 frèam) air an clàradh gu h-onarach aig deireadh README Sìneach.

## Cead & Crìdean

[MIT] (LICENSE); buinidh dlighe-sgrìobhaidh modail do na foillsichearan aca fhèin, faic NOTICE agus docs/models.md.

---

Airson tuilleadh mionaideach, dealbh-sgrìn agus sgrìobhainn iomlan, faic an [Còmhlan le bhith a 'leughadh Sìneach sìmplidh](../../../README.md)

