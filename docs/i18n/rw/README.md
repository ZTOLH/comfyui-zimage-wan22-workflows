[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Icyegeranyo cyibikorwa bya ComfyUI mubyukuri cyageragejwe kuri mudasobwa igendanwa ya 12 GB VRAM: 2 inyandiko-ku-shusho + 3 inyandiko-yerekana amashusho yerekana amashusho ukoresheje ComfyUI yibanze gusa - nta paki yabigenewe, gusa ukuramo moderi hanyuma winjize JSON.

## Imirimo

- 01 Z-Image Turbo Ubwiza: 10242 → byihishe 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / ishusho yapimwa
- 02 Z-Image Turbo yihuse: iboneza 10242 kubishushanyo byububiko, ~ 24 s / ishusho yapimishijwe
- 03/04/05 Wan2.2 TI2V-5B videwo: 720p / 20 intambwe ~ 8 min, 480p / 16 intambwe ~ 3 min 40 s, 720p / 6 intambwe + Turbo LoRA ~ 3 min 25 s
- Igisobanuro cy'inyandiko-ku-video mu buryo bw'ibisanzwe; unbypass LoadImage kugirango uhindure ishusho-kuri-videwo. Tiled VAE decoding igabanya ikoreshwa rya VRAM
- Harimo inyandiko yo gukuramo imiterere ishobora gusubirwamo hamwe n'ibihe bipimwa nyabyo (si ibipimo)

## Gutangira vuba

Kuramo imiterere: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB kuva ModelScope, ishobora gusubirwamo).
Kwandika dosiye ya JSON kuva `workflows/` muri `<ComfyUI>/user/default/workflows/`, kuvugurura urubuga rwa interineti hanyuma ufungure ukoresheje Workflow → Gushakisha Imikorere.
Ku T2I, hindura gusa igisubizo cyiza; kuri T2V kandi usobanure ingendo ya kamera (urugero: 'gushushanya buhoro'.
Kugira ngo uhindure ishusho kuri videwo, kanda Ctrl + B kuri LoadImage mu itsinda 'ishusho kuri videyo' kugirango uyivanemo hanyuma ushyireho ifirime ya mbere.

## Ibyo usabwa

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ikora byihuse / ibyemezo-biciriritse), 32 GB RAM byasabwe, ~ 35 GB disiki; Windows cyangwa Linux.

## Ibimenyetso

- Kuri 720p / 20 intambwe sisitemu ya RAM irafunze kuruta VRAM; RAM idahagije irashobora guhagarika imashini yose.
- Imiterere yananiwe gukora (urugero, ibipimo 121) byanditswe neza ku mpera ya README yo mu Bushinwa.

## Imirimo y'ubucuruzi

[MIT] ((LICENSE); uburenganzira bw'inyandiko z'icyitegererezo ni ubw'abanditsi babo, reba AMABWIRIZA na docs/models.md.

---

Niba ushaka ibindi bisobanuro, amashusho ya screenshot n'inyandiko yuzuye, reba [Gusoma mu rurimi rw'igishinwa cyoroheje](../../../README.md)

