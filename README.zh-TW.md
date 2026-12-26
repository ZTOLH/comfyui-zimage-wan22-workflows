[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · **繁體中文**

# ComfyUI 工作流套裝 · Z-Image Turbo 文生圖 + Wan2.2 5B 文生影片

在 12GB 視訊記憶體的筆記本上實測跑通的 ComfyUI 工作流合集：2 套文生圖 + 3 套文生影片，全部使用 ComfyUI 核心節點，不依賴任何自定義節點包，下載模型 + 匯入 JSON 即可出圖/出片。

## 核心功能

- 01 Z-Image Turbo 質量版：1024² 出圖 → 潛空間放大 → RealESRGAN 4× → 3072²，實測約 57 秒/張
- 02 Z-Image Turbo 快速版：直出 1024² 試構圖，實測約 24 秒/張
- 03/04/05 Wan2.2 TI2V-5B 影片：720p 20步約8分、480p 16步約3分40秒、720p 6步+Turbo LoRA約3分25秒
- 預設文生影片，取消旁路 LoadImage 即可圖生影片；分塊 VAE 解碼降低視訊記憶體佔用
- 附帶模型下載指令碼（斷點續傳）與實測資料，所有耗時均為本機實測而非估算

## 快速開始

下載模型：`python tools/download_models.py --comfy-dir "D:/ComfyUI"`（約 35 GB，來自 ModelScope，支援斷點續傳）。
把 `workflows/` 中的 JSON 複製到 `<ComfyUI>/user/default/workflows/`，重新整理網頁後在 Workflow → Browse Workflows 中開啟。
文生圖改正向提示詞即可；文生影片除畫面描述外建議寫明運鏡（如「鏡頭緩慢橫移」）。
影片預設文生影片，要圖生影片請按 Ctrl+B 取消「图生视频」分組中 LoadImage 的旁路並上傳首幀圖。

## 系統需求

ComfyUI 0.34.0+、12GB 視訊記憶體（8GB 可跑快速版/低解析度）、推薦 32GB 記憶體、約 35GB 磁碟；Windows / Linux 均可。

## 注意事項

- 720p 20 步時記憶體比視訊記憶體更緊張，記憶體不足可能整機卡死。
- 121 幀等無法跑通的配置在中文完整文件末尾如實標註。

## 授權與致謝

[MIT](LICENSE)；模型版權歸各自發布方，詳見 NOTICE 與 docs/models.md。

---

更多細節、螢幕截圖與完整說明請見 [完整簡體中文文件](README.md)

