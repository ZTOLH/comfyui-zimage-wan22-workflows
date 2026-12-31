[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI baara kɛcogow lajɛlen don ka ɲɛsin 12 GB VRAM laptop ma: 2 sɛbɛn-ka-taama + 3 sɛbɛn-ka -taama baara kɛcogo ni ComfyUI core nodew dɔrɔn ye ⁇ faranfasibali node packw tɛ, i bɛ modɛlw de bila duguma ani ka JSON ladon.

## Fɛɛrɛw

- 01 Z-Image Turbo Quality: 10242 → laten 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image ka suma
- 02 Z-Image Turbo Fast: direct 10242 composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B vidéos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage ka yɛlɛma ka kɛ image-to-videou ye. Tile VAE dekodini bɛ VRAM baara dɔgɔya
- A bɛ model download script min bɛ se ka segin a kan ani waatiw sumali yɛrɛ (min ma jateminɛ kɛ)

## Aw bɛ aw ka baara daminɛ joona

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB from ModelScope, resumable).
JSON filew kopi ka bɔ `workflows/` la ka don `<ComfyUI>/user/default/workflows/` kɔnɔ, ka web UI kura sɔrɔ ani k'a dayɛlɛ ni Workflow ye → Browse Workflows.
Walasa ka T2I sɛbɛ, aw bɛ a jaɲa; ni T2V sɛbɛra fana, aw bɛ kamara taama ɲɛfɔ (misali la: "slow horizontal pan").
Ni aw bɛ jali kɛ ka na ni a ye video la, aw bɛ Ctrl+B digi LoadImage kan 'jali kɛ ka taa ni a ye' jɛkulu kɔnɔ walasa ka tɛmɛ o kan ani ka aw ka jali fɔlɔ kɛ.

## Kanw ni kanw

ComfyUI 0.34.0+, 12 GB VRAM (8 GB bɛ baara kɛ teliya/dɔgɔya dɔgɔyali kama), 32 GB RAM ka kan, ~35 GB diski; Windows walima Linux.

## Fɛɛrɛ min bɛ fɔ

- Ni 720p / 20 step sisitɛmu RAM ka gɛlɛn ni VRAM ye; RAM min tɛ se ka kɛ, o bɛ se ka masini bɛɛ bali.
- Sigiyɔrɔ minnu ma se ka boli (misali la 121 firamu) bɛ sɛbɛn tiɲɛni na a laban na Kɛnɛya README kɔnɔ.

## Lisiɛnsi ni juruw

[MIT](../../../LICENSE); model copyright bɛ u ka sɛbɛnbaw bolo, aw ye NOTICE ani docs/models.md lajɛ.

---

Walasa ka kunnafoni wɛrɛw sɔrɔ, screenshots ani sɛbɛn ɲɛ K'a lajɛ [Kɛnɛya kalancogo nɔgɔman](../../../README.md)

