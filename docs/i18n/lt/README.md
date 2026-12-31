[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI darbo srautų rinkinys, iš tikrųjų išbandytas 12 GB VRAM nešiojamuoju kompiuteriu: 2 tekstas į vaizdą + 3 tekstas į vaizdo darbo srautai naudojant tik ComfyUI pagrindinius mazgus ⁇ jokių specialių mazgo paketų, tiesiog atsisiųskite modelius ir importuokite JSON.

## Įvairūs požymiai

- 01 Z-izdinio turbo kokybė: 10242 → latentinis 1,5 × → perpjaustymas → RealESRGAN 4 × → 30722, ~57 sekundės / vaizdas matuojamas
- 02 Z-Image Turbo Fast: tiesioginis 10242 kompozicijos projektui, ~ 24 sekundės / išmatuotas vaizdas
- 03/04/05 Wan2.2 TI2V-5B vaizdo įrašai: 720p / 20 žingsnių ~ 8 min, 480p / 16 žingsnių ~ 3 min 40 s, 720p / 6 žingsniai + Turbo LoRA ~ 3 min 25 s
- Tekstas į vaizdo įrašą pagal numatytuosius nustatymus; nepraleidžiama LoadImage, kad būtų pakeista į vaizdų į vaizdo įrašus.
- Įtraukiami atnaujinami modelio atsisiuntimo scenarijai ir realiai išmatuoti laiko tarpai (ne įvertinimai)

## Greitas pradžia

Atsisiųsti modeliai: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iš ModelScope, atnaujinami).
Kopijuokite JSON failus iš `workflows/` į `<ComfyUI>/user/default/workflows/`, atnaujinkite žiniatinklio vartotojo sąsają ir atidarykite per darbo srautą → Naršykite darbo srautus.
T2I atveju tiesiog redaguokite teigiamą nurodymą; T2V atveju taip pat apibūdinkite kameros judėjimą (pvz., "lėtas horizontalias posūkis").
Jei norite perkelti vaizdą į vaizdo įrašą, paspauskite Ctrl+B mygtuką ant "LoadImage" grupėje "Images-to-video", kad jį aplenktumėte ir įkeltumėte pirmąjį kadrą.

## Reikalavimas

ComfyUI 0.34.0+, 12 GB VRAM (8 GB tinka greitam ir žemu vaizdui), 32 GB RAM rekomenduojama, ~35 GB diskas; Windows arba Linux.

## Pastabos

- 720p / 20 žingsnių sistema RAM yra storesnė nei VRAM; nepakankama RAM gali užšaldyti visą mašiną.
- Konfigūracijos, kurios nebuvo paleistos (pvz., 121 rėmas), yra sąžiningai dokumentuojamos Kinijos README pabaigoje.

## Licencijos ir kreditai

[MIT](../../../LICENSE); modelių autorinės teisės priklauso atitinkamiems leidėjams, žr. NOTICE ir docs/models.md.

---

Daugiau informacijos, ekrano nuotraukų ir išsamios dokumentacijos galima rasti [Visas paprastesnis kinų kalbos skaitymas](../../../README.md)

