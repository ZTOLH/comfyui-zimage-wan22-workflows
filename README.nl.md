[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · **Nederlands** · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI-workflowsuite · Z-Image Turbo T2I + Wan2.2 5B T2V

Een verzameling ComfyUI-workflows daadwerkelijk getest op een laptop met 12 GB VRAM: 2 text-to-image + 3 text-to-video workflows met uitsluitend ComfyUI-kernknooppunten — geen custom-nodepakketten, alleen modellen downloaden en JSON importeren.

## Belangrijkste functies

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/afbeelding gemeten
- 02 Z-Image Turbo Fast: direct 1024² voor compositieontwerpen, ~24 s/afbeelding gemeten
- 03/04/05 Wan2.2 TI2V-5B-video's: 720p/20 stappen ~8 min, 480p/16 stappen ~3 min 40 s, 720p/6 stappen + Turbo LoRA ~3 min 25 s
- Standaard text-to-video; schakel LoadImage uit bypass voor image-to-video. Getegelde VAE-decodering verlaagt het VRAM-gebruik
- Inclusief hervatbaar modeldownloadscript en werkelijk gemeten tijden (geen schattingen)

## Snel aan de slag

Download modellen: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB van ModelScope, hervatbaar).
Kopieer JSON-bestanden uit `workflows/` naar `<ComfyUI>/user/default/workflows/`, ververs de webinterface en open via Workflow → Browse Workflows.
Voor T2I pas je alleen de positieve prompt aan; voor T2V beschrijf je ook camerabeweging (bijv. 'slow horizontal pan').
Voor image-to-video druk je op Ctrl+B op LoadImage in de groep 'image-to-video' om de bypass op te heffen en een eerste frame te uploaden.

## Systeemvereisten

ComfyUI 0.34.0+, 12 GB VRAM (8 GB werkt voor snelle/lage resolutie), 32 GB RAM aanbevolen, ~35 GB schijf; Windows of Linux.

## Opmerkingen

- Bij 720p / 20 stappen is het systeemgeheugen krapper dan het VRAM; onvoldoende RAM kan de hele machine bevriezen.
- Configuraties die niet liepen (bijv. 121 frames) worden eerlijk gedocumenteerd aan het einde van de Chinese README.

## Licentie & bronvermelding

[MIT](LICENSE); modelauteursrechten berusten bij de respectieve uitgevers, zie NOTICE en docs/models.md.

---

Alle details, schermafbeeldingen en technische notities vindt u in [Volledige Chinese documentatie](README.md)

