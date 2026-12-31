[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ein líkam af ComfyUI workflows sem hefur verið testað á 12 GB VRAM laptop: 2 texta til myndar + 3 texta til myndar með að notast ComfyUI grundvöllum – engin eigin vinnslu-þjóni, bara hlaða út mál og íska JSON.

## Líkleikar

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/birting
- 02 Z-Image Turbo Fast: direct 1024² fyrir kompositionar ákvarði, ~24 s/birting
- 03/04/05 Wan2.2 TI2V-5B myndir: 720p/20 skipti ~8 min, 480p/16 skipti ~3 min 40 s, 720p/6 skipti + Turbo LoRA ~3 min 25 s
- Mynd til myndar á undan; búa til LoadImage til að skifta í mynd til mynd. Tiled VAE decoding nýttir færri VRAM
- Hefur skrá ákvarðað með model download og reallaga tímabili (ekki skilning)

## Hraða byrjun

Sækja mál: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB frá ModelScope, ákvarðað)
Kóppa JSON skráar frá `workflows/` í `<ComfyUI>/user/default/workflows/`, uppfylla web UI og opna með Workflow → Browse Workflows
Fyrir T2I breytir þú bara positíva myndun; fyrir T2V er það hægt að skilja kamerahugningu (t.d. 'slokkur horisontal').
Fyrir mynd til myndar, trykkja Ctrl+B á LoadImage í grunninni 'mynd til myndar' til að búa til það og sækja fyrsta mynd.

## Þörf

ComfyUI 0.34.0+, 12 GB VRAM (8 GB er hægt fyrir hægt/low-res), 32 GB RAM ákvarðað, ~35 GB skjá; Windows eða Linux

## Viðskiptablaði

- Þegar 720p / 20 skipti er að nota er system RAM hærra en VRAM; óhæfta RAM getur staðfesta allt máli.
- Stillingar sem ekki fóru að keyra (t.d. 121 myndir) eru skilgreindar eftir í endanlegu stöðu Chineska README.

## Leyfingar og lán

[MIT](../../../LICENSE); réttar ákvarða á modeli eru aðeins fyrir þá útgefð, séð í NOTICE og docs/models.md.

---

Til að fá nánari upplýsingar, skjáskot og fullri heimildir sjá [Fullur einfaldur kínverski README](../../../README.md)

