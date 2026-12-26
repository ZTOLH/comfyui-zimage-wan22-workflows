[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · **தமிழ்** · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI வேலைப்பாய்வுத் தொகுப்பு · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM மடிக்கணினியில் உண்மையில் சோதிக்கப்பட்ட ComfyUI வேலைப்பாய்வுகள்: ComfyUI மைய முனைகளை மட்டுமே பயன்படுத்தி 2 உரை-இலிருந்து-படம் + 3 உரை-இலிருந்து-நிகழ்ப்படம் — தனிப்பட்ட முனைத் தொகுப்பு இல்லை, மாதிரிகளைப் பதிவிறக்கி JSON இறக்குமதி செய்யவும்.

## முக்கிய அம்சங்கள்

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → மறுமாதிரி → RealESRGAN 4× → 3072², அளக்கப்பட்ட ~57 s/படம்
- 02 Z-Image Turbo Fast: அமைப்பு வரைவுக்கு நேரடியாக 1024², அளக்கப்பட்ட ~24 s/படம்
- 03/04/05 Wan2.2 TI2V-5B நிகழ்ப்படங்கள்: 720p/20 படிகள் ~8 நிமி, 480p/16 படிகள் ~3 நிமி 40 s, 720p/6 படிகள் + Turbo LoRA ~3 நிமி 25 s
- இயல்புநிலை உரை-இலிருந்து-நிகழ்ப்படம்; படம்-இலிருந்து-நிகழ்ப்படத்திற்கு LoadImage bypass-ஐ நீக்கவும். தைல்டு VAE குறியாக்கம் VRAM பயன்பாட்டைக் குறைக்கிறது
- மீண்டும் தொடங்கக்கூடிய மாதிரிப் பதிவிறக்கக் குறிப்பும் உண்மையான அளவீட்டு நேரங்களும் (மதிப்பீடு அல்ல)

## விரைவுத் தொடக்கம்

மாதிரிகளைப் பதிவிறக்கவும்: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope-லிருந்து ~35 GB, மீண்டும் தொடங்கக்கூடியது).
`workflows/`-லிருந்து JSON கோப்புகளை `<ComfyUI>/user/default/workflows/`-க்கு நகலெடுத்து, வலை இடைமுகத்தைப் புதுப்பித்து Workflow → Browse Workflows மூலம் திறக்கவும்.
T2I-க்கு positive prompt மட்டும் திருத்தவும்; T2V-க்கு கேமரா அசைவையும் விவரிக்கவும் (எ.கா. 'slow horizontal pan').
படம்-இலிருந்து-நிகழ்ப்படத்திற்கு 'image-to-video' குழுவில் LoadImage மீது Ctrl+B அழுத்தி bypass நீக்கி முதல் படத்தைப் பதிவேற்றவும்.

## கணினி தேவைகள்

ComfyUI 0.34.0+, 12 GB VRAM (விரைவு/குறைந்த தீர்மானத்திற்கு 8 GB போதும்), 32 GB RAM பரிந்துரை, ~35 GB வட்டு; Windows அல்லது Linux.

## குறிப்புகள்

- 720p / 20 படிகளில் கணினி RAM, VRAM-ஐ விட இறுக்கமாக இருக்கும்; RAM போதாவிட்டால் முழு இயந்திரமும் உறைந்து போகலாம்.
- இயங்காத அமைப்புகள் (எ.கா. 121 படங்கள்) சீன README-யின் இறுதியில் நேர்மையாகப் பதிவு செய்யப்பட்டுள்ளன.

## உரிமம் & நன்றி

[MIT](LICENSE); மாதிரி உரிமைகள் அந்தந்த வெளியீட்டாளர்களுக்கு உரியது, காண்க NOTICE மற்றும் docs/models.md.

---

முழு விவரங்கள், திரைச் சித்திரங்கள் மற்றும் தொழில்நுட்ப குறிப்புகளுக்கு பார்க்கவும் [முழு சீன ஆவணம்](README.md)

