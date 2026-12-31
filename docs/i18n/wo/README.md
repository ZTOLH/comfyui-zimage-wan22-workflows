[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Jëfandikoo na ay jëfekaay yu ComfyUI yu ñu seetlu ci ab laptop bu VRAM 12 GB: 2 jëfekaay yi ñuy wax text-to-image + 3 jëfekaay yii ñuy wax text to video di jëfandikoo lu dul nodus yu am solo ci ComfyUI ⁇ amul benn pakket bu ñu soppi, dalal rekk modil yi te dugal JSON bi.

## Xët yi ci wàll gi

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 ci drafts yi, ~24 s/image bu ñu natt
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Téere-si-wideo ci defaut; bañ a jàll LoadImage ngir soppi ko ci foto-si-wit.
- Dafa bokk ay coppite yu ñu mën a delloo ci modil yi ak ay jamono yu wóor (du xalaat)

## Jëfandikukat bu mucc

Jëfandikukat:`python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ci ModelScope, mën nañ ko soppi).
Coppiteel JSON ci `workflows/` ci `<ComfyUI>/user/default/workflows/`, rafetal UI web bi te ubbi ko ci Workflow → Browse Workflows.
Ci T2I rekk, defaral ko; ci T2V itam, xamal doxalinug kamera bi (ci misaal "pan horizontal bu gaaw").
Ngir soppi xët ci video, tëj Ctrl+B ci LoadImage ci mbooleem 'image-to-video' ngir bàyyi ko te upload benn frame bu jëkk bi.

## Yëfandikukat yi

ComfyUI 0.34.0+, 12 GB VRAM (8 GB dafay jëfandikoo ci yu gaaw / yu néew-gànnaar), 32 GB RAM ñu ngi koy dénk, ~35 GB disk; Windows walla Linux.

## Xët yi ci wàll gi

- Ci 720p / 20 yoon, RAM bi gën a dëgër ci VRAM; RAM bu néew mën na xëy màkkaan gépp.
- Jëfandikoo yi mucc a jëfandikoo (121 xët) ñu ngi ko wone ci mujug README bu Siin bi.

## Lisans ak cox-cox

[MIT](../../../LICENSE); model copyright yi bokk na ci seen ñi koy bind, xool-leen NOTICE ak docs/models.md.

---

Ci yeneen xët, foto yi ak wàll gi, xool [Kàddu ci Chinéen wu bare](../../../README.md)

