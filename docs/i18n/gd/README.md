[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Cruinneachadh de shruth-obrach ComfyUI a chaidh a dhearbhadh gu dearbh air laptop VRAM 12 GB: 2 sruth-obrach teacsa gu ìomhaigh + 3 sruth-obrach teacsa-gu bhidio a 'cleachdadh dìreach cnapan cridhe ComfyUI ⁇ chan eil pacaidean cnapan gnàthaichte, dìreach luchdaich sìos na modalan agus cuir a-steach an JSON.

## Feartan

- 01 Z-Image Turbo Càileachd: 10242 → falaichte 1.5 × → ath-thaghadh → RealESRGAN 4 × → 30722, ~ 57 s / ìomhaigh air a thomhas
- 02 Z-Image Turbo Fast: dìreach 10242 airson draibhearan cumadh, ~ 24 s / ìomhaigh air a thomhas
- 03/04/05 Wan2.2 TI2V-5B videos: 720p / 20 ceumannan ~ 8 mionaidean, 480p / 16 cheumannan ~ 3 mionaidean 40 s, 720p / 6 ceumannan + Turbo LoRA ~ 3 min 25 s
- Teacs-gu-bhidio mar as àbhaist; gun a bhith a' dol seachad air LoadImage gus atharrachadh gu ìomhaigh-gu-bideo. Tha decoding VAE tiled a 'lughdachadh cleachdadh VRAM
- A 'toirt a-steach sgriobt luchdachadh sìos modail a ghabhas ath-thòiseachadh agus amannan fìor air an tomhas (chan e tuairmsean)

## Tòisich luath

Luchdaich a-nuas modalan: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB bho ModelScope, ath-thòiseachadh).
Dèan lethbhreac de fhaidhlichean JSON bho `workflows/` a-steach do `<ComfyUI>/user/default/workflows/`, ath-nuadhaich an UI lìn agus fosgail tro Sgaoileadh Obrach → Browse Workflows.
Airson T2I dìreach deasaich an t-iarrtas dearbhach; airson T2V cuideachd a 'toirt cunntas air gluasad camara (m.e.' pan slaodach cothromach '.
Airson ìomhaigh gu bhidio, brùth Ctrl + B air LoadImage anns a 'bhuidheann' ìomhaigh-gu-bhidio 'gus an tilleadh e agus a' chiad fhrèam a luchdachadh suas.

## Riatanasan

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ag obair airson luath / ìosal-res), 32 GB RAM a mholadh, ~ 35 GB diosg; Windows no Linux.

## Notaichean

- Aig 720p / 20 ceumannan tha RAM siostam nas teann na VRAM; faodaidh RAM neo-dhèanta an inneal gu lèir a reochadh.
- Tha rèiteachaidhean nach do dh 'fhàillig ruith (me 121 frèam) air an clàradh gu h-onarach aig deireadh README Sìneach.

## Cead & Crìdean

[MIT](../../../LICENSE); tha còraichean-sgrìobhaidh nan modailean aig na foillsichearan fa leth aca, faic NOTICE agus docs/models.md.

---

Airson tuilleadh mionaideach, dealbh-sgrìn agus sgrìobhainn iomlan, faic an [Còmhlan le bhith a 'leughadh Sìneach sìmplidh](../../../README.md)

