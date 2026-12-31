[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Wokflow Suit · Z-Imen Turbo T2I + Wan2.2 5B T2V

Wanpela ol ComfyUI wokflow i bin traim long wanpela 12 GB VRAM laptop: 2 teks-to-images + 3 teks-to video wokflow yusim tasol ol Comfy UI core node ⁇ no gat kastom node pack, yu ken ladesim ol model na kisim JSON.

## Ol samting

- 01 Z-Imen Turbo Kwaliti: 10242 → latent 1.5× → resampel → RealESRGAN 4× → 30722, ~57 s/images measured
- 02 Z-Image Turbo Fast: direct 10242 bilong ol draif bilong kompiuta, ~ 24 seken/images i mas
- 03/04/05 Wan2.2 TI2V-5B vidio: 720p/20 step ~8 min, 480p/16 step ~3 min 40 s, 720p/6 step + Turbo LoRA ~3 min 25 s
- Tok-i go-video long default; unbypass LoadImage bilong senisim i go-images i go-video. Tiled VAE dekoding i daunim VRAM yusim
- Insait long dispela em resumable model download script na real measured timings (no estimates)

## Kisim Wok hariap

Daunlodim ol model: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB long ModelScope, yu ken kirap gen).
Kopiim ol JSON fail long `workflows/` i go long `<ComfyUI>/user/default/workflows/`, refresh web UI na opim long rot bilong Workflow → Browse Workflows.
Long T2I yu ken stretim tasol dispela tok i makim olsem kamera i mas mekim wok long narapela rot.
Bilong kisim piksa i go long vidio, putim Ctrl+B long LoadImage long grup 'image-to-video' bilong abrusim em na laitim namba wan pes.

## Ol samting ol i mas mekim

ComfyUI 0.34.0+, 12 GB VRAM (8 GB wok long hariap/low-res), 32 GB RAM i gutpela, ~35 GB disk; Windows o Linux.

## Ol not

- Taim yu lukim 720p / 20 step, RAM bilong sistem i strong moa long VRAM; sapos RAM i no inap, dispela inap pasim olgeta masin.
- Ol konfigurasen we i no bin ron (olsem 121 fram) ol i gat rait long en long pinis bilong README bilong Saina.

## Tok Pisin na Ol Kredit

[MIT]{\ LICENSE}); ol rait bilong model i bilong ol edita bilong ol, lukim NOTICE na docs/models.md.

---

Bilong kisim sampela save moa, piksa bilong skrin na olgeta toksave, lukim [Finim olgeta tok bilong Tok Saina i Stap Oltaim](../../../README.md)

