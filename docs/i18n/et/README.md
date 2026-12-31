[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI töövoolu suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI töövoogude kogum on tegelikult testitud 12 GB VRAM arvutis: 2 teksti-ku-vaate + 3 teksti-video töövoogu, kasutades ainult ComfyUI põhilisi sõlmeid ⁇ mitte kohandatud sõlmide pakke, lihtsalt laadi mudelid ja impordi JSON.

## Eesmärgid

- 01 Z-Image Turbo kvaliteet: 10242 → latentne 1,5× → uuesti proovida → RealESRGAN 4× → 30722, ~57 s/imgu mõõdetud
- 02 Z-Image Turbo Fast: otsene 10242 koostise jooniste puhul, ~ 24 sekundit/kujut mõõdetuna
- 03/04/05 Wan2.2 TI2V-5B videod: 720p/20 sammud ~8 min, 480p/16 sammud ~3 min 40 s, 720p/6 sammud + Turbo LoRA ~3 min 25 s
- Teksti-video standard; kõrvalehoidame LoadImage'i, et minna pildist-videole.
- Sisaldub uuesti läbi viidud mudeli alla laadimise skript ja reaalsed mõõdetud ajastused (ei hinnangutest)

## Kiire algus

Lase alla laadida mudelid: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ModelScope'ist, taaskäivitav).
Kopeerida JSON-failid `workflows/`-st `<ComfyUI>/user/default/workflows/`-sse, värskendada veebi kasutajaliideta ja avada töövoog → Brausida töövooge.
T2I puhul muudake lihtsalt positiivse sõnumi; T2V puhul kirjeldage ka kaamera liikumist (nt " aeglane horisontaalne pan").
Pilt-video jaoks vajuta "Image to video" grupis LoadImage'i peal Ctrl+B, et selle ümberlõppida ja üles laadida esimene raam.

## Nõuded

ComfyUI 0.34.0+, 12 GB VRAM (8 GB töötab kiir- ja madala resolutsiooni puhul), 32 GB RAM soovitatav, ~ 35 GB disk; Windows või Linux.

## Märkused

- 720p / 20 sammuga süsteem RAM on tihedam kui VRAM; ebapiisav RAM võib külmutada kogu masin.
- Kinnase README lõpus dokumenteeritakse ausalt konfigureeringud, mis ei toimunud (nt 121 raam).

## Litsents ja krediidid

[MIT](../../../LICENSE); mudelite autoriõigused kuuluvad nende vastavatele väljaandjatele, vt märkus ja doc/models.md.

---

Täiendava teabe, ekraanilõpe ja täieliku dokumentaatsiooni saamiseks [Kinnakeelne lihtsustatud lugemine](../../../README.md)

