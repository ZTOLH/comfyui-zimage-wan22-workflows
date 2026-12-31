[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V

Akkasumas, fuula-fakkaata ComfyUI kan itti fayyadamu irratti yoo xiqqaate 12 GB VRAM laptop: 2 teeksta-imaana + 3 teekstas-video fuula fakkaata akkasii fayyadamuun noode core ComfyUI - hin qabdu pakki node, mo'ellaawwanii fi JSON dabalataa.

## Fakkii

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: 1024² dirqii akka kompaosiitiin, ~24 s/imaala
- 03/04/05 Wan2.2 TI2V-5B vidyoo: 720p/20 cuqaasi ~8 min, 480p /16 cuqaasii ~3 min 40 s, 710p + Turbo LoRA ~3min 25 s
- Teessa-hiyyaa-vidyoo akka hin taane;unbipass LoadImage'n yoo barbaadde galmee-hiyyeessa-videyoo. Dekodee VAE tayeelloota'e fayyadama VRAM dabalataa
- Akkasumas akkasii keessatti galmeewwan itti fufuu fi yeroon kan miidhamu (hin ta'in)

## Bituu Fuulaa

Fakkeenyaaf, `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable).
Faayilota JSON `workflows/` irraa gara `<ComfyUI>/user/default/workflows/`tti waraabi, UI weeb haaromsi fi karaa Adeemsa Hojii → Adeemsa Hojii Daawwadhu bana.
Akka T2I, yoo barbaadde fuula qabeessa jijjiira; akka T2V'tti ammoo jijjiruu kaameraa ibsa (e.g. 'pan horizantaalii daangeffamaa').
Akka galmee-to-video, Ctrl+B irratti qabsiisa Galmee'ii keessatti 'galmee-too-video' yoo barbaadde akka hin guutamne fi akka dabalatu friima tokko.

## Filannoo

ComfyUI 0.34.0+, 12 GB VRAM (8 GB hojiin ga'aa/baqa-res), 32 GB RAM itti gaafatama, ~35 GB diski; Windows ykn Linux.

## Xiqqaa

- Akka 720p / 20 caccabbiitti, RAM sistiimii ni ciccira akka VRAM; RAM hin barbaachisu maashinni guutuun ni daddabarsa.
- Konfiromsiiwwan hojiirra oolchuu hin dandeenye (misaa'uu, 121 friimii) akka gaariitti kan dabalatamee dha.

## Liiziinii fi Bu'aawwan

[MIT](../../../LICENSE); moodeelli copyrights kan isaaniin maxxansitoota, arge NOTICE fi docs/models.md

---

Akkasumas, akka fuula duraatti, [README dhaan](../../../README.md)

