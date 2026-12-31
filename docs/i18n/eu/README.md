[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI lan-fluxuen bilduma bat benetan probatu da 12 GB-ko VRAM ordenagailu eramangarri batean: 2 testu-irudi + 3 testu-bideo lan-fluxu ComfyUI oinarrizko nodoak soilik erabiliz - ez dago nodo pakete pertsonalizaturik, deskargatu ereduak eta inportatu JSON.

## Berezitasunak

- 01 Z-Image Turbo Quality: 1024² → ezkutuan 1.5× → birlagin → RealESRGAN 4× → 3072², ~ 57 s/irudia neurtuta
- 02 Z-Image Turbo Fast: zuzeneko 1024² konposizio-zirriborroetarako, ~24 s/irudi neurtuta
- 05/03/04 Wan2.2 TI2V-5B bideoak: 720p/20 urrats ~8 min, 480p/16 urrats ~3 min 40 s, 720p/6 urrats + Turbo LoRA ~3 min 25 s
- Testu-bideo lehenespenez; desbideratu LoadImage iruditik bideora aldatzeko. Tiled VAE deskodetzeak VRAM erabilera murrizten du
- Eredua deskargatzeko gidoia eta neurtutako denbora errealak barne hartzen ditu (ez estimazioak)

## Azkar hasi

Deskargatu ereduak: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ModelScope-tik, berrezarri daiteke).
Kopiatu JSON fitxategiak `workflows/`-tik `<ComfyUI>/user/default/workflows/`-ra, freskatu webeko interfazea eta ireki Workflow → Arakatu lan-fluxuak.
T2I-rako gonbita positiboa editatu besterik ez dago; T2V-rako kameraren mugimendua ere deskribatu (adibidez, 'panorama horizontal motela').
Iruditik bideorako, sakatu Ctrl+B LoadImage-n 'iruditik bideora' taldean, hura desbideratzeko eta lehen fotograma kargatzeko.

## Beharrezkoak

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funtzionatzen du azkar/erresoluzio baxurako), 32 GB RAM gomendatzen da, ~ 35 GB diskoa; Windows edo Linux.

## Oharrak

- 720p / 20 urratsetan sistema RAM VRAM baino estuagoa da; RAM nahikorik ezak makina osoa izoztu dezake.
- Exekutatu ez diren konfigurazioak (adibidez, 121 fotograma) zintzotasunez dokumentatzen dira Txinako READMEren amaieran.

## Lizentzia eta kredituak

[MIT](../../../LICENSE); ereduaren egile-eskubideak dagozkien argitaletxeenak dira, ikus OHARRA eta docs/models.md.

---

Informazio gehiago, pantaila-irudiak eta dokumentazio osoa [Txinatar Hizkuntza Sinplifikatuaren Irakurketa](../../../README.md)

