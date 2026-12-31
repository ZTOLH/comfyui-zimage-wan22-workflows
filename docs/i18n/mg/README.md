[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Sary Turbo T2I + Wan2.2 5B T2V

Fanangonana ny fizotry ny asa ComfyUI izay tena nosedraina tamin'ny solosaina findainy VRAM 12 GB: 2 lahatsoratra-to-sary + 3 workflows an-tsoratra-to-video amin'ny alàlan'ny ComfyUI core nodes ihany ⁇ tsy misy fonosana node manokana, ampidino fotsiny ireo maodely ary ampidiro ny JSON.

## Endri-javatra

- 01 Z-Sary Turbo Kalitao: 10242 → miafina 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / sary norefesina
- 02 Z-Image Turbo Fast: mivantana 10242 ho an'ny famolavolana drafitra, ~ 24 s / sary refesina
- 03/04/05 Wan2.2 TI2V-5B lahatsary: 720p / 20 dingana ~ 8 minitra, 480p / 16 dingana ~ 3 minitra 40 segondra, 720p / 6 dingana + Turbo LoRA ~ 3 minitra 25 segondra
- Ny lahatsoratra-amin'ny lahatsary amin'ny alalan'ny default; tsy mandalo ny LoadImage mba hiova ho sary-amin' ny lahatsary.
- Anisan'izany ny rindrankajy fampidinana modely azo averina ary ny fotoana tena refesina (fa tsy ny tombana)

## Manomboka haingana

Modely azo alaina: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB avy amin'ny ModelScope, azo averina).
Adikao ny rakitra JSON avy amin'ny `workflows/` ho any amin'i `<ComfyUI>/user/default/workflows/`, havaozina ny interface web ary sokafy amin'ny alàlan'ny Workflow → Browse Workflows.
Ho an'ny T2I, amboary fotsiny ny fanentanana tsara; ho an'nyT2V dia farito koa ny fivezivezen'ny fakantsary (ohatra: "fanosehana mihodinkodina miadana").
Ho an'ny sary mankany amin'ny lahatsary, tsindrio ny Ctrl+B eo amin'ny LoadImage ao amin'ny vondrona 'sary-ho-lahatsary' mba hanalana azy io ary hampakatra ny frame voalohany.

## Fepetra takiana

ComfyUI 0.34.0+, 12 GB VRAM (8 GB miasa ho an'ny haingana / ambany-res), 32 GB RAM nanolorana, ~ 35 GB kapila; Windows na Linux.

## Fanamarihana

- Amin'ny 720p / 20 dingana rafitra RAM dia tery kokoa noho ny VRAM; tsy ampy RAM afaka mivaingana ny milina iray manontolo.
- Ireo fikirakirana izay tsy nahavita nihazakazaka (ohatra 121 frame) dia voarakitra am-pahatsorana ao amin'ny faran'ny README Shinoa.

## Fahazoan-dàlana sy trosa

[MIT](../../../LICENSE); ny zon'ny mpamorona modely dia an'ny mpanonta azy avy, jereo NOTICE sy docs/models.md.

---

Raha mila tsipiriany bebe kokoa, sary sy antontan-taratasy feno dia jereo ny [Famakiana feno amin'ny teny sinoa tsotra](../../../README.md)

