[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ururinta socodka shaqada ee ComfyUI ayaa dhab ahaantii lagu tijaabiyay laptop 12 GB VRAM ah: 2 qoraal-sawir + 3 qoraal-fiidiyowga oo la adeegsanayo kaliya qanjidhada muhiimka ah ee Comfy UI ⁇ ma jiraan xirmooyin node gaar ah, kaliya soo dejiso moodooyinka iyo soo dhoofso JSON.

## Muuqaalada

- 01 Z-Image Turbo Tayada: 10242 → qarsoodi ah 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / image qiyaasay
- 02 Z-Image Turbo Fast: toos 10242 loogu talagalay qormooyinka isku dhafka, ~ 24 s / muuqaal la cabiray
- 03/04/05 Wan2.2 TI2V-5B videos: 720p / 20 tallaabooyinka ~ 8 min, 480p / 16 tallaabooyin ~ 3 min 40 s, 720p / 6 tallaabo + Turbo LoRA ~ 3 min 25 s
- Qoraalka-fiidiyowga sida caadiga ah; unbypass LoadImage si aad ugu bedesho muuqaal-fiidiyoow. VAE decoding waxay yareysaa isticmaalka VRAM
- Waxaa ku jira qoraalka soo dejinta ee la soo celin karo iyo waqtiyada dhabta ah ee la cabiray (ma aha qiyaaso)

## Bilowga degdegga ah

Soo dejiso moodooyinka: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB laga bilaabo ModelScope, dib loo bilaabi karo).
Nuqulka faylasha JSON ka `workflows/` galay `<ComfyUI>/user/default/workflows/`, cusboonaysiiso UI web iyo furo via Workflow → Browse Workflows.
T2I kaliya saxiix farriinta saxda ah; T2V sidoo kale ku tilmaam dhaqdhaqaaqa kamaradda (tusaale ahaan 'slow horizontal pan').
Sawirka fiidiyowga, riix Ctrl + B on LoadImage kooxda 'sawir-fiidiyoow' si aad uga gudubto oo aad u soo geliso qaabkii ugu horreeyay.

## Shuruudaha

ComfyUI 0.34.0+, 12 GB VRAM (8 GB waxay u shaqeysaa xallinta degdegga ah / hooseeya), 32 GB RAM ayaa lagula talinayaa, ~ 35 GB disk; Windows ama Linux.

## Xogta

- 720p / 20 tallaabooyinka nidaamka RAM-ka ayaa ka adag VRAM; RAM aan ku filnayn wuxuu barafoobi karaa mashiinka oo dhan.
- Qaababka aan la socon karin (tusaale ahaan 121 sawir) waxaa si sax ah loogu diiwaangeliyaa dhamaadka README ee Shiinaha.

## Liisanka & Lacagta

[MIT](../../../LICENSE); xuquuqda daabacaadda moodalku waxay u taalaa daabacayaasha ay ka soo jeedaan, eeg OGEYSIIS iyo docs/models.md.

---

Wixii faahfaahin dheeraad ah, sawirada shaashadda iyo dukumiintiyada buuxa ka eeg [QAADDIIQKA Shiinaha oo Fududahay](../../../README.md)

