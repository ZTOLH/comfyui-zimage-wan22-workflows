[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Safn af ComfyUI verkflæði sem var í raun prófað á 12 GB VRAM fartölvu: 2 texta-í-mynd + 3 texta-í-vídeó verkflæði með því að nota aðeins ComfyUI kjarnahnúta - enga sérsniðna hnútapakka, bara hlaða niður módelinum og flytja inn JSON.

## Líkleikar

- 01 Z-Image Turbo Quality: 1024² → duldt 1,5× → endursýni → RealESRGAN 4× → 3072², ~57 s/mynd mæld
- 02 Z-Image Turbo Fast: bein 1024² fyrir uppkast, ~24 s/mynd mæld
- 03/04/05 Wan2.2 TI2V-5B myndbönd: 720p/20 skref ~8 mín, 480p/16 skref ~3 mín 40 s, 720p/6 skref + Turbo LoRA ~3 mín 25 s
- Sjálfgefið texti í myndband; hafðu framhjá LoadImage til að skipta yfir í mynd-í-myndband. Flísalögð VAE afkóðun lækkar VRAM notkun
- Inniheldur endurnýjanlegt niðurhalshandrit fyrir líkan og raunverulegar mældar tímasetningar (ekki áætlanir)

## Hraða byrjun

Sækja gerðir: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB frá ModelScope, endurnýjanlegt).
Afritaðu JSON skrár frá `workflows/` í `<ComfyUI>/user/default/workflows/`, endurnýjaðu vefviðmótið og opnaðu í gegnum Verkflæði → Skoða verkflæði.
Fyrir T2I breyttu bara jákvæðu hvetjunni; fyrir T2V lýsir einnig hreyfingu myndavélarinnar (t.d. 'hæg lárétt skjámynd').
Fyrir mynd-í-vídeó, ýttu á Ctrl+B á LoadImage í 'image-to-video' hópnum til að fara framhjá því og hlaða upp fyrsta ramma.

## Þörf

ComfyUI 0.34.0+, 12 GB VRAM (8 GB virkar fyrir hraða/lága upplausn), 32 GB vinnsluminni mælt með, ~35 GB diskur; Windows eða Linux.

## Viðskiptablaði

- Við 720p / 20 skref er kerfisvinnsluminni þéttara en VRAM; ófullnægjandi vinnsluminni getur fryst alla vélina.
- Stillingar sem tókst ekki að keyra (t.d. 121 ramma) eru skráðar heiðarlega í lok kínversku README.

## Leyfingar og lán

[MIT](../../../LICENSE); höfundarréttur fyrirmynda tilheyrir viðkomandi útgefendum, sjá TILKYNNING og docs/models.md.

---

Til að fá nánari upplýsingar, skjáskot og fullri heimildir sjá [Fullur einfaldur kínverski README](../../../README.md)

