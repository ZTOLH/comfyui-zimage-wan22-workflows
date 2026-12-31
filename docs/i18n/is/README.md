[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Safn af ComfyUI workflows reyndar prófað á 12 GB VRAM fartölvu: 2 text-to-image + 3 text-to video workflows með aðeins ComfyUI kjarna hnúta ⁇ engin sérsniðin hnút pakka, bara hlaða niður líkanum og flytja JSON.

## Líkleikar

- 01 Z-Image Turbo Gæði: 10242 → leyndar 1.5 × → endursýning → RealESRGAN 4 × → 30722, ~ 57 s/mynd mæld
- 02 Z-Image Turbo Fast: beint 10242 fyrir samsetningardrög, ~ 24 sekúndur/mynd mæld
- 03/04/05 Wan2.2 TI2V-5B myndbönd: 720p / 20 skref ~ 8 mín, 480p / 16 skref ~ 3 min 40 s, 720p / 6 skref + Turbo LoRA ~ 3 min 25 s
- Text-til-vídeó sjálfgefið; unbypass LoadImage til að skipta yfir í mynd-til-videó. Tiled VAE afkóðun lækkar VRAM notkun
- Inniheldur endurtekjanlegt niðurhalsrit fyrir líkan og raunverulegar mælingar (ekki áætlun)

## Hraða byrjun

Sækja má fyrirmyndir: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB frá ModelScope, endurnýjanleg).
Afritaðu JSON skrár frá `workflows/` inn í `<ComfyUI>/user/default/workflows/`, endurnýja vefviðmót og opna með Workflow → Browse Workflows.
Fyrir T2I er bara að breyta jákvæðu boðorðinu; fyrir T2V skal einnig lýsa hreyfingu myndavélarinnar (t.d. "sveigjanlegur láréttur").
Til mynd-til-myndbands, ýttu á Ctrl+B á LoadImage í 'image-to-video' hópnum til að fara framhjá því og hlaða upp fyrsta ramma.

## Þörf

ComfyUI 0.34.0+, 12 GB VRAM (8 GB virkar fyrir hratt / lágt upplausn), 32 GB RAM mælt með, ~ 35 GB disk; Windows eða Linux.

## Viðskiptablaði

- Við 720p / 20 skref er kerfisminni tættari en VRAM; ófullnægjandi RAM getur fryst alla vélina.
- Uppsetning sem ekki tókst að keyra (t.d. 121 ramma) er skjalfest í lok kínverska README.

## Leyfingar og lán

[MIT](../../../LICENSE); höfundarréttur á fyrirmyndum tilheyrir útgefendum þeirra, sjá NOTICE og docs/models.md.

---

Til að fá nánari upplýsingar, skjáskot og fullri heimildir sjá [Fullur einfaldur kínverski README](../../../README.md)

