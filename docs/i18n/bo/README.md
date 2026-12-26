[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI སྒྲིག་འཇུག་གི་ཐུན་མོང་ཞིག་དངོས་གནས་ 12 GB VRAM གློག་ཀླད་ལག་འཁྱེར་ཐོག་བརྟག་དཔྱད་བྱས་འདུག: 2 text-to-image + 3 text-to -video workflows ComfyUI core node ⁇ རྒྱུན་ལྡན་ node packs མེད་པ།

## ཁྱད་ཆོས་

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57s/image measured
- 02 Z-Image Turbo Fast: composition drafts ཆེད་མངགས་བཟོ་སྐྲུན་གྱི་ཆེད་དུ་ཐད་ཀར་ 10242 ~ 24 s/image
- 03/04/05 Wan2.2 TI2V-5B གློག་བརྙན།: 720p/20 ཐབས་ལམ་ ~8 min, 480p/16 ཐབས་ལམ་~3 min 40 s, 720p/6 ཐབས་ལམ་ + Turbo LoRA ~3 min 25 s
- ཡིག་ཆ་ནས་གློག་བརྙན་དུ་རྒྱུན་འགྲུལ་བྱེད་པ། LoadImage ཕྱིར་འདོར་བྱས་རྗེས་གཟུགས་བརྙན་ནས་གློག་འཕྲིན་དུ་བསྒྱུར་བ། Tiled VAE དག་ཡིག
- ཡང་བསྐྱར་དུ་གློག་བརྙན་ཌ་ལོཌ་ཡིག་གཟུགས་དང་དངོས་གནས་ཚད་འཇལ་བའི་དུས་ཚོད་ (གཏན་འབེབས་མིན་) བཅས་ཚུད་དོ།

## མྱུར་དུ་འགོ་འཛུགས་

མདོར་བསྡུས་: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (ModelScope ལས་ GB35 ཙམ་དང་། སླར་ཡང་བསྐྱར་སྤྱོད་ཐུབ།)
`workflows/` ལས་ JSON ཡིག་ཆ་རྣམས་ `<ComfyUI>/user/default/workflows/` ནང་འདྲ་བཤུས་བྱས་ནས། Web UI གསར་བསྐྲུན་བྱས་རྗེས་ Workflow → Browse Workflows གྱི་བརྒྱུད་དེ་སྒོ་ཕྱིན།
T2I ཆེད་དོན་ལ་ཨང་གྲངས་ཨང་གྲངས་གཅིག་རང་བཟོ་བཅོས་དགོས། T2V ཆེད་དོན་ལ། གློག་བརྙན་གྱི་འགུལ་སྟངས་ (དཔེར་ན། "slow horizontal pan") ཞེས་ཀྱང་བཤད་དགོས།
པར་རིས་ནས་བརྙན་འཕྲིན། བསྡུས་པར་སྣེ་ལེན་བྱེད་སའི་སྡེ་ཚན་ནང་ LoadImage ནང་ Ctrl+B ཐེག་པ་གནང་ནས་དེ་མཐར་འཁྱོལ་ཏེ་ དང་པོ་ཡི་སྒྲོམ་ཕབ་ལེན།

## དགོས་མཁོ་

ComfyUI 0.34.0+, 12 GB VRAM (8 GB མགྱོགས་/ཉམས་ཐག་གི་ཆེད་དུ་ལཱ་བྱེད།) 32 GB RAM གྲོས་ཆོད་བྱེད། ~35 GB ཀ། Windows ཡང་ན་ Linux

## གྲོས་ཆོད།

- 720p / 20 step system RAM འདི་ VRAM ལས་ལྡོག་ཆེ། རིམ་མམ་ཉུང་བ་མེད་པས་འཕྲུལ་ཆས་ཆ་ཚང་འཁྱགས་ཐུབ་བོ།
- སྒྲིག་འཇུག་བྱས་ཚད། ཐེངས་ 10 ལས་ཉུང་བ། ཐོན་རིམ་ 5.7.1 ནང་དུ་ཚོད་ལྟ་བྱས་ཟིན། ཟླ 4 སྔོན་ལ་གསར་བཅོས་བྱས།

## ལག་ཁྱེར་དང་ཁེ་དོན།

[MIT](../../../LICENSE);དཔེ་སྐྲུན་གྱི་ཐོབ་ཐང་ནི་ཁོ་ཚོའི་གསལ་སྒྲོན་ཁང་ལ་བདག་ཉར་བྱེད་པའོ།

---

རྒྱས་བཤད་དང་བརྙན་འཕྲིན། ཡིག་ཆ་ཆ་ཚང་། [རྒྱ་ཡིག་གི་ལྷག་འཕྲོས་ཆ་ཚང་](../../../README.md)

