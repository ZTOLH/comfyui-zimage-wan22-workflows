[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI darba plūsmu kolekcija, kas faktiski testēta uz 12 GB VRAM portatīva: 2 teksta-iz attēla + 3 teksta-uz video darba plūsmas, izmantojot tikai ComfyUI pamatnodus ⁇ nekādus īpašos nodus paketes, vienkārši lejupielādējiet modeļus un importējiet JSON.

## Īpaši

- 01 Z-Images Turbo Kvalitāte: 10242 → latentā 1,5 × → pārmērīgs paraugs → RealESRGAN 4 × → 30722, ~57 s/attēlā mērīts
- 02 Z-Image Turbo Fast: tiešs 10242 kompozīcijas projektiem, ~ 24 s/attēlā mērīts
- 03/04/05 Wan2.2 TI2V-5B video: 720p / 20 soļi ~ 8 min, 480p / 16 soļi ~ 3 min 40 s, 720p / 6 soļi + Turbo LoRA ~ 3 min 25 s
- Teksts-vidējai standarta; unbypass LoadImage, lai pārslēgtu uz attēlu-videi.
- Ietver atjaunojamo modeļa lejupielādēšanas skriptu un reālus mērījumus (neaplēses)

## Spiediet ātri

Noslēgšanas modeļi: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB no ModelScope, atsākami).
Kopēt JSON failus no `workflows/` uz `<ComfyUI>/user/default/workflows/`, atjaunināt tīmekļa lietotāja saskarni un atvērt ar darba plūsmu → Browse Workflows.
T2I gadījumā vienkārši redzi pozitīvo norādījumu; T2V gadījumā arī apraksta kameras kustību (piem., "laika horizontālā pārklāšana").
Ja vēlaties pārvērst attēlu video, iespiediet Ctrl+B uz "LoadImage" grupā "image-to-video", lai to atkārtotu un iekasētu pirmo kadru.

## Prasības

ComfyUI 0.34.0+, 12 GB VRAM (8 GB darbojas ātrā/zema izšķirtspēja), 32 GB RAM ieteikts, ~35 GB disks; Windows vai Linux.

## Piezīmes

- Uz 720p / 20 soļiem sistēmas RAM ir ciešāka nekā VRAM; nepietiekama RAM var iesaldēt visu mašīnu.
- Konfigurācijas, kas neizdevās iespiest (piemēram, 121 kadrs), ir dokumentētas godīgi Ķīnas README beigās.

## Licences & Kredīti

[MIT](../../../LICENSE); paraugu autortiesības pieder attiecīgajiem izdevējiem, sk. NOTICE un docs/models.md.

---

Vairāk informācijas, ekrāna attēlus un pilnu dokumentāciju [Vispārējais vienkāršots ķīniešu skaitlis](../../../README.md)

