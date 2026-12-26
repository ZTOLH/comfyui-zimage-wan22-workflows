[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI darbo srauto komplektas · Z-Image Turbo T2I + Wan2.2 5B T2V

KomfyUI darbo srautų rinkinys iš tikrųjų išbandytas 12 GB VRAM nešiojamuoju kompiuteriu: 2 teksto į vaizdą + 3 teksto į vaizdo darbo srautai, naudojant tik ComfyUI pagrindinius mazgus ⁇ jokių pritaikytų mazgų paketų, tiesiog atsisiųsti modelius ir importuoti JSON.

## Įvairūs požymiai

- 01 Z-Images Turbo kokybė: 10242 → latentinis 1,5× → perimtinis pavyzdys → RealESRGAN 4× → 30722, ~57 s/vaizda matuota
- 02 Z-Image Turbo Fast: tiesioginis 10242 sudėties projektai, išmatuotas ~ 24 s/vaizda
- 03/04/05 Wan2.2 TI2V-5B vaizdo įrašai: 720p/20 žingsniai ~ 8 min, 480p/16 žingsniai ~ 3 min 40 s, 720p/6 žingsniai + Turbo LoRA ~ 3 min 25 s
- Pagalvokite, kad tekstas į vaizdo įrašą; nepavykite LoadImage pereiti prie vaizdo į vaizdo įrašus.
- Įskaitant atnaujinamą modelio atsisiųsti scenarijų ir realius matavimus (ne apskaičiuotus)

## Greitas pradžia

Atsisiunčiami modeliai: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB iš ModelScope, atnaujinama).
Kopiruokite JSON failus iš `workflows/` į `<ComfyUI>/user/default/workflows/`, atnaujinkite interneto interfeilią ir atidaryti per "Workflow → Browse Workflows".
T2I atveju tiesiog redaguokite teigiamą užrašą; T2V atveju taip pat aprašykite fotoaparato judėjimą (pvz., "lėgsni horizontali plokštelė").
Jei norite išvaizdą į vaizdo įrašą, paspauskite Ctrl+B "LoadImage" grupėje "Images to video", kad jį atneštumėte ir įkeltumėte pirmąją lentelę.

## Reikalavimas

KomfyUI 0.34.0+, 12 GB VRAM (8 GB veikia greito/mažojo ryšio), rekomenduojama 32 GB RAM, ~ 35 GB diską; Windows arba Linux.

## Pastabos

- 720p / 20 žingsnių sistemoje RAM yra griežtesnė nei VRAM; nepakankamas RAM gali užšaldyti visą mašiną.
- Konfiguracijos, kurios nepavyko paleisti (pvz., 121 kadra), yra sąžiningai dokumentuojamos Kinijos README pabaigoje.

## Licencijos ir kreditai

[MIT](../../../LICENSE); pavyzdžių autorių teisės priklauso jų atitinkamoms leidėjams, žr. PRIEMDĄ ir doktus/models.md.

---

Daugiau informacijos, ekrano nuotraukų ir išsamios dokumentacijos galima rasti [Visas paprastesnis kinų kalbos skaitymas](../../../README.md)

