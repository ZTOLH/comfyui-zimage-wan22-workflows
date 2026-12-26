[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Kuunganidzwa kweComfyUI workflows kwakaedzwa chaizvo pane 12 GB VRAM laptop: 2 text-to-image + 3 text-to -video workflows uchishandisa chete ComfyUI core nodes ⁇ hapana custom node packs, ingotora mamodheru uye kupinza JSON.

## Zvinhu

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image yakayerwa
- 02 Z-Image Turbo Fast: yakananga 10242 nokuda kugadzirwa magadzirirwo, ~ 24 s/mufananidzo akayera
- 03/04/05 Wan2.2 TI2V-5B mavhidhiyo: 720p/20 matanho ~8 min, 480p/16 matanho ~3 min 40 s, 720p/6 matanho + Turbo LoRA ~3 min 25 s
- Text-to-video default; unbypass LoadImage kuti ushandure kuita mufananidzo-to-vhidhiyo. Tiled VAE decoding inoderedza kushandiswa kweVRAM
- Inosanganisira resumable model download script uye chaiyo akayera nguva (kwete kufungidzira)

## Kutanga Nokukurumidza

Download Models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB kubva ModelScope, resumable).
Kopa mafaera eJSON kubva ku`workflows/` kuenda ku`<ComfyUI>/user/default/workflows/`, dzoresa iyo web UI uye uvhure kuburikidza neWorkflow → Browse Workflows.
Nokuti T2I chete gadzirisa chakanaka kukumbira; nokuti T2Vwo tsanangura kamera kufamba (semuenzaniso "mhanya horizontal pan").
Kuti uone mufananidzo-kune-vhidhiyo, tinya Ctrl+B paLoadImage muboka re 'mufananidzo-kunyora' kuti urege kuupfuura uye upise chimiro chekutanga.

## Zvinodikanwa

ComfyUI 0.34.0+, 12 GB VRAM (8 GB inoshanda nokuda nokukurumidza / yakaderera-resolution), 32 GB RAM vakakurudzirwa, ~ 35 GB diski; Windows kana Linux.

## Mashoko

- Pa 720p / 20 matanho hurongwa RAM iri yakasimba pane VRAM; kukwana RAM anogona kufungidzira muchina wose.
- Kugadziriswa kwakakundikana kumhanya (semuenzaniso mapuranga 121) kunonyorwa zvakajeka pakupera kweChinese README.

## Zviremera & Credits

[MIT](../../../LICENSE); kodzero dzemuenzaniso dzinobva kune vaparidzi vavo, ona NENZI uye docs/models.md.

---

Kuti uwane mamwe mashoko, screenshots uye zvinyorwa zvizere, ona [Full Simplified Chinese README](../../../README.md)

