[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI darbplūsmu kolekcija, kas faktiski pārbaudīta 12 GB VRAM klēpjdatorā: 2 teksta-attēlu + 3 teksta-video darbplūsmas, izmantojot tikai ComfyUI galvenos mezglus — nav pielāgotu mezglu pakotņu, vienkārši lejupielādējiet modeļus un importējiet JSON.

## Īpaši

- 01 Z-Image Turbo kvalitāte: 1024² → latentais 1,5× → atkārtots paraugs → RealESRGAN 4× → 3072², izmērīts ~57 s/attēls
- 02 Z-Image Turbo Fast: tiešais 1024² kompozīcijas melnrakstiem, mērīts ~24 s/attēls
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 soļi ~8 min, 480p/16 soļi ~3 min 40 s, 720p/6 soļi + Turbo LoRA ~3 min 25 s
- Teksts uz video pēc noklusējuma; atceliet LoadImage apiešanu, lai pārslēgtos uz attēlu uz video. Flīžu VAE dekodēšana samazina VRAM izmantošanu
- Ietver atsākta modeļa lejupielādes skriptu un reālos izmērītos laikus (nevis aprēķinus)

## Spiediet ātri

Lejupielādēt modeļus: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB no ModelScope, atsākt).
Kopējiet JSON failus no `workflows/` uz `<ComfyUI>/user/default/workflows/`, atsvaidziniet tīmekļa lietotāja saskarni un atveriet, izmantojot darbplūsmu → Pārlūkot darbplūsmas.
T2I vienkārši rediģējiet pozitīvo uzvedni; attiecībā uz T2V aprakstiet arī kameras kustību (piemēram, “lēna horizontālā panoramēšana”).
Pārveidojot attēlu uz video, nospiediet taustiņu Ctrl+B uz LoadImage grupā “attēls-video”, lai to atceltu un augšupielādētu pirmo kadru.

## Prasības

ComfyUI 0.34.0+, 12 GB VRAM (8 GB darbojas ātrai/zemai izšķirtspējai), ieteicama 32 GB RAM, ~35 GB disks; Windows vai Linux.

## Piezīmes

- Ar 720p / 20 soļiem sistēmas RAM ir mazāka nekā VRAM; nepietiekama RAM var iesaldēt visu mašīnu.
- Konfigurācijas, kuras neizdevās palaist (piemēram, 121 kadrs), tiek godīgi dokumentētas ķīniešu valodas README beigās.

## Licences & Kredīti

[MIT](../../../LICENSE); modeļu autortiesības pieder to attiecīgajiem izdevējiem, skatiet PAZIŅOJUMS un docs/models.md.

---

Vairāk informācijas, ekrāna attēlus un pilnu dokumentāciju [Vispārējais vienkāršots ķīniešu skaitlis](../../../README.md)

