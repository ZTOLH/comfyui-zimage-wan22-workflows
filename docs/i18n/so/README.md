[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ururinta hawlaha shaqada ee ComfyUI ayaa dhab ahaantii lagu tijaabiyay laptop-ka 12 GB VRAM: 2 qoraal-in-sawir + 3 qoraal-si-fiidiyow ah oo isticmaalaya kaliya qodobbada asaasiga ah ee Comfy UI ⁇ ma jiraan xirmooyin qodobo ah, kaliya soo dejiso moodooyinka oo soo dhoofso JSON.

## Muuqaalada

- 01 Z-Image Turbo Tayada: 10242 → la'aan 1.5x → dib u soo saarista muunad → RealESRGAN 4x → 30722, ~57 s/image lagu cabiray
- 02 Z-Image Turbo Fast: toos 10242 oo loogu talagalay qoraallada isku darka, ~ 24 s/image la cabbiro
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 tallaabo ~8 min, 480p/16 tallaabo~3 min 40 s, 720p/6 tallaabo + Turbo LoRA ~3 min 25 s
- Qoraalka-video default; ka bax LoadImage si aad u bedesho image-to-video. VAE decoding Tiled hoos isticmaalka VRAM
- Waxaa ka mid ah qoraalka soo dejinta qaabka dib loo bilaabi karo iyo waqtiga saxda ah ee la cabiray (ma ahan qiyaasta)

## Bilowga degdegga ah

Moodooyinka soo dejinta: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB oo ka yimid ModelScope, dib loo bilaabi karo).
Nuqul faylasha JSON ka `workflows/` in `<ComfyUI>/user/default/workflows/`, cusbooneysiiso UI webka oo fur via Workflow → Browse Workflows.
T2I kaliya edit codsiga wanaagsan; T2V sidoo kale ku tilmaamaan dhaqdhaqaaqa kamaradda (tusaale ahaan "slow horizontal pan").
Wixii sawir-video ah, riix Ctrl+B on LoadImage ee kooxda 'image-to-video' si aad u soo baxdo oo aad u soo dejiso qaabka ugu horeeya.

## Shuruudaha

ComfyUI 0.34.0+, 12 GB VRAM (8 GB waxay u shaqeysaa xawaaraha degdegga ah / cadadka hoose), 32 GB RAM ayaa lagu talinayaa, ~ 35 GB disk; Windows ama Linux.

## Xogta

- Marka la eego 720p / 20 tallaabo nidaamka RAM waa ka adag tahay VRAM; RAM ku filan oo aan lahayn ayaa barafsan kara mashiinka oo dhan.
- Qalabka aan la shaqeyn karin (tusaale ahaan 121 qaab) waxaa si daacad ah loogu diiwaangeliyaa dhamaadka Shiinaha README.

## Liisanka & Lacagta

[MIT](../../../LICENSE); xuquuqda daabacaadda ee noocaas ah waxay u taalaa daabacayaashooda, ka eeg NOTICE iyo docs/models.md.

---

Wixii faahfaahin dheeraad ah, sawirada shaashadda iyo dukumiintiyada buuxa ka eeg [QAADDIIQKA Shiinaha oo Fududahay](../../../README.md)

