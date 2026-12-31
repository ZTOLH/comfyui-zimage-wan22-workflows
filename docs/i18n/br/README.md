[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Un dastumad redoù labour ComfyUI bet amprouet war un urzhiataer hezoug 12 GB VRAM: 2 redoù labour testenn-da-skeudenn + 3 redoù-labour testenn-da-video en ur implijout nodennoù diazez ComfyUI hepken — pakadoù nodennoù personelaet ebet, pellgargañ ar patromoù ha enporzhiañ ar JSON hepken.

## Perzhioù

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → adsample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: 10242 war-eeun evit ar brouilhedoù sevel, ~24 s/skeudenn muzuliet
- 03/04/05 Wan2.2 TI2V-5B videoioù: 720p/20 pazenn ~8 min, 480p/16 pazenn ~3 min 40 s, 720p/6 pazenn + Turbo LoRA ~3 min 25 s
- Testenn-da-video dre ziouer; dilezel LoadImage evit tremen d'ar skeudenn-da-video. An dikodañ VAE karregellek a zigresk implij ar VRAM
- Ennañ skript pellgargañ ar patrom a c'haller adtapout hag amzerioù muzuliet gwirion (n'eo ket prizioù)

## Loc' hañ buan

Pellgargañ ar patromoù: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB eus ModelScope, adtapout).
Eilañ restroù JSON eus `workflows/` e `<ComfyUI>/user/default/workflows/`, freskaat an etrefas implijer web ha digeriñ dre Workflow → Browse Workflows.
Evit T2I n'ho peus nemet kemmañ ar goulenn pozitivel; evit T2V deskrivit ivez lusk ar c'hamera (da sk. 'penn war-eeun gorrek').
Evit ar skeudenn-da-video, pouezit war Ctrl+B war LoadImage er strollad 'skeudenn-da-video' evit distreiñ anezhañ ha pellgargañ ur framm kentañ.

## Reoù ret

ComfyUI 0.34.0+, 12 GB VRAM (8 GB a ya en-dro evit ar resolution buan/izel), 32 GB RAM erbedet, ~35 GB pladenn; Windows pe Linux.

## Notenn

- Da 720p / 20 pazenn eo strishoc'h RAM ar reizhiad eget VRAM; RAM diboell a c'hell stankañ an urzhiataer a-bezh.
- Ar c'hefluniadurioù n'int ket deuet a-benn da vont en-dro (da sk. 121 framm) a vez teuliet en un doare onest e dibenn ar README sinaat.

## Aotre & titouroù

[MIT](../../../LICENSE); gwirioù eilañ ar patrom a zo d'o embannerien, gwelit NOTICE ha docs/models.md.

---

Evit muioc'h a munudoù, skramm-lastez ha teuliadur leun, gwelit ar [README Sinaek eeunaet](../../../README.md)

