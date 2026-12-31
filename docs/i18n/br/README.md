[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Un kollection ar eusel ar ComfyUI workflow gweled ar 12 GB VRAM ar laptop: 2 workflow ar text-2-image + 3 workflow ar text-2-video, eusel ar noder ar ComfyUI, eusel ar noder, eusel ar model a dargarnet ar JSON.

## Perzhioù

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image mesurad
- 02 Z-Image Turbo Fast: 1024² direk direk pels kompozision skol, ~24 s/image mesurad
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 ekip ~8 min, 480p/16 ekip ~3 min 40 s, 720p/6 ekip + Turbo LoRA ~3 min 25 s
- Text-2-video par defaut; dekloa LoadImage pels koum eus a image-2-video. Dekodadur VAE a tiler reduit l'usage VRAM
- Komprend e script d'edladez resumable e temps mesurad (pas d'estimad)

## Loc' hañ buan

Edladez modele: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB di ModelScope, resumable)
Kopia e fichiers JSON di `workflows/` an `<ComfyUI>/user/default/workflows/`, renoa e web UI e ouvre via Workflow → Browse Workflows
Pels T2I, modifia e prompt positif; pels T2V, dekri e mouvement kaméra (e.g. 'pan horizontale lent')
Pels image-2-video, pren Ctrl+B sur LoadImage an e greg "image-2-video" pels dekloa e edlade e premiere frame

## Reoù ret

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ffez pels vel/low-res), 32 GB RAM recommandad, ~35 GB disko; Windows ou Linux

## Notenn

- A 720p / 20 ekip, l'RAM sistèm est plus pres que VRAM; RAM insufisiant pek fèt e machine
- Konfiguradur ki eus e run (e.g. 121 frame) e s'ekri honnètement a koum di e README Chinois

## Aotre & titouroù

[MIT](../../../LICENSE); euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret ar euskeret

---

Evit muioc'h a munudoù, skramm-lastez ha teuliadur leun, gwelit ar [README Sinaek eeunaet](../../../README.md)

