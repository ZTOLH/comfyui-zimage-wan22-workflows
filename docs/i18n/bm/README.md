[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI baara kɛcogo labɛn · Z-Fani Turbo T2I + Wan2.2 5B T2V

ComfyUI baara kɛcogo lajɛ min sɛgɛsɛgɛra VRAM 12 GB kabakurun kan: sɛbɛnni-sɛbɛn 2 + sɛbɛnni-fɔlifɛn 3 ka baara kɛcogo ɲɛfɛ ComfyUI core nodes dɔrɔn de ⁇ tɛrɛsira kalanw ye, aw bɛ modɛliw bila ka JSON di.

## Fɛɛrɛw

- 01 Z-Image Turbo Kaliti: 10242 → latent 1.5× → sanfɛ jali → RealESRGAN 4× → 30722, ~57 s/jamanaw jatelen
- 02 Z-Image Turbo Fast: 10242 ka ɲɛsin fɛnsɛgɛsɛgɛli ma, ~ 24 s/image jatelen
- 03/04/05 Wan2.2 TI2V-5B videw: 720p/20 step ~8 min, 480p/16 step ~3 min 40s, 720p/6 step + Turbo LoRA ~3 min 25s
- Text-to-video ka ɲɛda; aw bɛ LoadImage bɔyɔrɔ bila walasa ka yɛlɛma image-to-videos la. VAE dekodɛli min bɛ kɛ ni tile ye, o bɛ VRAM ta dɔgɔya
- A bɛ tali kɛ ni sɛbɛn ɲɛ Modɛl ka jatiminɛcogo ye ani waati min jatelen don (o tɛ jate)

## Aw bɛ aw ka baara daminɛ joona

Modɛlw bilali: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (min bɛ bɔ ModelScope la, GB 35 ɲɔgɔn).
JSON ka sɛbɛnw kopi `workflows/` la ka `<ComfyUI>/user/default/workflows/` kɛ, web interface kura lakodɔn ani ka baara kɛyɔrɔ → baara kɛyɔrɔ lajɛ.
T2I ka ɲɛtaa bɛ sɔrɔ ka sɛbɛn ɲɛ ɲuman sigi; T2V ka ɲɛtaa fana bɛ ɲɛtaga kɛ (misali la, "kaninfɛrɛsira dɔɔnin").
Ni i bɛ jabi ka taa video la, i bɛ Ctrl+B digi kan na ni Jabi ye 'jabi ka taa vidio' jɛkulu kɔnɔ walasa ka a bali ka ɲɛfɛrɛ fɔlɔ bila.

## Kanw ni kanw

ComfyUI 0.34.0+, 12 GB VRAM (8 GB bɛ baara kɛ ni fangaba/sɛbɛnni dɔgɔya ye), 32 GB RAM, diski 35 GB; Windows walima Linux.

## Fɛɛrɛ min bɛ fɔ

- 720p / 20 step system RAM ka jan VRAM kan; RAM tɛ se ka masini bɛɛ datugu.
- Ni a ma se ka kɛ, a bɛ sɔrɔ ka sɛbɛn ɲɛ "Fɔsɔnni" lajɛ.

## Lisiɛnsi ni juruw

[MIT](../../../LICENSE); u ka sɛbɛn ɲɛw ye u ka sɛbɛw dilanbagaw ta ye, aw bɛ a lajɛ KƐNƆ ni dokisiw/fɛsɛbɛnw.md.

---

Walasa ka kunnafoni wɛrɛw sɔrɔ, screenshots ani sɛbɛn ɲɛ K'a lajɛ [Kɛnɛya kalancogo nɔgɔman](../../../README.md)

