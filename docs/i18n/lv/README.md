[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI darbību komplekts, faktiski pārbaudīts uz 12 GB VRAM laptopa: 2 teksta uz attēlu un 3 teksta uz videokļūdu darbības, izmantojot tikai ComfyUI pamata nodosības — nav nepieciešamās nodosības, tikai lejupielādēt modelus un ievietot JSON.

## Īpaši

- 01 Z-Image Turbo kvalitāte: 1024² → latens 1,5× → atkāpšana → RealESRGAN 4× → 3072², ~57 s/attēls mērīts
- 02 Z-Image Turbo ātrāk: tieši 1024² kompozīcijas izveidai, ~24 s/attēls mērīts
- Wan2.2 TI2V-5B videoklīdas: 720p/20 soļi ~8 min, 480p/16 soļi ~3 min 40 s, 720p/6 soļi + Turbo LoRA ~3 min 25 s
- Par defaultu ir teksta uz videoklīdu; lai pārslēgtos uz attēlu uz videoklīdu, izmantojiet LoadImage, Tiled VAE dekodēšana samazina VRAM izmantošanu
- Satur resumējamu modelu lejupielādēšanas skriptu un reālu mērīto laiku (neapmērītus)

## Spiediet ātri

Modelu lejupielādēšana: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB no ModelScope, resumējama)
Kopijuojiet JSON failus no `workflows/` uz `<ComfyUI>/user/default/workflows/`, atjauniniet mājas lapu un atvēriet caur Workflow → Iepriekšējie darbi
T2I gadījumā tikai labi pārveidojiet pozitīvo apstiprinājumu; T2V gadījumā arī aprakstiet kameru kustību (piemēram, 'lēni horizontāla pārvietojums')
Videoklīdas veidošanai, spiediet Ctrl+B LoadImage grūtībās "attēlu uz videoklīdu" grupā, lai to izslēgtu un augšupielādētu pirmo kadrus

## Prasības

ComfyUI 0.34.0+, 12 GB VRAM (8 GB darbojas ātri un ar zemāku rezolūciju), 32 GB RAM ieteicams, ~35 GB diska; Windows vai Linux

## Piezīmes

- 720p / 20 soļi sistēmas RAM ir apsārtināts par VRAM; nepietiekama RAM var apgriezt visu mašīnu
- Nokļūtās konfigurācijas (piemēram, 121 kadrus) tiek pateiktas pārāk taisnīgi Ķīniešu README beigās

## Licences & Kredīti

[MIT](../../../LICENSE); modelu autorties piederības tās atbilstošajiem izdāvējiem, skatīt NOTICE un docs/models.md.

---

Vairāk informācijas, ekrāna attēlus un pilnu dokumentāciju [Vispārējais vienkāršots ķīniešu skaitlis](../../../README.md)

