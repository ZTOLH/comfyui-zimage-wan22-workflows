[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · **မြန်မာဘာသာ** · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI အလုပ်စဉ်အစုံ · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM ရှိသော laptop တွင် တကယ့်ကို စမ်းသပ်ပြီးသော ComfyUI အလုပ်စဉ်များ။ ComfyUI အဓိက node များကိုသာ အသုံးပြုထားသော text-to-image ၂ ခုနှင့် text-to-video ၃ ခု — custom node အစုအဝေး မလိုပါ၊ မော်ဒယ်များ ဒေါင်းလိုဒ်ရယူပြီး JSON ကို import လုပ်ရုံသာ။

## အဓိက လုပ်ဆောင်ချက်များ

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072²၊ တိုင်းတာချက် ~57 s/ပုံ
- 02 Z-Image Turbo Fast: ဖွဲ့စည်းပုံ မူကြမ်းအတွက် တိုက်ရိုက် 1024²၊ တိုင်းတာချက် ~24 s/ပုံ
- 03/04/05 Wan2.2 TI2V-5B ဗီဒီယို: 720p/20 အဆင့် ~8 မိနစ်၊ 480p/16 အဆင့် ~3 မိနစ် 40 s၊ 720p/6 အဆင့် + Turbo LoRA ~3 မိနစ် 25 s
- မူရင်းအားဖြင့် text-to-video။ image-to-video သို့ပြောင်းရန် LoadImage ၏ bypass ကို ဖယ်ရှားပါ။ Tiled VAE decoding က VRAM သုံးစွဲမှု လျှော့ချပေးသည်
- ပြန်လည်ဆက်လက်နိုင်သော မော်ဒယ်ဒေါင်းလိုဒ်စာရွက်စာတမ်းနှင့် တကယ့်တိုင်းတာချိန်များ (ခန့်မှန်းချက် မဟုတ်) ပါဝင်သည်

## အမြန်စတင်ရန်

မော်ဒယ်များ ဒေါင်းလိုဒ်ရန်: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope မှ ~35 GB၊ ဆက်လက်နိုင်သည်)။
`workflows/` မှ JSON ဖိုင်များကို `<ComfyUI>/user/default/workflows/` သို့ ကူးပါ၊ ဝက်ဘ် UI ကို ပြန်ဆွဲချပြီး Workflow → Browse Workflows မှတစ်ဆင့် ဖွင့်ပါ။
T2I အတွက် positive prompt ကိုသာ ပြင်ဆင်ပါ။ T2V အတွက် ကင်မရာလှုပ်ရှားမှုကိုပါ ဖော်ပြပါ (ဥပမာ 'slow horizontal pan')။
image-to-video အတွက် 'image-to-video' အုပ်စုထဲရှိ LoadImage ပေါ် Ctrl+B နှိပ်၍ bypass ဖယ်ရှားပြီး ပထမဆုံး frame ကို အပ်လုဒ်လုပ်ပါ။

## စနစ်လိုအပ်ချက်များ

ComfyUI 0.34.0+, 12 GB VRAM (မြန်ဆန်သော/နိမ့်သော ကြည်လင်ပြတ်သားမှုအတွက် 8 GB လည်း အဆင်ပြေ), 32 GB RAM အကြံပြု, ~35 GB ဒစ်နေရာ; Windows သို့မဟုတ် Linux။

## မှတ်ချက်များ

- 720p / 20 အဆင့်တွင် စနစ် RAM က VRAM ထက် ပိုကျပ်တည်းသည်။ RAM မလုံလောက်ပါက စက်တစ်ခုလုံး အေးခဲသွားနိုင်သည်။
- မလည်ပတ်နိုင်ခဲ့သော ဖွဲ့စည်းမှုများ (ဥပမာ 121 frames) ကို တရုတ်လို README ၏ အဆုံးတွင် ရိုးသားစွာ မှတ်တမ်းတင်ထားသည်။

## လိုင်စင်နှင့် ကျေးဇူးတင်စကား

[MIT](LICENSE)။ မော်ဒယ်များ၏ မူပိုင်ခွင့်သည် သက်ဆိုင်ရာ ထုတ်ဝေသူများပိုင်ဖြစ်သည်။ NOTICE နှင့် docs/models.md ကို ကြည့်ပါ။

---

အသေးစိတ်၊ ဖန်သားပြင်ဓာတ်ပုံနှင့် နည်းပညာမှတ်ချက်များအတွက် ကြည့်ပါ [အပြည့်အစုံ တရုတ်စာရွက်စာတမ်း](README.md)

