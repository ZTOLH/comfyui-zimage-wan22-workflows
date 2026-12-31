[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Tha cruinneachadh de sruth-obrach ComfyUI air an deuchainn a dhèanamh air laptop VRAM 12 GB: 2 text-to-image + 3 text-to -video workflows le bhith a 'cleachdadh dìreach prìomh noidean ComfyUI ⁇ gun pacaidean nod custom, dìreach luchdachadh sìos na modailean agus toirt a-steach an JSON.

## Feartan

- 01 Z-Image Turbo Qualität: 10242 → latent 1.5× → ath-sampaill → RealESRGAN 4× → 30722, ~57 s/image measurable
- 02 Z-Image Turbo Fast: dìreach 10242 airson draghan cumadh, ~ 24 s/image measurable
- 03/04/05 Wan2.2 TI2V-5B bhideothan: 720p/20 ceumannan ~8 min, 480p/16 ceumannan~3 min 40 s, 720p/6 ceumannan + Turbo LoRA ~3 min 25 s
- Teacsa gu bhidio le default; cuir às do LoadImage gus gluasad gu dealbh gu bhidio. Tilt VAE decoding a 'lughdachadh cleachdadh VRAM
- Tha a 'toirt a-steach sgriobt luchdachadh sìos modail ath-chuir agus amannan tomhais fìor (chan e buannachdan)

## Tòisich luath

Modalan luchdachadh a-nuas: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB bho ModelScope, ath-chuairteachadh).
Clàraich faidhlichean JSON bho `workflows/` gu `<ComfyUI>/user/default/workflows/`, ath-nuadhaich an UI lìn agus fosgladh tro Workflow → Browse Workflows.
Airson T2I dìreach deasachadh an t-earrainn adhartach; airson T2V cuideachd a 'mìneachadh gluasad camara (me mar" pan cothromach slaodach ").
Airson dealbh gu bhidio, briathraich Ctrl+B air LoadImage anns a 'bhuidheann' dealbh gu bhidio 'gus e a thoirt seachad agus a luchdachadh suas a' chiad frèam.

## Riatanasan

ComfyUI 0.34.0+, 12 GB VRAM (8 GB a 'dèanamh obair airson luath / ìosal-resolusion), 32 GB RAM air a mholadh, ~ 35 GB diosc; Windows no Linux.

## Notaichean

- Aig 720p / 20 ceum rian an t-siostam RAM tha nas teann na VRAM; chan eil RAM gu leòr a dh 'fhaodadh a' inneal gu lèir a bhith air a ghlasadh.
- Tha configuran a cha do ruith (e.g. 121 frèam) air an sgrìobhainn gu h-onarach aig deireadh an README Sìneach.

## Cead & Crìdean

[MIT](../../../LICENSE); tha còraichean-sgrìobhaidh modail a' tighinn dha na foillsichearan co-fhreagarrach aca, faic NOTICE agus docs/models.md.

---

Airson tuilleadh mionaideach, dealbh-sgrìn agus sgrìobhainn iomlan, faic an [Còmhlan le bhith a 'leughadh Sìneach sìmplidh](../../../README.md)

