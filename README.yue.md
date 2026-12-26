[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · **粵語** · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI 工作流合集 · Z-Image Turbo T2I + Wan2.2 5B T2V

喺 12 GB 顯存手提電腦實測過嘅 ComfyUI 工作流：只用 ComfyUI 核心節點整出 2 個文生圖 + 3 個文生影片——唔使裝是自訂節點包， 下载模型再匯入 JSON 就得。

## 主要特色

- 01 Z-Image Turbo Quality：1024² → latent 1.5× → 重採樣 → RealESRGAN 4× → 3072²，實測約 57 s/張
- 02 Z-Image Turbo Fast：直接 1024² 起草圖構圖，實測約 24 s/張
- 03/04/05 Wan2.2 TI2V-5B 影片：720p/20 步約 8 分鐘、480p/16 步約 3 分 40 s、720p/6 步 + Turbo LoRA 約 3 分 25 s
- 預設文生影片；要圖生影片就取消 LoadImage 嘅 bypass。分塊 VAE 解碼可減顯存用量
- 包埋可續傳模型下載腳本同真實實測時間（唔係估計）

## 快速開始

下載模型：`python tools/download_models.py --comfy-dir "D:/ComfyUI"`（由 ModelScope 落約 35 GB，可續傳）。
將 `workflows/` 入面嘅 JSON 複製去 `<ComfyUI>/user/default/workflows/`，刷新網頁介面，經 Workflow → Browse Workflows 打開。
T2I 只改 positive prompt；T2V 仲要描述鏡頭運動（例如 'slow horizontal pan'）。
圖生影片：喺 'image-to-video' 組嘅 LoadImage 撳 Ctrl+B 取消 bypass，再上載首幀。

## 系統要求

ComfyUI 0.34.0+、12 GB 顯存（快檔／低解析度 8 GB 都得）、建議 32 GB 記憶體、約 35 GB 磁碟；Windows 或 Linux。

## 注意事項

- 720p / 20 步時系統記憶體比顯存更繃緊；記憶體唔夠會成部機死機。
- 跑唔到嘅設定（例如 121 幀）已如實記喺中文 README 最後。

## 授權同致謝

[MIT](LICENSE)；模型版權屬各自發行方，見 NOTICE 同 docs/models.md。

---

更多詳情、截圖同技術說明，請睇 [完整中文文件](README.md)

