[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ኣብ ናይ 12 ጊባ VRAM ላፕቶፕ ዝተፈተኑ ናይ ComfyUI መስርሕታት: 2 ካብ ጽሑፍ ናብ ስእሊ + 3 ካብ ጽሑፍ ናብ ቪድዮ መስርሕታት ኮምፊዩይ ኮር ኖዶች ጥራይ ብምጥቃም ⁇ ብግልጺ ዝተዳለወ ኖድ ፓክ የሎን፡ ሞዴላት ዳውንሎድ ግበርን JSON ኣታዊ ግበርን።

## ባህርያት

- 01 Z-Image Turbo Quality: 10242 → ስዉር 1.5× → ዳግመ-ምሳሌ → RealESRGAN 4× → 30722, ~57 ሰ/ምስሊ ዝተለካ
- 02 Z-Image Turbo Fast: ቀጥታ 10242 ንናይ ኣቀማምጣ ድራፊታት፡ ~ 24 ሰከንድ/ምስሊ ዝተለካ
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video ብዲፎልት; unbypass LoadImage ናብ ምስሊ-ናብ-ቪድዮ ንምስግጋር። ናይ ቲል VAE ዲኮዲንግ ን VRAM ምጥቃም የዳኽሞ
- ናይ ሞዴል ዳህሳስ ስክሪፕትን ሓቀኛ ዝተመዝገበ ግዜን የጠቓልል (ገምጋም ኣይኮነን)

## ቀልጢፍካ ምጅማር

ሞዴላት ዳውንሎድ: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 ጊባ ካብ ModelScope, ክምለስ ዝኽእል) ።
ናይ JSON ፋይላት ካብ `workflows/` ናብ `<ComfyUI>/user/default/workflows/` ቅዳሕ ግበር፡ ነቲ ዌብ UI ኣሐድሶ ከምኡ'ውን ብ Workflow → Browse Workflows ኣቢልካ ክፈቶ።
ን T2I ነቲ ኣወንታዊ ምልክት ጥራይ ቀይርዎ፣ ን T2V ውን ምንቅስቓስ ካሜራ ግለጽ (ንኣብነት 'slow horizontal pan') ።
ምስሊ ናብ ቪድዮ ንምቕያር፡ ኣብ 'ምስሊ ናብ ቪዲዮ' እትብል ጉጅለ Ctrl+B ብምጽዋር ነቲ ናይ መጀመርታ ክፋል ሰሪሕካ ክትመልሶ ትኽእል ኢኻ።

## ብቕዓታት

ComfyUI 0.34.0+, 12 ጊባ VRAM (8 ጊባ ንቐልጢፍ/ዝሑል-መፍትሒ ይሰርሕ), 32 ጊባ ራም ይመከር, ~35 ጊባ ድስክ; ዊንዶውስ ወይ ሊኑክስ።

## ትሕዝቶ

- ኣብ 720p / 20 ስታፕስ ሲስተም ራም ካብ ቪአርኤም ንላዕሊ እዩ፤ እኹል ራም ዘይምህላዉ ድማ ንሙሉእ ማሽን ክዓግቶ ይኽእል።
- እቲ ክሰርሕ ዘይክኣለ ኣሰራርሓ (ንኣብነት 121 ፍሬም) ኣብ መወዳእታ ናይ ቻይና README ብጽኑዕ ዝተጻሕፈ እዩ።

## ፍቃድ & ክሬዲት

[MIT](../../../LICENSE); ናይ ሞዴል መሰላት ናይቶም ዝምልከቶም ኣሳታፍቲ እዮም፡ NOTICEን docs/models.mdን ተመልከት።

---

ንዝያዳ ዝርዝር ሓበሬታ፡ ስክሪን ምስረታትን ምሉእ ሰነድን፡ ኣብ [ምሉእ ቀሊል ቻይንኛ README](../../../README.md)

