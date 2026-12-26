[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

'n Versameling van ComfyUI werkstrome wat eintlik op 'n 12 GB VRAM-laptop getoets is: 2 teks-tot-beeld + 3 teks-tot -video werkstrome met slegs ComfyUI kernknope ⁇ geen aangepaste knooppakke nie, laai net die modelle af en voer die JSON in.

## Kenmerke

- 01 Z-Image Turbo Kwaliteit: 10242 → latent 1.5× → hermonsters → RealESRGAN 4× → 30722, ~57 s/beeld gemeet
- 02 Z-Image Turbo Fast: direkte 10242 vir samestellingstelsels, ~ 24 s/beeld gemeet
- 03/04/05 Wan2.2 TI2V-5B video's: 720p/20 stappe ~ 8 min, 480p/16 stappe ~ 3 min 40 s, 720p/6 stappe + Turbo LoRA ~ 3 min 25 s
- Teks-tot-video standaard; om LoadImage te ontwyk om oor te skakel na beeld-tot-videodekoding.
- Bevat herhaalbare model aflaai script en werklike gemeet tydsberekeninge (nie ramings)

## Vinnige begin

Aflaai modelle: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB van ModelScope, hervatbaar).
Kopieer JSON lêers van `workflows/` in `<ComfyUI>/user/default/workflows/`, verfris die web UI en oop via Workflow → Blaai werkstrome.
Vir T2I redigeer net die positiewe oproep; vir T2V beskryf ook kamera beweging (bv. "slow horizontal pan").
Vir beeld-tot-video, druk Ctrl+B op LoadImage in die 'beeld-tot-videogroep' om dit te ontwyk en laai 'n eerste prentjie.

## Vereistes

ComfyUI 0.34.0+, 12 GB VRAM (8 GB werk vir vinnige / lae-resolusie), 32 GB RAM aanbeveel, ~ 35 GB skyf; Windows of Linux.

## Notas

- By 720p / 20 stap stelsel RAM is stywer as VRAM; onvoldoende RAM kan die hele masjien vries.
- Konfigurasies wat nie uitgevoer is nie (bv. 121 rame) word eerlik gedokumenteer aan die einde van die Chinese README.

## Lisensie en krediete

[MIT](../../../LICENSE); model kopiereg behoort aan hul respectieve uitgewers, sien NOTICE en docs/models.md.

---

Vir meer besonderhede, skermkiekies en volledige dokumentasie, sien die [Volledige vereenvoudigde Chinese LEES](../../../README.md)

