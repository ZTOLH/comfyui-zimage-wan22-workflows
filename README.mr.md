[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · **मराठी** · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI वर्कफ्लो सूट · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM लॅपटॉपवर प्रत्यक्ष चाचणी झालेल्या ComfyUI वर्कफ्लोचा संग्रह: फक्त ComfyUI कोर नोड्स वापरून 2 टेक्स्ट-टू-इमेज + 3 टेक्स्ट-टू-व्हिडिओ — कोणताही कस्टम नोड पॅक नाही, फक्त मॉडेल डाउनलोड करा व JSON आयात करा.

## मुख्य वैशिष्ट्ये

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², मोजलेले ~57 s/प्रतिमा
- 02 Z-Image Turbo Fast: रचना मसुद्यासाठी थेट 1024², मोजलेले ~24 s/प्रतिमा
- 03/04/05 Wan2.2 TI2V-5B व्हिडिओ: 720p/20 पायऱ्या ~8 मिनिटे, 480p/16 पायऱ्या ~3 मिनिटे 40 s, 720p/6 पायऱ्या + Turbo LoRA ~3 मिनिटे 25 s
- डिफॉल्ट टेक्स्ट-टू-व्हिडिओ; इमेज-टू-व्हिडिओसाठी LoadImage चा bypass काढा. टाइल्ड VAE डिकोडमुळे VRAM वापर कमी
- पुन्हा सुरू करता येणारा मॉडेल डाउनलोड स्क्रिप्ट व खरे मोजलेले वेळ (अंदाज नाही)

## झटपट सुरुवात

मॉडेल डाउनलोड करा: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope वरून ~35 GB, पुन्हा सुरू करता येते).
`workflows/` मधील JSON फाइल `<ComfyUI>/user/default/workflows/` मध्ये कॉपी करा, वेब UI ताजे करा व Workflow → Browse Workflows ने उघडा.
T2I साठी फक्त positive prompt बदला; T2V साठी कॅमेऱ्याची हालचालही लिहा (उदा. 'slow horizontal pan').
इमेज-टू-व्हिडिओसाठी 'image-to-video' गटात LoadImage वर Ctrl+B दाबून bypass काढा व पहिली फ्रेम अपलोड करा.

## सिस्टम आवश्यकता

ComfyUI 0.34.0+, 12 GB VRAM (वेगवान/कमी रिझोल्यूशनसाठी 8 GB पुरेसे), 32 GB RAM शिफारस, ~35 GB डिस्क; Windows किंवा Linux.

## टिपा

- 720p / 20 पायऱ्यांवर सिस्टम RAM, VRAM पेक्षा जास्त ताणतात; RAM कमी असल्यास संपूर्ण मशीन गोठू शकते.
- चालू न झालेली कॉन्फिगरेशन (उदा. 121 फ्रेमस्) चीनी README च्या शेवटी प्रामाणिकपणे नोंदवली आहेत.

## परवाना व श्रेय

[MIT](LICENSE); मॉडेलचे कॉपीराइट संबंधित प्रकाशकांकडे आहे, पहा NOTICE व docs/models.md.

---

संपूर्ण तपशील, स्क्रीनशॉट आणि तांत्रिक माहितीसाठी पहा [संपूर्ण चीनी दस्तऐवज](README.md)

