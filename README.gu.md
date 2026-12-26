[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · **ગુજરાતી** · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI વર્કફ્લો સ્યુટ · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM લેપટોપ પર ખરેખર ચકાસાયેલા ComfyUI વર્કફ્લોનો સંગ્રહ: ફક્ત ComfyUI કોર નોડ્સથી 2 ટેક્સ્ટ-ટુ-ઇમેજ + 3 ટેક્સ્ટ-ટુ-વિડિયો — કોઈ કસ્ટમ નોડ પેક નથી, ફક્ત મોડેલ ડાઉનલોડ કરી JSON આયાત કરો.

## મુખ્ય સુવિધાઓ

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², માપેલ ~57 s/ચિત્ર
- 02 Z-Image Turbo Fast: રચના ડ્રાફ્ટ માટે સીધું 1024², માપેલ ~24 s/ચિત્ર
- 03/04/05 Wan2.2 TI2V-5B વિડિયો: 720p/20 પગલાં ~8 મિનિટ, 480p/16 પગલાં ~3 મિનિટ 40 s, 720p/6 પગલાં + Turbo LoRA ~3 મિનિટ 25 s
- ડિફોલ્ટ ટેક્સ્ટ-ટુ-વિડિયો; ઇમેજ-ટુ-વિડિયો માટે LoadImage નો bypass દૂર કરો. ટાઇલ્ડ VAE ડિકોડ VRAM વપરાશ ઘટાડે છે
- ફરી શરૂ કરી શકાતી મોડેલ ડાઉનલોડ સ્ક્રિપ્ટ અને વાસ્તવિક માપેલા સમય (અંદાજ નહીં)

## ઝડપી શરૂઆત

મોડેલ ડાઉનલોડ કરો: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope થી ~35 GB, ફરી શરૂ કરી શકાય).
`workflows/` ની JSON ફાઈલો `<ComfyUI>/user/default/workflows/` માં કૉપિ કરો, વેબ UI રિફ્રેશ કરો અને Workflow → Browse Workflows થી ખોલો.
T2I માટે ફક્ત positive prompt બદલો; T2V માટે કેમેરા ગતિ પણ વર્ણવો (દા.ત. 'slow horizontal pan').
ઇમેજ-ટુ-વિડિયો માટે 'image-to-video' જૂથમાં LoadImage પર Ctrl+B દબાવી bypass દૂર કરો અને પ્રથમ ફ્રેમ અપલોડ કરો.

## સિસ્ટમ આવશ્યકતાઓ

ComfyUI 0.34.0+, 12 GB VRAM (ઝડપી/ઓછી રિઝોલ્યુશન માટે 8 GB પણ ચાલે), 32 GB RAM ભલામણ, ~35 GB ડિસ્ક; Windows અથવા Linux.

## નોંધો

- 720p / 20 પગલાંએ સિસ્ટમ RAM, VRAM કરતાં વધુ ટાઇટ હોય છે; RAM ઓછી હોય તો આખું મશીન ફ્રીઝ થઈ શકે.
- ચાલી ન શકેલી ગોઠવણીઓ (દા.ત. 121 ફ્રેમ) ચીની README ના અંતે પ્રામાણિકપણે નોંધેલી છે.

## લાઇસન્સ અને ક્રેડિટ

[MIT](LICENSE); મોડેલ કૉપિરાઇટ તે તેના પ્રકાશકોને છે, જુઓ NOTICE અને docs/models.md.

---

સંપૂર્ણ વિગતો, સ્ક્રીનશોટ અને તકનીકી ટિપ્પણીઓ માટે જુઓ [સંપૂર્ણ ચીની દસ્તાવેજીકરણ](README.md)

