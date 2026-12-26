[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · **Italiano** · [全部 149 种语言 →](../LANGUAGES.md)

# Suite di workflow ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Raccolta di workflow ComfyUI realmente testati su un portatile da 12 GB di VRAM: 2 text-to-image e 3 text-to-video, usando solo i nodi core di ComfyUI — nessun nodo custom: scarica i modelli e importa il JSON.

## Funzionalità principali

- 01 Z-Image Turbo Quality: 1024² → ingrandimento latente → RealESRGAN 4× → 3072², ~57 s/immagine misurati
- 02 Z-Image Turbo Fast: output diretto 1024² per bozze di composizione, ~24 s/immagine
- 03/04/05 Wan2.2 TI2V-5B: 720p/20 passi ~8 min, 480p/16 passi ~3 min 40 s, 720p/6 passi + Turbo LoRA ~3 min 25 s
- Predefinito text→video; rimuovi il bypass di LoadImage per image→video. Decodifica VAE a riquadri riduce la VRAM
- Script di download riprendibile e tempi misurati sul campo (non stime)

## Avvio rapido

Scaricare i modelli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB da ModelScope, riprendibile).
Copia i JSON da `workflows/` in `<ComfyUI>/user/default/workflows/`, aggiorna l'interfaccia e apri da Workflow → Browse Workflows.
Per T2I modifica il prompt positivo; per T2V descrivi anche il movimento della camera (es. «lenta panning orizzontale»).
Per image→video premi Ctrl+B su LoadImage nel gruppo « 图生视频 » per togliere il bypass e carica un fotogramma iniziale.

## Requisiti

ComfyUI 0.34.0+, 12 GB VRAM (8 GB per modalità rapide/bassa risoluzione), 32 GB RAM consigliati, ~35 GB disco; Windows / Linux.

## Note

- A 720p / 20 passi la RAM di sistema è più critica della VRAM; carenza di RAM può bloccare l'intera macchina.
- Le configurazioni non eseguibili (es. 121 fotogrammi) sono segnalate onestamente in fondo al README cinese completo.

## Licenza e crediti

[MIT](../../../LICENSE); i diritti dei modelli appartengono ai rispettivi autori, vedi NOTICE e docs/models.md.

---

Per dettagli completi, screenshot e note tecniche, consultare [Documentazione completa in cinese](../../../README.md)
