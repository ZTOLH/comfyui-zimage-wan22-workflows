[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI baara kɛli fɛɛrɛ · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI baarakɛcogo lajɛlen dɔ min kɔrɔbɔra tiɲɛ na 12 GB VRAM ɔridinatɛri kan: sɛbɛnni-ni-ja + 3 sɛbɛnni-ni-wideyo baarakɛcogo minnu bɛ baara kɛ ni ComfyUI core nodes dɔrɔn ye — node pakew ladamulen tɛ, modeliw telesarse dɔrɔn ka JSON don a kɔnɔ.

## Fɛɛrɛw

- 01 Z-Tchogoya Turbo: 10242 → dogoyɔrɔ 1.5× → segin → RealESRGAN 4× → 30722, ~57 s/taamasiyɛn suma
- 02 Z-Image Turbo Fast: direct 10242 composition drafts, ~ 24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B vidéos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video de default; unbypass LoadImage ka yɛlɛma ka kɛ image-to-videou ye. Tile VAE dekodini bɛ VRAM baara dɔgɔya
- A bɛ modɛli download script ni watiw sumali sɛbɛni fara a kan (a tɛ jateminɛw ye)

## Aw bɛ aw ka baara daminɛ joona

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ka bɔ ModelScope, bɛ se ka segin).
JSON filiyɔrɔw kopi `workflows/` la ka don `<ComfyUI>/user/default/workflows/` kɔnɔ, ka intɛrinɛti ɛntɛrinɛti baara kɛyɔrɔ kura dayɛlɛ ni Workflow → Browse Workflows ye.
Ni T2I ye, aw bɛ a jaɲa fɔli ɲuman yɛlɛma; ni T2V ye, aw ka kamara taamasiyɛn ɲɛfɔ fana (misali la "tɛmɛsira dɔɔni").
Ni aw bɛ jali kɛ ka taa ni a ye video la, aw bɛ Ctrl+B da LoadImage kan 'jali kɛ ka taga ni a ye' jɛkulu kɔnɔ walasa ka a bila sira ani ka aw ka foroba fɔlɔ ta.

## Kanw ni kanw

ComfyUI 0.34.0+, 12 GB VRAM (8 GB bɛ baara kɛ ni teliya/ni a ka dɔgɔn), 32 GB RAM bɛ laɲini, ~35 GB disiki; Windows walima Linux.

## Fɛɛrɛ min bɛ fɔ

- A ka ca a la, RAM bɛ fanga dɔgɔya ka tɛmɛ VRAM kan; RAM min tɛ se ka baara kɛ, o bɛ se ka masini bɛɛ bali.
- Sigiyɔrɔ minnu ma se ka kɛ (misali la 121 foroko) bɛ sɛbɛn tiɲɛni na a laban na.

## Lisiɛnsi ni juruw

[MIT](../../../LICENSE); model copyright bi taw ke u ka gafe dilanbagaw ye, aw ye NOTICE ani docs/models.md lajɛ.

---

Walasa ka kunnafoni wɛrɛw sɔrɔ, screenshots ani sɛbɛn ɲɛ K'a lajɛ [Kɛnɛya kalancogo nɔgɔman](../../../README.md)

