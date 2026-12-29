[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI töövõime pakett · Z-Image Turbo T2I + Wan2.2 5B T2V

Komplekt ComfyUI töövõimeid, mis on tõsiasjaks testitud 12 GB VRAM laptopil: 2 teksti-kuvaga + 3 teksti-vidiograafi töövõime, kasutades ainult ComfyUI põhikoodi nodeid – mitte erinevaid node-pakke, vaid laadige alla modele ja importige JSON.

## Eesmärgid

- 01 Z-Image Turbo Kvaliteet: 1024² → latents 1,5× → uuesti kuvandamine → RealESRGAN 4× → 3072², ~57 s/kuvale mõistetud
- 02 Z-Image Turbo Kiire: suurepärane 1024² koostamise eelkäivituseks, ~24 s/kuvale mõistetud
- 03/04/05 Wan2.2 TI2V-5B videod: 720p/20 sammu ~8 min, 480p/16 sammu ~3 min 40 s, 720p/6 sammu + Turbo LoRA ~3 min 25 s
- Vaata kuvatöödust vaikimisi; lõhutage LoadImage, et pöörduvad kuvale-videole. Tiled VAE dekoodimine vähendab VRAM kasutust
- Sisaldab järjestusliku modeli alla laadimise skripti ja reaalselt mõistetud aja (mitte arvutatud)

## Kiire algus

Modelide alla laadimine: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope-st, järjestuslik).
Kopeerige JSON failid `workflows/` `<ComfyUI>/user/default/workflows/`-sse, uuenda web-ülesliidu ja avage Workflow → Browse Workflows.
T2I korral editeerige positiivne kuvaprompt; T2V korral kirjelda kaamera liikumist (nt 'lahkumine horisontaalselt').
Kuvale-videole: vajadusel klõpsake Ctrl+B LoadImage 'kuvale-videole' gruppis, et lõhutada ja üleslaadida esimene kujund.

## Nõuded

ComfyUI 0.34.0+, 12 GB VRAM (8 GB töötab kiireks ja madalaks resoluutsiooniks), 32 GB RAM soovitav, ~35 GB kõrvalt; Windows või Linux

## Märkused

- 720p / 20 sammu puhul on süsteemiväli tugevam kui VRAM; piisava vähemalt memoori võib tühjendada kogu seadme.
- Sellest, mis ei töötanud (nt 121 kuvatöödust), on tõusvasti kirjeldatud lõppu eesti README-s.

## Litsents ja krediidid

[MIT](../../../LICENSE); modeli kõrvalt on võetud nende väljadele, vaata NOTICE ja docs/models.md.

---

Täiendava teabe, ekraanilõpe ja täieliku dokumentaatsiooni saamiseks [Kinnakeelne lihtsustatud lugemine](../../../README.md)

