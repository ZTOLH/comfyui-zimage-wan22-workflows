[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# གཞན་གྱི་ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

12 GB VRAM་ལ་བརྟེན་བྱེད་པའི་ComfyUI སྐུལ་བརྟེན་ལ་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེད་པའི་བརྟེན་བྱེ

## ཁྱད་ཆོས་

- 01 བོད་སྐད་བརྒྱད་ཀྱི་རྫེན་ལ་1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image བསམ་པའི་བརྒྱད་ལ་མི་འགྱུར་བརྒྱད་བྱེད་པ་ཡོད།
- 02 Z-Image Turbo Fast: composition draft དང་ལ་1024² བསམ་པའི་བརྒྱད་ལ་~24 s/image བསམ་པའི་བརྒྱད་ལ་མི་འགྱུར་བརྒྱད་བྱེད་པ་ཡོད།
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- སྐད་བརྒྱད་ལ་མི་འགྱུར་བརྒྱད་བྱེད་པ་ཡོད།; LoadImage བསམ་པའི་བརྒྱད་ལ་མི་འགྱུར་བརྒྱད་བྱེད་པ་ཡོད། Tiled VAE decoding བསམ་པའི་VRAM སྐྱོན་ལ་གཏོང་བརྒྱད་བྱེད་པ་ཡོད།
- resumable model download script བསམ་པའི་བརྒྱད་ལ་མི་འགྱུར་བརྒྱད་བྱེད་པ་ཡོད། (not estimates)

## མྱུར་དུ་འགོ་འཛུགས་

model download: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable).
`workflows/` དང་བསམ་པའི་JSON files བསམ་པའི་`<ComfyUI>/user/default/workflows/` དུ་བསམ་པ་ལ་web UI བསམ་པ་ལ་Workflow → Browse Workflows བསམ་པ་ལ་བོད་སྐད་བརྒྱད་བྱེད་པ་ཡོད།
T2I དང་ལ་positive prompt བསམ་པ་ལ་བསམ་པ་ལ་བསམ་པའི་བརྒྱད་བྱེད་པ་ཡོད།; T2V དང་ལ་camera movement (e.g. 'slow horizontal pan') བསམ་པ་ལ་བསམ་པ་ལ་བསམ་པའི་བརྒྱད་བྱེད་པ་ཡོད།
image-to-video དང་ལ་LoadImage དང་ལ་'image-to-video' བརྒྱད་ལ་Ctrl+B བསམ་པའི་བརྒྱད་ལ་མི་འགྱུར་བརྒྱད་བྱེད་པ་ཡོད།

## དགོས་མཁོ་

ComfyUI 0.34.0+, 12 GB VRAM (8 GB works for fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## གྲོས་ཆོད།

- 720p / 20 steps དང་ལ་system RAM བསམ་པའི་VRAM སྐྱོན་ལ་གཏོང་བརྒྱད་བྱེད་པ་ཡོད།; insufficient RAM can freeze the whole machine.
- Configurations that failed to run (e.g. 121 frames) are documented honestly at the end of the Chinese README.

## ལག་ཁྱེར་དང་ཁེ་དོན།

[MIT](../../../LICENSE); བོད་སྐད་ལ་བརྒྱད་པའི་མེད་པ་ཡོད།, དགོས་པ་དང་docs/models.md ཀྱི་སྐུལ་ལ་ཆོས་བཏེན་པར་འཁྲུངས་པ་ཡོད།

---

རྒྱས་བཤད་དང་བརྙན་འཕྲིན། ཡིག་ཆ་ཆ་ཚང་། [རྒྱ་ཡིག་གི་ལྷག་འཕྲོས་ཆ་ཚང་](../../../README.md)

