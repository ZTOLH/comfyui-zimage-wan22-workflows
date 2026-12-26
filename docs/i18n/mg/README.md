[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Fanangonana ny fizotran'asa ComfyUI izay efa notsapaina tamin'ny solosaina finday VRAM 12 GB: 2 lahatsoratra-to-tsary + 3 hafatra-to-video miasa mampiasa fotsiny ny fototry ny ComfyUI ⁇ tsy misy paika node namboarina, misintona fotsiny ireo maodely ary manafatra ny JSON.

## Endri-javatra

- 01 Z-Image Turbo Kalitao: 10242 → latent 1.5× → santionany indray → RealESRGAN 4× → 30722, ~57 s/s sary no refesina
- 02 Z-Image Turbo Fast: mivantana 10242 ho an'ny drafitra fananganana, ~ 24 s/s ny sary no refesina
- 03/04/05 Wan2.2 TI2V-5B lahatsary: 720p/20 dingana ~8 min, 480p/16 dingana ~3 min 40 s, 720p/6 dingana + Turbo LoRA ~3 min 25 s
- Fandikana lahatsoratra amin'ny lahatsary raha tsy voatery; esory ny LoadImage mba hifanakalozana sary amin'ny horonan-tsary.
- Ahitana ny script fampidinana modely azo averina indray sy ny fotoana tena voatondro (tsy vinavina)

## Manomboka haingana

Modely Download: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB avy amin'ny ModelScope, azo averina indray).
Manaova kopia ireo rakitra JSON avy amin'ny `workflows/` ho `<ComfyUI>/user/default/workflows/`, manavao ny interface web ary sokafy amin'ny alàlan'ny Workflow → Browse Workflows.
Ho an'ny T2I dia manova fotsiny ny fanontaniana tsara; ho an'nyT2V dia mamaritra ihany koa ny fihetsiky ny fakantsary (ohatra "pan-tongotra miadana").
Ho an'ny sary mankany amin'ny lahatsary, tsindrio ny Ctrl+B ao amin'ny LoadImage ao amin'ilay vondrona 'image-to-video' mba tsy hialana aminy ary hampakatra ny sary voalohany.

## Fepetra takiana

ComfyUI 0.34.0+, 12 GB VRAM (8 GB miasa ho an'ny haingam-pandeha / ambany famahana), 32 GB RAM natolotra, ~ 35 GB kapila; Windows na Linux.

## Fanamarihana

- Amin'ny 720p / 20 dingana rafitra RAM dia hentitra kokoa noho ny VRAM; tsy ampy RAM afaka hanamaivana ny milina iray manontolo.
- Ny fanamboarana izay tsy nahavita (ohatra, sary 121) dia voarakitra marina amin'ny faran'ny README sinoa.

## Fahazoan-dàlana sy trosa

[MIT](../../../LICENSE); ny zon'ny mpamoaka modely dia an'ireo mpanonta azy ireo, jereo ny FANAMARINANA sy ny dokam-barotra/models.md.

---

Raha mila tsipiriany bebe kokoa, sary sy antontan-taratasy feno dia jereo ny [Famakiana feno amin'ny teny sinoa tsotra](../../../README.md)

