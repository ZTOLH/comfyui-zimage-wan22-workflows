[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · **മലയാളം** · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI വർക്ക്ഫ്ലോ സൂട്ട് · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM ലാപ്ടോപ്പിൽ യഥാർത്ഥത്തിൽ പരീക്ഷിച്ച ComfyUI വർക്ക്ഫ്ലോകൾ: ComfyUI കോർ നോഡുകൾ മാത്രം ഉപയോഗിച്ചുള്ള 2 text-to-image + 3 text-to-video — കസ്റ്റം നോഡ് പാക്കുകളില്ല, മോഡലുകൾ ഡൗൺലോഡ് ചെയ്ത് JSON ഇംപോർട്ട് ചെയ്താൽ മതി.

## പ്രധാന സവിശേഷതകൾ

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², അളന്നത് ~57 s/ചിത്രം
- 02 Z-Image Turbo Fast: രചനാ ഡ്രാഫ്റ്റുകൾക്ക് നേരിട്ട് 1024², അളന്നത് ~24 s/ചിത്രം
- 03/04/05 Wan2.2 TI2V-5B വീഡിയോകൾ: 720p/20 ഘട്ടം ~8 മിനിറ്റ്, 480p/16 ഘട്ടം ~3 മിനിറ്റ് 40 s, 720p/6 ഘട്ടം + Turbo LoRA ~3 മിനിറ്റ് 25 s
- ഡിഫോൾട്ട് text-to-video; image-to-video-യ്ക്ക് LoadImage-ന്റെ bypass നീക്കുക. ടൈൽഡ് VAE ഡീകോഡിംഗ് VRAM ഉപയോഗം കുറയ്ക്കുന്നു
- പുനരാരംഭിക്കാവുന്ന മോഡൽ ഡൗൺലോഡ് സ്ക്രിപ്റ്റും യഥാർത്ഥ അളന്ന സമയങ്ങളും (ഏകദേശ കണക്കല്ല) ഉൾപ്പെടുന്നു

## വേഗത്തിലുള്ള തുടക്കം

മോഡലുകൾ ഡൗൺലോഡ് ചെയ്യുക: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope-ൽ നിന്ന് ~35 GB, പുനരാരംഭിക്കാവുന്നത്).
`workflows/`-ൽ നിന്നുള്ള JSON ഫയലുകൾ `<ComfyUI>/user/default/workflows/`-ലേക്ക് കോപ്പി ചെയ്ത് വെബ് UI പുതുക്കി Workflow → Browse Workflows വഴി തുറക്കുക.
T2I-ക്ക് പോസിറ്റ് പ്രോംപ്റ്റ് മാത്രം എഡിറ്റ് ചെയ്താൽ മതി; T2V-ക്ക് ക്യാമറ ചലനവും വിവരിക്കുക (ഉദാ. 'slow horizontal pan').
image-to-video-ക്ക് 'image-to-video' ഗ്രൂപ്പിലെ LoadImage-ൽ Ctrl+B അമർത്തി bypass നീക്കി ആദ്യ ഫ്രെയിം അപ്‌ലോഡ് ചെയ്യുക.

## സിസ്റ്റം ആവശ്യകതകൾ

ComfyUI 0.34.0+, 12 GB VRAM (വേഗമേറിയ/കുറഞ്ഞ റെസല്യൂഷൻ മോഡുകൾക്ക് 8 GB മതി), 32 GB RAM ശുപാർശ, ~35 GB ഡിസ്ക്; Windows അല്ലെങ്കിൽ Linux.

## കുറിപ്പുകൾ

- 720p / 20 ഘട്ടത്തിൽ സിസ്റ്റം RAM VRAM-നേക്കാൾ ഇറുകിയതാണ്; RAM കുറവാണെങ്കിൽ മുഴുവൻ മെഷീൻ ഫ്രീസ് ആകാം.
- പ്രവർത്തിപ്പിക്കാനാകാത്ത ക്രമീകരണങ്ങൾ (ഉദാ. 121 ഫ്രെയിമുകൾ) ചൈനീസ് README-യുടെ അവസാനം സത്യസന്ധമായി രേഖപ്പെടുത്തിയിട്ടുണ്ട്.

## ലൈസൻസും അംഗീകാരവും

[MIT](LICENSE); മോഡലുകളുടെ പകർപ്പവകാശം യഥാക്രമം പ്രസാധകർക്കാണ്, NOTICE, docs/models.md കാണുക.

---

പൂർണ്ണ വിവരങ്ങൾ, സ്ക്രീൻഷോട്ടുകൾ, സാങ്കേതിക കുറിപ്പുകൾ എന്നിവയ്ക്കായി കാണുക [പൂർണ്ണ ചൈനീസ് ഡോക്യുമെന്റേഷൻ](README.md)

