[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · **日本語** · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# ComfyUI ワークフロー集 · Z-Image Turbo 文生図 + Wan2.2 5B 文生動画

12GB VRAM ノートPCで実測動作を確認した ComfyUI ワークフロー集です。文生図2種 + 文生動画3種で、ComfyUI コアノードのみを使用するためカスタムノード不要、モデルを入れて JSON を読み込むだけです。

## 主な機能

- 01 Z-Image Turbo 品質版: 1024² → 潜在空間拡大 → RealESRGAN 4× → 3072²、実測約57秒/枚
- 02 Z-Image Turbo 高速版: 1024² 直出し、構図確認用に約24秒/枚
- 03/04/05 Wan2.2 TI2V-5B 動画: 720p/20ステップ約8分、480p/16ステップ約3分40秒、720p/6ステップ+Turbo LoRA約3分25秒
- 既定は文生動画、LoadImage のバイパスを解除すれば画像→動画へ切替可能。タイル VAE デコードで VRAM を抑制
- レジューム対応のモデルダウンロードスクリプトと実測データを収録(推定値ではない)

## クイックスタート

モデル取得: `python tools/download_models.py --comfy-dir "D:/ComfyUI"`(約35 GB、ModelScope、途中再開対応)。
`workflows/` の JSON を `<ComfyUI>/user/default/workflows/` にコピーし、Web UI を更新して Workflow → Browse Workflows から開きます。
文生図はポジティブプロンプトを編集、文生動画は映像説明に加えカメラワーク(例: 「ゆっくり横にパン」)を記述します。
画像→動画は「图生视频」グループの LoadImage を Ctrl+B でバイパス解除し、先頭フレームをアップロードします。

## 動作環境

ComfyUI 0.34.0+、VRAM 12GB(8GBは高速/低解像度可)、RAM 32GB推奨、ディスク約35GB; Windows / Linux。

## 注意事項

- 720p/20ステップではシステム RAM が VRAM より迫らしく、不足するとマシン全体がフリーズする可能性があります。
- 121フレームなど動作確認できなかった設定は中国語の完全版 README 末尾に正直に記載しています。

## ライセンス・クレジット

[MIT](LICENSE); モデルの著作権は各公開元に帰属します。NOTICE および docs/models.md 参照。

---

詳細・スクリーンショット・技術情報は [完全な中国語ドキュメント](README.md)
