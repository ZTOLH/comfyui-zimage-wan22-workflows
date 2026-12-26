[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI munkafolyamat-csomag · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM-os laptopon ténylegesen tesztelt ComfyUI munkafolyamatok: 2 text-to-image + 3 text-to-video, kizárólag a ComfyUI alapcsomópontjaival — nincsenek egyedi csomópontcsomagok, csak töltse le a modelleket és importálja a JSON-t.

## Fő funkciók

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², mérten ~57 s/kép
- 02 Z-Image Turbo Fast: közvetlenül 1024² kompozíciós vázlatokhoz, mérten ~24 s/kép
- 03/04/05 Wan2.2 TI2V-5B videók: 720p/20 lépés ~8 perc, 480p/16 lépés ~3 perc 40 s, 720p/6 lépés + Turbo LoRA ~3 perc 25 s
- Alapértelmezés text-to-video; a LoadImage megkerülésének kikapcsolásával image-to-videora válthat. A csempézett VAE-dekódolás csökkenti a VRAM-használatot
- Folytatható modellletöltő szkriptet és ténylegesen mért időket tartalmaz (nem becsléseket)

## Gyors indítás

Töltse le a modelleket: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB a ModelScope-ról, folytatható).
Másolja a JSON-fájlokat a `workflows/` mappából a `<ComfyUI>/user/default/workflows/` helyre, frissítse a webes felületet, és nyissa meg a Workflow → Browse Workflows úton.
T2I-hez elég módosítani a pozitív promptot; T2V-hez írja le a kamera mozgását is (pl. 'slow horizontal pan').
Image-to-videohoz nyomja meg a Ctrl+B-t a LoadImage csomóponton az 'image-to-video' csoportban a megkerülés feloldásához, és töltse fel az első képkockát.

## Rendszerkövetelmények

ComfyUI 0.34.0+, 12 GB VRAM (8 GB elég a gyors/alacsony felbontású módokhoz), 32 GB RAM ajánlott, ~35 GB lemez; Windows vagy Linux.

## Megjegyzések

- 720p / 20 lépésnél a rendszermemória szűkösebb a VRAM-nál; elégtelen RAM az egész gép lefagyását okozhatja.
- A nem lefutott konfigurációkat (pl. 121 képkocka) őszintén dokumentálja a kínai README vége.

## Licenc és köszönetnyilvánítás

[MIT](../../../LICENSE); a modellek szerzői jogai a kiadóiké, lásd NOTICE és docs/models.md.

---

A részletekért, képernyőképekért és műszaki megjegyzésekért lásd [Teljes kínai dokumentáció](../../../README.md)

