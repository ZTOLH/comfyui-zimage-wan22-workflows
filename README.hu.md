[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · **Magyar** · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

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

[MIT](LICENSE); a modellek szerzői jogai a kiadóiké, lásd NOTICE és docs/models.md.

---

A részletekért, képernyőképekért és műszaki megjegyzésekért lásd [Teljes kínai dokumentáció](README.md)

