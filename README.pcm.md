[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · **Nigerian Pidgin** · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

One collection of ComfyUI workflows wey dem really test for 12 GB VRAM laptop: 2 text-to-image + 3 text-to-video wey only use ComfyUI core nodes — no custom node pack, just download di models and import di JSON.

## Di Main Thing Dem

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², dem measure ~57 s/image
- 02 Z-Image Turbo Fast: straight 1024² for composition drafts, dem measure ~24 s/image
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- E dey default to text-to-video; to switch to image-to-video, remove bypass for LoadImage. Tiled VAE decoding dey lower VRAM use
- E get resumable model download script and real measured timings (no estimation)

## How to Start Am Quick

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, you fit resume am).
Copy JSON files from `workflows/` go `<ComfyUI>/user/default/workflows/`, refresh di web UI and open through Workflow → Browse Workflows.
For T2I just edit di positive prompt; for T2V describe camera movement too (like 'slow horizontal pan').
For image-to-video press Ctrl+B on LoadImage inside 'image-to-video' group to unbypass am and upload first frame.

## Wetin You Need

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fit work for fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Take Note

- For 720p / 20 steps, system RAM dey tighter than VRAM; if RAM no reach, di whole machine fit freeze.
- Configurations wey fail to run (like 121 frames) dem document am honestly for di end of Chinese README.

## License & Credit

[MIT](LICENSE); model copyrights belong to their publishers, check NOTICE and docs/models.md.

---

For all di details, screenshots and technical notes, check [Full Chinese Doc](README.md)

