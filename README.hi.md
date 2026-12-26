[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · **हिन्दी** · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI工作流 सुइट · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM लैपटॉप पर वास्तव में परीक्षित ComfyUI वर्कफ़्लो का संग्रह: केवल ComfyUI कोर नोड्स से 2 टेक्स्ट-टू-इमेज + 3 टेक्स्ट-टू-वीडियो वर्कफ़्लो — कोई कस्टम नोड पैक नहीं, बस मॉडल डाउनलोड करें और JSON आयात करें।

## मुख्य विशेषताएँ

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², मापा गया ~57 s/चित्र
- 02 Z-Image Turbo Fast: रचना ड्राफ़्ट के लिए सीधा 1024², मापा गया ~24 s/चित्र
- 03/04/05 Wan2.2 TI2V-5B वीडियो: 720p/20 steps ~8 मिनट, 480p/16 steps ~3 मिनट 40 s, 720p/6 steps + Turbo LoRA ~3 मिनट 25 s
- डिफ़ॉल्ट टेक्स्ट-टू-वीडियो; इमेज-टू-वीडियो के लिए LoadImage का bypass हटाएँ। टाइल्ड VAE डिकोड से VRAM कम लगता है
- पुनः प्रारंभ करने योग्य मॉडल डाउनलोड स्क्रिप्ट और वास्तविक मापे गए समय (अनुमान नहीं)

## त्वरित आरंभ

मॉडल डाउनलोड करें: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope से ~35 GB, पुनः प्रारंभ योग्य)।
`workflows/` से JSON फ़ाइलें `<ComfyUI>/user/default/workflows/` में कॉपी करें, वेब UI रिफ़्रेश करें और Workflow → Browse Workflows से खोलें।
T2I के लिए केवल positive prompt बदलें; T2V के लिए कैमरा गति भी लिखें (जैसे 'slow horizontal pan')।
इमेज-टू-वीडियो के लिए 'image-to-video' समूह में LoadImage पर Ctrl+B दबाकर bypass हटाएँ और पहली फ़्रेम अपलोड करें।

## सिस्टम आवश्यकताएँ

ComfyUI 0.34.0+, 12 GB VRAM (फ़ास्ट/लो-रिज़ॉल्यूशन के लिए 8 GB भी चलता है), 32 GB RAM अनुशंसित, ~35 GB डिस्क; Windows या Linux।

## नोट्स

- 720p / 20 steps पर सिस्टम RAM, VRAM से अधिक तंग पड़ती है; RAM कम होने पर पूरा कंप्यूटर फ़्रीज़ हो सकता है।
- जो कॉन्फ़िगरेशन चलने में विफल रहे (जैसे 121 फ़्रेम) उन्हें चीनी README के अंत में ईमानदारी से दर्ज किया गया है।

## लाइसेंस और श्रेय

[MIT](LICENSE); मॉडल कॉपीराइट उन-उन प्रकाशकों के पास है, देखें NOTICE और docs/models.md।

---

पूर्ण विवरण, स्क्रीनशॉट और तकनीकी जानकारी के लिए देखें [पूर्ण चीनी दस्तावेज़](README.md)

