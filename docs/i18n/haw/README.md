[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ʻO ka Z-Image Turbo T2I + Wan2.2 5B T2V

He hōʻiliʻili o nā kahawai hana ComfyUI i hoʻāʻo ʻia ma kahi kamepiula 12 GB VRAM: 2 text-to-image + 3 text-video workflows e hoʻohana ana wale nō i nā node core ComfyIU - ʻaʻohe pahu node custom, e kiʻi wale i nā manaʻo a hoʻokomo i ka JSON.

## Nā Hiʻohiʻona

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s / kiʻi i ka mea e ho'āʻo ai
- 02 Z-Image Turbo Fast: hoʻouna i ka 1024² no nā drafts o ke kaulike, ~ 24 s / kiʻi i kālailai ʻia
- 03/04/05 Wan2.2 TI2V-5B wikiō: 720p / 20 kaʻina hana ~8 min, 480p/16 kaʻana like i nā mea a pau ~3 minuke 40 s, 710p + Turbo LoRA ~3 min 25 s
- Ka hua'ōlelo-i-ka-pūnaewele ma ke kumu kūʻai; unbypass LoadImage e hoʻololi i ka kiʻi-i ka-pūnai. Hoʻopōkole ka decoding VAE tiled i ka hoʻohana VRAM
- Hāʻawi i ka hoʻoiho moʻo hou ʻia o nā script a me nā manawa kūpono e hōʻike ana (ʻaʻole nā ​​mea manaʻo)

## Ka hoʻomaka wikiwiki

Hoʻoiho i nā ʻano: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB mai ModelScope, hiki ke hoʻomau).
Kope i nā faila JSON mai `workflows/` i loko o `<ComfyUI>/user/default/workflows/`, hoʻohou hou i ka UI pūnaewele a wehe ma o Workflow → Browse Workflows.
No T2I e hoʻoponopono wale i ka hōʻailona maikaʻi; no T2V e wehewehe pū ana i nā hana kamepiula (e like me 'slow horizontal pan').
No ka kiʻi-i-ka-pūnaehana, e paʻa i Ctrl+B ma LoadImage i loko o ke poʻo 'kiʻi i ka wikiō' e hoʻokuʻu iā ia a hoʻouka i kahi kikokiko mua.

## Nā pono

ComfyUI 0.34.0+, 12 GB VRAM (8 GB hana no ka wikiwiki / haʻahaʻa-res), 32 GB RAM i hoʻohiki ʻia, ~35 GB disk; Windows a i ʻole Linux.

## Nā Mana

- Ma 720p / 20 mau ala, he paʻakikī ka RAM o ka hoʻonohonoho ma mua o VRAM; hiki i ka RAM ʻole ke hoʻoheheʻe i ka mīkini holoʻokoʻa.
- ʻO nā hoʻonohonoho i nalowale e holo (e like me 121 mau frame) ua kākau inoa maikaʻi ʻia ma ka hopena o ka Chinese README.

## Kaʻana like & Credits

[MIT] (LICENSE); nā kuleana kope o ka hōʻailona e pili ana i kā lākou mea hoʻolaha, e ʻike iā NOTICE a me docs/models.md.

---

No nā kiko'ī hou aʻe, screenshots a me ka palapala piha, e nānā i [Full Chinese hoʻohālike README](../../../README.md)

