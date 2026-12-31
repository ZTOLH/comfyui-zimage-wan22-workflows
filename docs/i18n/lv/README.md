[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI darba plūsmas komplekts · Z-Images Turbo T2I + Wan2.2 5B T2V

ComfyUI darba plūsmu kolekcija, kas faktiski testēta 12 GB VRAM laptopi: 2 tekstu-izskats + 3 tekstu-video darba plūsmas, izmantojot tikai ComfyUI pamatnodus ⁇ bez kustamām nodus paketēm, vienkārši izņemjiet modeļus un importējiet JSON.

## Īpaši

- 01 Z-Images Turbo Kvalitāte: 10242 → latentā 1,5× → atkārtoti ņemti paraugi → RealESRGAN 4× → 30722, ~57 s/izskats mērīts
- 02 Z-Images Turbo Fast: tieši 10242 kompozīcijas projektu, ~ 24 s/izskats mērīts
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 pakāpes ~8 min, 480p/16 pakāpes ~3 min 40 s, 720p/6 pakāpes + Turbo LoRA ~3 min 25 s
- Parandai tekstam uz video; atkāpties no LoadImage, lai pārsteitu uz attēlu uz video.
- Apvienota ar atkārtotiem modeļu lejupielādēšanas skriptiem un reāliem mērījumiem (neaplēses)

## Spiediet ātri

Izņemšanas modeļi: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB no ModelScope, atkārtoti).
Kopējiet JSON datumus no `workflows/` uz `<ComfyUI>/user/default/workflows/`, atjauniniet tīmekļa interfaci un atvērt ar Workflow → Browse Workflows.
T2I gadījumā tikai redigējiet pozitīvu uzskatus; T2V gadījumā arī apraksta fotoaparāta kustību (piemēram, "slogu horizontālu peldīti").
Lai novērstu attēlu no video, pavērsīt Ctrl+B LoadImage grupā "Ideja no video" un uzlabojot pirmo kadru.

## Prasības

ComfyUI 0.34.0+, 12 GB VRAM (8 GB darbojas ātrās/zemoties), 32 GB RAM ieteicams, ~ 35 GB diska; Windows vai Linux.

## Piezīmes

- 720p / 20 pakāpes sistēmā RAM ir ciešāka nekā VRAM; nepietiekama RAM var iesaldēt visu mašīnu.
- Konfigurācijas, kas neizpildītas (piemēram, 121 kadri), ir atklāti dokumentētas ĶINESEJAS README beigās.

## Licences & Kredīti

[MIT](../../../LICENSE); modeļa autortiesības pieder to attiecīgajiem izdevējiem, skatīt NOTICE un doc/models.md.

---

Vairāk informācijas, ekrāna attēlus un pilnu dokumentāciju [Vispārējais vienkāršots ķīniešu skaitlis](../../../README.md)

