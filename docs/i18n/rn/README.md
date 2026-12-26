[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Igikoresho co gukora comfyUI carageragejwe ku mudasobwa y'ubuhinga bwa none ya VRAM iriho GB 12: 2 igicapo c'igishusho+ 3 igicapo ca videwo gikoresha gusa utugozi nyamukuru twa ComfyUI ⁇ nta tugozi tw'ugukoresha, kandaho gusa uturorero hanyuma winjize JSON.

## Ibimenyetso

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: Direct 10242 for composition drafts, ~ 24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B Videos: 720p/20 intambwe ~8 min, 480p/16 intambwe ~3 min 40 s, 720p/6 intambwe + Turbo LoRA ~3 min 25 s
- Text-to-video nk'uko bisanzwe; nuvuge LoadImage kugira uce uhindura image-to-videwo.
- Harimwo inyandiko y'ukurungikaho imodero ishobora gusubira gusubirwamwo be n'ibihe vy'ukuri vyagereranywa (ntibarihinyuza)

## Gutangura ningoga

Uburyo bwo gupima: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ya ModelScope, ishobora gusubirwamwo).
Koperera dosiye za JSON kuva kuri `workflows/` ukazihindura muri `<ComfyUI>/user/default/workflows/`, usubire kuvugurura interineti y'urubuga ukoresheje Workflow → Browse Workflows.
Ku bijanye na T2I, ni ugusohora gusa icandikano c'amajambo y'indirimbo; ku vyerekeye T2V, ni uguserura n'ukuntu kamera iriko iragenda (nk'akarorero, "ikibanza giteganye cifashe neza").
Kugira ngo ubone ishusho igana kuri videwo, kanda Ctrl+B ku gitigiri c'amashusho mu mugwi 'Ifoto igana kuri video' kugira uvyirengagize maze utume haboneka ishusho ya mbere.

## Ibisabwa

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ikora ku buryo bwihuse/butagira ubushobozi bwo kwiyumvira), 32 GB RAM iriko iragirwa, 35 GB disk; Windows canke Linux.

## Amanota

- Ku ntambwe 720p / 20, RAM irarushiriza gukomera kuruta VRAM; iyo RAM idakenewe irashobora gutuma imashini yose ihinduka umwakagara.
- Amategeko ataboneka (nk'akarorero, amakaramu 121) arashigikirwa neza mu mpera y'igitabu ca README c'Ubushinwa.

## Urutonde rw'ibitabu vy'umutsindo

[MIT](../../../LICENSE); uburenganzira bwo kugena imideli ni ubwa nyene bubikiwe abamenyeshamakuru babo, raba AMAKURU n'ibitabu/imideli.md.

---

Ushaka kumenya n'ibindi, amafoto y'icaduka be n'ibitabu vy'ido n'ido, raba [INKURU Y'IGICHINESE YORONDIWE mu buryo bworoshe](../../../README.md)

