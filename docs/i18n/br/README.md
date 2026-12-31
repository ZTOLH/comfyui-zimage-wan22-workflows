[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V

Un dastumad a c'hleñvedoù labour ComfyUI arnodet war ur 12 GB VRAM laptop: 2 destenn-da-skramm + 3 c'hlommoù skrid-da -video o implijout klomoù ker ComfyIU hepken — n'eus ket pakadoù klomoü personalaet, pellgargañ an doareoù ha enporzhiañ JSON.

## Perzhioù

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resampled → RealESRGAN 4× → 3072², ~57 s/skeudenn meneget
- 02 Z-Image Turbo Fast: dre ziouer 1024² evit ar broulhed kempenn, ~24 eil/skeudenn meneget
- 03/04/05 Wan2.2 TI2V-5B videoioù: 720p/20 palioù ~8 min, 480p /16 palioù~3 min 40 s, 710p + Turbo LoRA ~3 min
- Testenn-da-video dre ziouer; distreiñ LoadImage evit mont da skeudenn-da‑video. An degoadur VAE karget a zigresk arver VRAM
- Enlakaat a ra urzhiataerioù pellgargañ ar modeloù ha gwir amzerioù mesur (nemet skeudennadurioù)

## Loc' hañ buan

1935: Jean-Pierre Boulez, sonaozour gall (b.
Eilañ ar restroù JSON eus `workflows/` da `<ComfyUI>/user/default/workflows/`, adtresañ an etrefas web ha digeriñ dre Argerzhoù → Furchal en argerzhioù.
Evit T2I, embannit an askelennoù pozitivel hepken; evit T2V deskrivañ reizhiad ar kamera ivez (e.g. 'spann a-zremm').
Evit ar skeudenn-da-video, pouezit war Ctrl+B war KargañSkeudenn er strollad 'skeudenn da video' evit distreiñ anezhañ hag ezkargañ ur stern kentañ.

## Reoù ret

128 MB RAM (32 GB a-bouez evit ar c'heflusker), 500 MB RAM, pe muioc'h.

## Notenn

- E 720 e voe lakaet da roue, ha goude-se ez eo bet anvet da impalaer.
- An 121 framm a zo bet tennet eus ar c'hefluniadur (e.g.) ha diskrivet e fin an README sinaek.

## Aotre & titouroù

[MIT](../../../LICENSE); aotreoù-krouiñ ar godell a zo da egile an embanner, gwelit NOTICE ha docs/models.md

---

Evit muioc'h a munudoù, skramm-lastez ha teuliadur leun, gwelit ar [README Sinaek eeunaet](../../../README.md)

