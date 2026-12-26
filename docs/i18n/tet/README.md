[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Z-Image Turbo T2I + Wan2.2 5B T2V

Koleksaun fluxu servisu ComfyUI ne’ebé teste iha laptop VRAM 12 GB: 2 text-to-image + 3 text- to-video workflows uza de’it nodu núkleu ComfyIU — la presiza pakote nodu custom, basta download modelu sira no importa JSON.

## Karakterístika

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direta 1024² ba kompozisaun draft, ~24 s/image medida
- 03/04/05 Wan2.2 TI2V-5B vídeos: 720p/20 passos ~8 min, 480p /16 passos~3 min 40 s, 710p + Turbo LoRA ~3 min
- Textu-ba-vídeo por orasaun; la'o ba LoadImage atu muda ba imagem-to-video. Dekodifikasaun VAE ho tiles reduz utilizasaun VRAM
- Inclui script download resumável ba modelu no tempu medida real (la'ós estimasaun)

## Inísiu Rápidu

Descarga modelos: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable).
Kopia arquivu JSON husi `workflows/` ba `<ComfyUI>/user/default/workflows/`, refresha interface web no abre via Workflow → Browse Workflows.
Ba T2I edita de'it prompt positivo; ba T2V mós deskripe movimentu kamera (ex. 'slow horizontal pan').
Ba imagem-to-vídeo, preme Ctrl+B iha LoadImage iha grupu 'imagem-para-vídjo' atu la'o ba oin no haruka fila frame dahuluk.

## Requirements

ComfyUI 0.34.0+, 12 GB VRAM (8 GB servisu ba resolusaun aas/baixa), 32 GB RAM recomendadu, ~35 GB disk; Windows ka Linux.

## Nota

- Iha 720p / 20 passos, RAM sistema mak boot liu husi VRAM; RAM ne'ebé la sufisiente bele halo máquina tomak kongelar.
- Konfigurasaun ne'ebé la konsege halai (e.g. 121 frame) mak dokumentadu ho honestu iha aniversáriu README nian.

## Lisensiamentu & Kreditu

[MIT](../../../LICENSE); modelu copyrights pertence ba sira-nia editores, hare NOTICE no docs/models.md.

---

Para hetan de'it detalhes, screenshots no documentasaun kompletu, hare [Full Simplified Chinese README](../../../README.md)

