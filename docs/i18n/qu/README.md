[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI llankaymanta paktapak 12 GB VRAM laptoppi riksichirka: 2 text-to-image + 3 text-to -video llankaykunata ComfyUI core nodepash paktachikunapi mana paktachishpami, allinkunata kushkachishpa JSON llankayta apashpa.

## Imaynatan

- 01 Z-Image Turbo Qawas: 10242 → latente 1.5× → kutimuymanta wakichikuy → RealESRGAN 4× → 30722, ~57 s/imagen
- 02 Z-Image Turbo Fast: 10242 direct for composition drafts, ~24 s/image
- Wan2.2 TI2V-5B videokuna: 720p/20 step ~ 8 min, 480p/16 step ~ 3 min 40 s, 720p/6 step + Turbo LoRA ~ 3 min 25 s
- Text-to-video nisqamanta; LoadImage nisqamanta saqerpay, videoman qhaway. VAE decodificaciónqa VRAM nisqawan atipan
- Rurana antacha Yapasqa: cf.

## Imaynatataq qallariy

Download model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ModelScope nisqa, kutimuy atisqa).
JSON fichasmanta `workflows/`-manta `<ComfyUI>/user/default/workflows/`-man copiakuy, ukhupaq UI-ta ch'iñichiy, Workflow → Browse Workflows nisqawan kichariy.
T2I nisqapiqa, allin yuyaymanata qhaway; T2V nisqapiqa kamera ruwakunantapis willay (chhaynaqa "llapallan horisontal pan").
Imagen-a-video nisqapiqa, 'Imagen-a a video' nisqa grupupi, LoadImage nisqapi Ctrl+B nisqata t'ikunaykipaq.

## Imaynanchus

ComfyUI 0.34.0+, 12 GB VRAM (8 GB rapha/ pisi-p'anchaypaqmi llamk'akun), 32 GB RAM, ~ 35 GB disk; Windows o Linux.

## Qelqasqa

- 720p / 20 step sistema RAMqa VRAMmanta aswan ch'inchan; mana chaylla RAMqa tukuy makinata q'alachinanpaq.
- Chaypaqqa, chaymantaqa, chaymanjina kay qhelqasqa qillqakunaqa, "REDME" nisqa qillqasqanpi rikurirun.

## Licenciakuna & Creditos

[MIT](../../../LICENSE); modeloqa autoripis kanku chay publicacionkunaq, qhaway NOTICE, doc/models.md.

---

Juk kutipi willakuyta, ekranokunata hinaspa tukuy documentakunataqa [Qhichwa simita qhelqaspa ñawiriy](../../../README.md)

