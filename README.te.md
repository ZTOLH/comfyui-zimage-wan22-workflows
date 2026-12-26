[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · **తెలుగు** · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI వర్క్‍ఫ్లో సూట్ · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM ల్యాప్‍టాప్‍పై నిజంగా పరీక్షించిన ComfyUI వర్క్‍ఫ్లోల సమాహారం: కేవలం ComfyUI కోర్ నోడ్లతో 2 టెక్స్ట్-టు-ఇమేజ్ + 3 టెక్స్ట్-టు-వీడియో — కస్టమ్ నోడ్ ప్యాక్ లేదు, మోడల్లు డౌన్‍లోడ్ చేసి JSON ఇంపోర్ట్ చేయండి.

## ముఖ్య లక్షణాలు

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², కొలిచిన ~57 s/చిత్రం
- 02 Z-Image Turbo Fast: కూర్పు ముసాయిదాకు నేరుగా 1024², కొలిచిన ~24 s/చిత్రం
- 03/04/05 Wan2.2 TI2V-5B వీడియోలు: 720p/20 స్టెప్స్ ~8 నిమిషాలు, 480p/16 స్టెప్స్ ~3 నిమిషాల 40 s, 720p/6 స్టెప్స్ + Turbo LoRA ~3 నిమిషాల 25 s
- డిఫాల్ట్ టెక్స్ట్-టు-వీడియో; ఇమేజ్-టు-వీడియోకు LoadImage bypass తీసేయండి. టైల్డ్ VAE డీకోడ్ VRAM వాడకం తగ్గిస్తుంది
- పునఃప్రారంభించదగిన మోడల్ డౌన్‍లోడ్ స్క్రిప్ట్, నిజంగా కొలిచిన సమయాలు (అంచనాలు కాదు)

## త్వరిత ప్రారంభం

మోడల్లు డౌన్‍లోడ్ చేయండి: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope నుండి ~35 GB, పునఃప్రారంభించదగినది).
`workflows/` లోని JSON ఫైళ్లను `<ComfyUI>/user/default/workflows/` కు కాపీ చేసి, వెబ్ UI రీఫ్రెష్ చేసి Workflow → Browse Workflows ద్వారా తెరవండి.
T2I కి positive prompt మాత్రమే మార్చండి; T2V కి క్యామెరా కదలిక కూడా వివరించండి (ఉదా. 'slow horizontal pan').
ఇమేజ్-టు-వీడియోకు 'image-to-video' గ్రూప్‍లో LoadImage పై Ctrl+B నొక్కి bypass తీసేసి మొదటి ఫ్రేమ్ అప్‍లోడ్ చేయండి.

## సిస్టమ్ అవసరాలు

ComfyUI 0.34.0+, 12 GB VRAM (వేగవంతమైన/తక్కువ రిజొల్యూషన్‍కు 8 GB కూడా పనిచేస్తుంది), 32 GB RAM సిఫార్సు, ~35 GB డిస్క్; Windows లేదా Linux.

## గమనికలు

- 720p / 20 స్టెప్స్‍లో సిస్టమ్ RAM, VRAM కంటే ఎక్కువ ఒత్తిడిలో ఉంటుంది; RAM సరిపోకపోతే మొత్తం మెషిన్ స్తంభించిపోవచ్చు.
- నడవని కాన్ఫిగరేషన్లు (ఉదా. 121 ఫ్రేమ్‍లు) చైనీస్ README చివర నిజాయితీగా నమోదు చేయబడ్డాయి.

## లైసెన్స్ & కృతజ్ఞతలు

[MIT](LICENSE); మోడల్ కాపీరైట్లు సంబంధిత ప్రచురణకర్తలకు చెందుతాయి, చూడండి NOTICE, docs/models.md.

---

పూర్తి వివరాలు, స్క్రీన్‌షాట్లు మరియు సాంకేతిక గమనికల కోసం చూడండి [పూర్తి చైనీస్ డాక్యుమెంటేషన్](README.md)

