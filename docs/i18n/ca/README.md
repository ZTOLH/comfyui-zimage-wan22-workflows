[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Una col·lecció de fluxos de treball ComfyUI realment testats en un ordinador portàbil VRAM de 12 GB: 2 text-to-image + 3 text-to‐video workflows utilitzant només nods central ComfyUI ⁇ cap paquet de node personalitzat, simplement descarregueu els models i importar el JSON.

## Característiques

- 01 Z-Image Turbo Qualitat: 10242 → latent 1.5× → reesampla → RealESRGAN 4× → 30722, ~57 s/imatge mesurat
- 02 Z-Image Turbo Fast: directe 10242 per a dibuixos de composició, ~ 24 s/imatge mesurat
- 03/04/05 Wan2.2 TI2V-5B vídeos: 720p/20 passos ~ 8 min, 480p/16 passos ~ 3 min 40 s, 720p/6 passos + Turbo LoRA ~ 3 min 25 s
- Text-to-video per defecte; desviar LoadImage per canviar a imatge-a-vídeo. Tiled VAE decodificació redueix l'ús de VRAM
- Incloure guió de descarregar model resumible i horaris reals mesurats (no estimacions)

## Un començament ràpid

Modells de descarregar: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB del ModelScope, reutilitzable).
Copia els arxius JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, refresca la interfície web i obri mitjançant Workflow → Browse Workflows.
Per a T2I només editar la pregunta positiva; per a T2V també descriure el moviment de la càmera (per exemple, "pan horizontal lent").
Per a la imatge-à-vídeo, premeu Ctrl+B en LoadImage al grup 'imatge-a-vídeo' per desviar-lo i carregar un primer quadre.

## Requisits

ComfyUI 0.34.0+, 12 GB VRAM (8 GB funciona per a ràpids/baixes resolucions), 32 GB RAM recomanada, ~ 35 GB disc; Windows o Linux.

## Notes

- A 720p / 20 passos el sistema de RAM és més estricte que la VRAM; una RAM insuficient pot congelar tota la màquina.
- Les configuracions que no van funcionar (per exemple 121 quadres) estan documentades honestament al final del README xinès.

## Licència i crèdits

[MIT](../../../LICENSE); els drets d'autor del model pertanyen als seus respectius editors, veus NOTICE i docs/models.md.

---

Per més detalls, captures d'escrí i documentació completa, consulteu el [Completa lectura simplificada xinesa](../../../README.md)

