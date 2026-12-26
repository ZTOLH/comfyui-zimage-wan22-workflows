[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · **ភាសាខ្មែរ** · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ឈុតលំហូរការងារ ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

បណ្ដុំលំហូរការងារ ComfyUI ដែលបានសាកល្បងពិតប្រាកដលើកុំព្យូទ័រយួរដៃ VRAM 12 GB៖ text-to-image ២ និង text-to-video ៣ ដោយប្រើតែ node ស្នូលរបស់ ComfyUI — គ្មានកញ្ចប់ node ផ្ទាល់ខ្លួន គ្រាន់តែទាញយកម៉ូដែល ហើយនាំចូល JSON។

## មុខងារសំខាន់ៗ

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072² វាស់បាន ~57 s/រូបភាព
- 02 Z-Image Turbo Fast: ផ្ទាល់ 1024² សម្រាប់គំនូសព្រាង ~24 s/រូបភាពដែលបានវាស់
- 03/04/05 វីដេអូ Wan2.2 TI2V-5B: 720p/20 ជំហាន ~8 នាទី, 480p/16 ជំហាន ~3 នាទី 40 s, 720p/6 ជំហាន + Turbo LoRA ~3 នាទី 25 s
- លំនាំដើមជា text-to-video; ដោះ bypass លើ LoadImage ដើម្បីប្ដូរទៅ image-to-video។ ការឌិកូដ VAE ជាក្រឡាជួយកាត់បន្ថយការប្រើ VRAM
- មានស្គ្រីបទាញយកម៉ូដែលដែលអាចបន្តបាន និងពេលវេលាវាស់ជាក់ស្ដែង (មិនមែនការប៉ាន់ស្មាន)

## ចាប់ផ្តើមរហ័ស

ទាញយកម៉ូដែល: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ពី ModelScope អាចបន្តបាន)។
ចម្លងឯកសារ JSON ពី `workflows/` ទៅ `<ComfyUI>/user/default/workflows/` ផ្ទុក UI ឡើងវិញ ហើយបើកតាម Workflow → Browse Workflows។
សម្រាប់ T2I គ្រាន់តែកែ prompt វិជ្ជមាន។ សម្រាប់ T2V សូមរៀបរាប់ចលនាកាមេរ៉ាផងដែរ (ឧ. 'slow horizontal pan')។
សម្រាប់ image-to-video ចុច Ctrl+B លើ LoadImage ក្នុងក្រុម 'image-to-video' ដើម្បីដោះ bypass ហើយផ្ទុកហ្វ្រេមដំបូង។

## តម្រូវការប្រព័ន្ធ

ComfyUI 0.34.0+, VRAM 12 GB (8 GB គ្រប់គ្រាន់សម្រាប់មុខងារលឿន/គុណភាពទាប), RAM 32 GB ណែនាំ, ឌីស ~35 GB; Windows ឬ Linux។

## កំណត់ចំណាំ

- នៅ 720p / 20 ជំហាន RAM ប្រព័ន្ធតឹងជាង VRAM។ RAM មិនគ្រប់គ្រាន់អាចធ្វើឱ្យម៉ាស៊ីនទាំងមូលគាំងបាន។
- ការកំណត់ដែលមិនដំណើរការ (ឧ. 121 ហ្វ្រេម) ត្រូវបានកត់ត្រាដោយស្មោះត្រង់នៅចុង README ភាសាចិន។

## អាជ្ញាប័ណ្ណ និងការទទួលស្គាល់

[MIT](LICENSE)។ សិទ្ធិអ្នកនិពន្ធម៉ូដែលជារបស់អ្នកចេញផ្សាយនីមួយៗ សូមមើល NOTICE និង docs/models.md។

---

សម្រាប់ព័ត៌មានលម្អិត រូបភាពអេក្រង់ និងកំណត់ចំណាំបច្ចេកទេស សូមមើល [ឯកសារភាសាចិនពេញលេញ](README.md)

