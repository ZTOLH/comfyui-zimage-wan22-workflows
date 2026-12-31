[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI töövoogude kogu, mida testiti 12 GB VRAM-i sülearvutis: 2 teksti-pildiks + 3 teksti-videoks töövoogu, kasutades ainult ComfyUI põhisõlmi – pole kohandatud sõlmepakette, laadige lihtsalt mudelid alla ja importige JSON.

## Eesmärgid

- 01 Z-Image Turbo kvaliteet: 1024² → latentne 1,5× → resample → RealESRGAN 4× → 3072², mõõdetud ~57 s/pilt
- 02 Z-Image Turbo Fast: otsene 1024² kompositsiooni mustandite jaoks, mõõdetud ~24 s/pildi kohta
- 03.04.05 Wan2.2 TI2V-5B videod: 720p/20 sammu ~8 min, 480p/16 sammu ~3 min 40 s, 720p/6 sammu + Turbo LoRA ~3 min 25 s
- Vaikimisi tekstist videoks; Tühista LoadImage ümbersõit, et lülituda kujutisest videoks. Plaaditud VAE dekodeerimine vähendab VRAM-i kasutamist
- Sisaldab jätkatavat mudeli allalaadimisskripti ja tegelikke mõõdetud ajastusi (mitte hinnanguid)

## Kiire algus

Mudelite allalaadimine: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ModelScope'ist, jätkatav).
Kopeerige JSON-failid `workflows/`-st `<ComfyUI>/user/default/workflows/`-sse, värskendage veebikasutajaliidest ja avage menüü Töövoog → Sirvi töövooge.
T2I puhul redigeerige lihtsalt positiivset viipa; T2V puhul kirjeldage ka kaamera liikumist (nt 'aeglane horisontaalne panoraam').
Pilt videoks muutmise jaoks vajutage grupis „kujutis videoks” olevas LoadImage'is klahvikombinatsiooni Ctrl+B, et sellest mööda minna ja esimene kaader üles laadida.

## Nõuded

ComfyUI 0.34.0+, 12 GB VRAM (8 GB töötab kiire/madala eraldusvõimega), soovitatav 32 GB RAM, ~35 GB ketas; Windows või Linux.

## Märkused

- 720p / 20 sammu juures on süsteemi RAM väiksem kui VRAM; ebapiisav RAM võib kogu masina külmutada.
- Konfiguratsioonid, mille käivitamine ebaõnnestus (nt 121 kaadrit), dokumenteeritakse ausalt Hiina README lõpus.

## Litsents ja krediidid

[MIT](../../../LICENSE); mudeli autoriõigused kuuluvad nende vastavatele väljaandjatele, vt MÄRKUS ja docs/models.md.

---

Täiendava teabe, ekraanilõpe ja täieliku dokumentaatsiooni saamiseks [Kinnakeelne lihtsustatud lugemine](../../../README.md)

