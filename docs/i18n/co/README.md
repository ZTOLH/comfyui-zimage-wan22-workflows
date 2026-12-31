[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Una cullizzioni di flussi di travagliu ComfyUI in realtà testata nantu à un laptop VRAM 12 GB: 2 flussi di travagliu testu-à-imaghjini + 3 flussi di travagliu testu-à-video utilizendu solu nodi core ComfyUI - senza pacchetti di nodi persunalizati, basta à scaricà i mudelli è impurtà u JSON.

## Carattiristichi

- 01 Z-Image Turbo Qualità: 1024² → latente 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/immagine misurata
- 02 Z-Image Turbo Fast: diretta 1024² per bozze di cumpusizioni, ~ 24 s/imaghjini misurati
- 03/04/05 Wan2.2 TI2V-5B video: 720p/20 passi ~8 min, 480p/16 passi ~3 min 40 s, 720p/6 passi + Turbo LoRA ~3 min 25 s
- Text-to-video per automaticamente; unbypass LoadImage per passà à image-to-video. A decodificazione VAE piastrellata riduce l'usu di VRAM
- Include un script di scaricamentu di mudelli riprendibili è i tempi veri misurati (micca stime)

## Avviu rapidu

Scaricate mudelli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB da ModelScope, resumable).
Copia i fugliali JSON da `workflows/` in `<ComfyUI>/user/default/workflows/`, rinfriscà l'UI web è apre via Workflow → Browse Workflows.
Per T2I solu edità u prompt pusitivu; per T2V descrive ancu u muvimentu di a camera (per esempiu, "panoramica horizontale lenta").
Per l'image-to-video, appughjà Ctrl + B in LoadImage in u gruppu "image-to-video" per annullà è caricate un primu quadru.

## Riquisiti

ComfyUI 0.34.0+, 12 GB VRAM (8 GB travaglia per fast / low-res), 32 GB RAM cunsigliatu, ~ 35 GB discu; Windows o Linux.

## Note

- A RAM di sistema di 720p / 20 passi hè più strettu cà VRAM; RAM insufficiente pò congelate tutta a macchina.
- E cunfigurazioni chì ùn anu fallutu per eseguisce (per esempiu, 121 frames) sò documentati onestamente à a fine di u README Chinese.

## Licenza e crediti

[MIT](../../../LICENSE); i copyright di mudelli appartenenu à i so rispettivi editori, vede AVVISU è docs/models.md.

---

Pi cchiù dettagghi, screenshots e documentazzioni cumpleta, vidi u situ web di [README Cinisi Simplificatu Completu](../../../README.md)

