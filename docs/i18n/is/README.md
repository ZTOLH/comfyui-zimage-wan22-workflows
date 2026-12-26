[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Samtökin af ComfyUI vinnuflögum reyndar prófað á 12 GB VRAM fartölvu: 2 text-to-image + 3 text-to -video vinnuflæði með aðeins ComfyUI kjarnnúðir ⁇ engin sérsniðnar hnúðar pakka, bara hlaða niður módelin og flytja JSON.

## Líkleikar

- 01 Z-Bild Turbo Gæði: 10242 → latent 1.5× → endurvörun → RealESRGAN 4× → 30722, ~57 s/mynd mælt
- 02 Z-Túrsmynd Turbo Fast: beint 10242 fyrir samsetningar, ~ 24 s/mynd mælt
- 03/04/05 Wan2.2 TI2V-5B myndbönd: 720p/20 skref ~8 min, 480p/16 skref ~3 min 40 s, 720p/6 skref + Turbo LoRA ~3 min 25 s
- Tekst-til-myndband sjálfgefið; afskipa LoadImage til að skipta yfir á mynd-til-vídeó. Tilt VAE dekódun lækka VRAM notkun
- Inniheldur endurskoðað model niðurhal skripti og raunveruleg mælaðir tímasetningar (ekki metingar)

## Hraða byrjun

Sækja mó: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB frá ModelScope, endurtekjanlegt).
Skýra JSON skrár frá `workflows/` í `<ComfyUI>/user/default/workflows/`, endurnýja vef UI og opna með Vinnuflok → Browse Workflows.
Fyrir T2I skal bara breyta jákvæðu viðbrögðinni; fyrir T2V má einnig lýsa hreyfingu myndavélarinnar (t.d. "látt horisótil pan").
Fyrir mynd til mynds skaltu ýta á Ctrl+B á LoadImage í hópnum "mynd til mynds" til að aflífa henni og hlaða upp fyrsta ramma.

## Þörf

ComfyUI 0.34.0+, 12 GB VRAM (8 GB virkar fyrir hraða / lág-lýsing), 32 GB RAM mælt með, ~ 35 GB disk; Windows eða Linux.

## Viðskiptablaði

- Við 720p / 20 skrefum er RAM-kerfið þrengari en VRAM; ófullnægjandi RAM getur fryst alla vélina.
- Skilyrði sem ekki voru í gangi (t.d. 121 ramma) eru skráð heiðarlega í lok KÍNISKA README.

## Leyfingar og lán

[MIT](../../../LICENSE); upphavsrétti fyrirmyndanna tilheyra umsetaðum þeirra, sjá ATTAG og doc/models.md.

---

Til að fá nánari upplýsingar, skjáskot og fullri heimildir sjá [Fullur einfaldur kínverski README](../../../README.md)

