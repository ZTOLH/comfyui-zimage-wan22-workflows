[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI darbo eigos, iš tikrųjų išbandytos 12 GB VRAM nešiojamajame kompiuteryje, rinkinys: 2 teksto į vaizdą + 3 teksto į vaizdo įrašus darbo eigos, naudojant tik pagrindinius ComfyUI mazgus – jokių pasirinktinių mazgų paketų, tiesiog atsisiųskite modelius ir importuokite JSON.

## Įvairūs požymiai

- 01 Z-Image Turbo kokybė: 1024² → latentinis 1,5× → pakartotinis mėginys → RealESRGAN 4× → 3072², išmatuota ~57 s/vaizdas
- 02 Z-Image Turbo Fast: tiesioginis 1024² kompozicijos juodraščiams, išmatuota ~24 s/vaizdui
- 03/04/05 Wan2.2 TI2V-5B vaizdo įrašai: 720p/20 žingsnių ~8 min, 480p/16 žingsnių ~3 min 40 s, 720p/6 žingsnių + Turbo LoRA ~3 min 25 s
- Tekstas į vaizdo įrašą pagal numatytuosius nustatymus; atjunkite LoadImage, kad perjungtumėte į vaizdą į vaizdo įrašą. Plytelių VAE dekodavimas sumažina VRAM naudojimą
- Apima tęstinio modelio atsisiuntimo scenarijų ir realų išmatuotą laiką (ne įvertinimus)

## Greitas pradžia

Parsisiųsti modelius: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iš ModelScope, atnaujinamas).
Nukopijuokite JSON failus iš `workflows/` į `<ComfyUI>/user/default/workflows/`, atnaujinkite žiniatinklio vartotojo sąsają ir atidarykite naudodami Darbo eiga → Naršyti darbo eigas.
T2I tiesiog redaguokite teigiamą eilutę; T2V atveju taip pat apibūdinkite kameros judėjimą (pvz., „lėtas horizontalus panoramavimas“).
Jei norite perkelti vaizdą į vaizdo įrašą, paspauskite Ctrl+B „LoadImage“ grupėje „vaizdas į vaizdo įrašą“, kad panaikintumėte jos apėjimą ir įkeltumėte pirmąjį kadrą.

## Reikalavimas

ComfyUI 0.34.0+, 12 GB VRAM (8 GB veikia greitai/mažos raiškos), rekomenduojama 32 GB RAM, ~35 GB diskas; Windows arba Linux.

## Pastabos

- 720p / 20 žingsnių sistemos RAM yra mažesnė nei VRAM; Nepakankamas RAM gali užšaldyti visą mašiną.
- Konfigūracijos, kurių nepavyko paleisti (pvz., 121 kadras), yra sąžiningai dokumentuojamos Kinijos README pabaigoje.

## Licencijos ir kreditai

[MIT](../../../LICENSE); modelio autorių teisės priklauso atitinkamiems jų leidėjams, žr. PRANEŠIMAS ir docs/models.md.

---

Daugiau informacijos, ekrano nuotraukų ir išsamios dokumentacijos galima rasti [Visas paprastesnis kinų kalbos skaitymas](../../../README.md)

