[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB-ko VRAM ordenagailu eramangarri batean probatutako ComfyUI lan-fluxuen bilduma: 2 testutik irudi aldera + 3 testutik bideorako lan-fluxua ComfyUI core nodoak soilik erabiliz ⁇ ez dago gune pertsonalizaturik, ereduak deskargatu eta JSON inportatu.

## Berezitasunak

- 01 Z-Irudi Turbo Kalitatea: 10242 → ezkutuko 1,5 × → errepikatu → RealESRGAN 4 × → 30722, ~57 s / irudia neurtua
- 02 Z-Image Turbo Fast: zuzena 10242 konposaketa zirriborroetarako, ~ 24 s / irudi neurtua
- 03/04/05 Wan2.2 TI2V-5B bideoak: 720p / 20 urrats ~ 8 minutu, 480p / 16 urrats ~ 3 minutu 40 segundo, 720p / 6 urrats + Turbo LoRA ~ 3 minutu 25 segundo
- Testutik bideora lehenetsiak; unbypass LoadImage iruditik bideora aldatzeko. VAE dekodetzeak VRAM erabilera murrizten du
- Modeloaren deskarga-script berreskuragarria eta benetako denbora neurtuak barne (ez dira estimazioak)

## Azkar hasi

Deskargatu ereduak: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope-tik, berreskuragarri).
JSON fitxategiak kopiatu `workflows/`-tik `<ComfyUI>/user/default/workflows/`-ra, webeko interfazea berritu eta ireki lan-fluxuaren bidez → Browse Workflows.
T2I-rentzat, besterik gabe, aldaketa positiboa egin behar da; T2V-rentzat kamera mugimendua ere deskribatzen da (adibidez, "pan horizontal geldoa").
Irudi-bideo egiteko, sakatu Ctrl+B 'Irudi-bidio' taldeko Kargatu irudia lehen fotograma igotzeko.

## Beharrezkoak

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funtzionatzen du erresoluzio azkar / baxuarekin), 32 GB RAM gomendatzen da, ~ 35 GB diskoa; Windows edo Linux.

## Oharrak

- 720p / 20 urratsetan sistema RAM VRAM baino estuagoa da; RAM nahikoa ez izateak makina osoa izoztu dezake.
- Ez ziren exekutatzen konfigurazioak (adibidez, 121 fotograma) zintzoki dokumentatuta daude Txinako READMEaren amaieran.

## Lizentzia eta kredituak

[MIT](../../../LICENSE); ereduaren egile eskubideak dagozkien argitaletxeetakoak dira, ikusi Oharra eta docs/models.md.

---

Informazio gehiago, pantaila-irudiak eta dokumentazio osoa [Txinatar Hizkuntza Sinplifikatuaren Irakurketa](../../../README.md)

