[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Jëfandikoo na ay jëfekaay yuy jëfandikoo ComfyUI, te ñu seetlu ko ci ab laptop bu VRAM 12 GB: 2 jëfekaay yi ñuy jëfandikoo téere ngir soppi foto + 3 jëfekaay yii di jëfandikoo tekki ngir soppi video, di jëfandikook rekk ay jëfekaayi jëfekaay bu ComfyUI ⁇ amul benn jëfekaay gu ñu soppi, dalal rekk ay misaal ak dugal JSON bi.

## Xët yi ci wàll gi

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 ngir ay draft yuy jëfandikoo, ~24 s/image muñ
- 03/04/05 Wan2.2 TI2V-5B: 720p/20 step ~8 min, 480p/16 step ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Tekstu-lu-video ci defaut; bañ a jàll LoadImage ngir soppi ko ci foto-lu-vide.
- Dafa bokk ci ay coppite yu ñu mën a dajale, ak ay jamono yu wóor (du xalaat)

## Jëfandikukat bu mucc

Jëfandikukat:`python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ci ModelScope, mën nañ ko soppi).
Copileel JSON ci `workflows/`, def ko ci `<ComfyUI>/user/default/workflows/`, refresh UI web bi te ubbi ko ci Workflow → Browse Workflows.
Ci T2I, soloo rekk ay waxtaan yu am solo; ci T2V, boole kook bayil doxalinug kamera (ni "pan horizontal bu gaaw").
Ngir soppi foto ci video, tëj Ctrl+B ci LoadImage ci grup "image-to-video" ngir bàyyi ko te nga upload benn frame bu jëkk.

## Yëfandikukat yi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB daal ngir mucc yu gaaw/yu néew), 32 GB RAM ñu ngi koy dénk, ~35 GB disk; Windows walla Linux.

## Xët yi ci wàll gi

- Ci 720p / 20i tànk, RAM bi gën a dëgër ci VRAM; RAM bu néew mën na tëj màkkaan wi mépp.
- Jëfandikoo yi mujjul a dox (ni ko 121 xët) ñu ngi ci dëppoo ak li ñu bind ci mujug README bu Siin bi.

## Lisans ak cox-cox

[MIT]{\ LICENSE}); ay coppite yu misaal yi ci seen téere, xool ATTENTION ak docs/models.md.

---

Ci yeneen xët, foto yi ak wàll gi, xool [Kàddu ci Chinéen wu bare](../../../README.md)

