[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · **吳語** · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI 工作流合集 · Z-Image Turbo T2I + Wan2.2 5B T2V

勒 12 GB 显存笔记本上实测试过个 ComfyUI 工作流：只用 ComfyUI 核心节点做个 2 个文生图 + 3 个文生视频——勿要装自定义节点包，下好模型再导入 JSON 就好。

## 主要特點

- 01 Z-Image Turbo Quality：1024² → latent 1.5× → 重采样 → RealESRGAN 4× → 3072²，实测约 57 秒／张
- 02 Z-Image Turbo Fast：直接 1024² 打构图草稿，实测约 24 秒／张
- 03/04/05 Wan2.2 TI2V-5B 视频：720p/20 步约 8 分钟、480p/16 步约 3 分 40 秒、720p/6 步 + Turbo LoRA 约 3 分 25 秒
- 默认文生视频；要图生视频就拿 LoadImage 个 bypass 取消脱。分块 VAE 解码省显存
- 带可续传个模型下载脚本搭真实实测辰光（勿是估公尺）

## 快點開始

下模型：`python tools/download_models.py --comfy-dir "D:/ComfyUI"`（从 ModelScope 下约 35 GB，可续传）。
拿 `workflows/` 里个 JSON 拷到 `<ComfyUI>/user/default/workflows/`，刷新网页界面，从 Workflow → Browse Workflows 打开。
T2I 只要改 positive prompt；T2V 还要写镜头运动（比如 'slow horizontal pan'）。
图生视频：勒 'image-to-video' 组个 LoadImage 上揿 Ctrl+B 取消 bypass，再传第一帧。

## 系統要求

ComfyUI 0.34.0+、12 GB 显存（快档／低分辨率 8 GB 也跑得动）、建议 32 GB 内存、约 35 GB 硬盘；Windows 或 Linux。

## 當心點

- 720p / 20 步辰光系统内存比显存更吃紧；内存勿够会得整部机器卡死。
- 跑勿出个配置（比如 121 帧）已老实记勒中文 README 末尾。

## 授權搭致謝

[MIT](LICENSE)；模型版权归各自发行方，看 NOTICE 搭 docs/models.md。

---

再詳細點、截圖搭技術說明，請看 [完整個中文文檔](README.md)

