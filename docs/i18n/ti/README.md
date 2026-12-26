[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ናይ ComfyUI ናይ ስራሕ ፍሰታት ስብስብ ኣብ 12 ጊባ VRAM ላፕቶፕ ተተኺሉ፡ 2 ካብ ጽሑፍ ናብ ምስሊ + 3 ካብ ጽሑፍ ናብ ቪድዮ ዝሰርሑ ፍሰታት ኮምፊዩይ ዋና መርበብ ጥራይ ተጠቒሞም ⁇ ዝኾነ ብጁ መርበብ ፓኬጅ የብሎምን፡ ነቲ ሞዴላት ብምውሳድን JSON ንምንጋር ጥራሕ እዩ።

## ባህርያት

- 01 Z-Image Turbo Quality: 10242 → latente 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image
- 02 Z-Image Turbo Fast: ቀጥታ 10242 ንቀነስቲ ጽሕፈት፡ ~ 24 s/image ይቐርብ
- 03/04/05 Wan2.2 TI2V-5B ቪድዮታት: 720p/20 ስጉምቲ ~8 ደቒቕ, 480p/16 ስጉምቲ~3 ደቒቕ 40 ሰከንድ, 720p/6 ስጉምቲ + ቱርቦ ሎራ ~3 ደቂቕ 25 ሰከንድ
- ብደረት ካብ ጽሑፍ ናብ ቪድዮ; LoadImage ንከይሓልፍ ናብ ምስሊ ናብ ቪድዮን ንምስጋር
- ዳግም ክግበር ዝኽእል ሞዴል ናይ ምውሳድ ስክሪፕትን ሓቀኛታት ዝተመዝገቡ ግዜታትን (ግምጋማት ኣይኮነን) ይካተቱ

## ቀልጢፍካ ምጅማር

ናይ ምውሳድ ሞዴላት: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ካብ ModelScope፣ ዳግም ክጅመር ይኽእል)
JSON ፋይላት ካብ `workflows/` ናብ `<ComfyUI>/user/default/workflows/` ኮፒ ብምግባር፡ ነቲ ናይ ዌብ ኢዩይ ዘሐድስ እሞ ብ Workflow → Browse Workflows ኣቢልካ ክኽፈት።
ን T2I ጥራይ ነቲ ኣወንታዊ ጠውቑር ኣርትዑ፣ ንT2V ውን ምንቅስቓስ ካሜራ (ምሳሌ "ኣዝዩ ርሑቕ ፓን") ግለጽ።
ምስሊ ናብ ቪድዮ ንምግባር፡ ነቲ ናይ ምስሊ ናብ ቪዲዮ ምድብ ኣብ 'LoadImage' ክተለጥፎን ቀዳማይ ስእሊ ክትለዓልን Ctrl+B ንጸቕጢ።

## ብቕዓታት

ComfyUI 0.34.0+፣ 12 GB VRAM (8 GB ንፈጣን/ዝሑት ፍታሕ ይሰርሕ) ፣ 32 GB RAM ይመኽረና፡ ~35 GB ዲስክ፤ Windows ወይ Linux።

## ትሕዝቶ

- ኣብ 720p / 20 ደረጃ ስርዓት ራም ካብ VRAM ንላዕሊ ጸቢብ እዩ፤ እኹል ራም ምሉእ ማሽን ክዓርፍ ይኽእል እዩ።
- እቲ ዘይተፈፀመ ውህደታት (ምሳሌ 121 ክፋላት) ኣብ መወዳእታ ናይ ቻይና README ብጽኑዕ ይዝከር።

## ፍቃድ & ክሬዲት

[MIT](../../../LICENSE); ናይ ሞዴል ቅዳሕ መሰል ንተወሳኺ ኣታሓፋይቶም ዝምልከት እዩ፡ NOTICEን DOC/models.md ርአ።

---

ንዝያዳ ዝርዝር ሓበሬታ፡ ስክሪን ምስረታትን ምሉእ ሰነድን፡ ኣብ [ምሉእ ቀሊል ቻይንኛ README](../../../README.md)

