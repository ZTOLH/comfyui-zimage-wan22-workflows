[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI töövoogude kogum, mis on tegelikult testitud 12 GB VRAM-i sülearvutis: 2 teksti-pilti + 3 teksti-videot töövoogu kasutades ainult ComfyUI tuuma sõlmeid ⁇ ei ole kohandatud sõlmepakke, lihtsalt laadige alla mudelid ja impordige JSON.

## Eesmärgid

- 01 Z-Image Turbo Kvaliteet: 10242 → latentne 1,5 × → resample → RealESRGAN 4 × → 30722, ~ 57 sekundit / kujutis mõõdetud
- 02 Z-Image Turbo Fast: otsene 10242 kompositsiooni eelnõude puhul, mõõdetud ~ 24 s/pilti
- 03/04/05 Wan2.2 TI2V-5B videod: 720p/20 sammud ~8 min, 480p/16 sammud ~3 min 40 s, 720p/6 sammud + Turbo LoRA ~3 min 25 s
- Teksti-video vaikimisi; unbypass LoadImage, et vahetada pildi-videole. Tiled VAE dekodeerimine vähendab VRAMi kasutamist
- Sisaldab taaskäivitavat mudeli allalaadimisskripti ja reaalseid mõõdetud ajastusi (mitte hinnanguid)

## Kiire algus

Laadige alla mudelid: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ModelScope'ist, taaskäivitatav).
Kopeerige JSON-failid `workflows/`-st ZTP1-sse, värskendage veebi kasutajaliides ja avage töövoog → Töövoogude sirvimine.
T2I puhul tuleb lihtsalt muuta positiivset käskkirja; T2V puhul kirjeldada ka kaamera liikumist (nt "aeglane horisontaalne panneerimine").
Pildist videole, vajutage Ctrl+B-d LoadImage'i peal "piltist videole" grupis, et seda kõrvale jätta ja laadida esimene kaadr.

## Nõuded

ComfyUI 0.34.0+, 12 GB VRAM (8 GB töötab kiire/ madala resolutsiooniga), 32 GB RAM soovitatav, ~35 GB disk; Windows või Linux.

## Märkused

- 720p / 20 astme juures on süsteemi RAM-i võimsus VRAM-ist tihedam; ebapiisav RAM võib kogu masina külmutada.
- Konfiguratsioonid, mis ei suutnud käivitada (nt 121 kaadrit), on dokumenteeritud ausalt Hiina README lõpus.

## Litsents ja krediidid

[MIT](../../../LICENSE); mudelite autoriõigused kuuluvad nende vastavatele kirjastajatele, vt NOTICE ja docs/models.md

---

Täiendava teabe, ekraanilõpe ja täieliku dokumentaatsiooni saamiseks [Kinnakeelne lihtsustatud lugemine](../../../README.md)

