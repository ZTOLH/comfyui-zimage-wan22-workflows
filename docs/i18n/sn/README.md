[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Mufananidzo Turbo T2I + Wan2.2 5B T2V

A muunganidzwa ComfyUI workflows chaizvoizvo vaedzwa pamusoro 12 GB VRAM Laptop: 2 rugwaro-to-mufananidzo + 3 rugwaro-kuti-vhidhiyo workflows vachishandisa chete ComfyUI chinoumba nodes ⁇ hapana tsika node packs, chete kukopa mienzaniso uye kupinza JSON.

## Zvinhu

- 01 Z-Mufananidzo Turbo Unhu: 10242 → yakavanda 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / mufananidzo wakayerwa
- 02 Z-Mufananidzo Turbo Fast: zvakananga 10242 nokuda composition drafts, ~ 24 s / mufananidzo akayera
- 03/04/05 Wan2.2 TI2V-5B mavhidhiyo: 720p / 20 matanho ~8 min, 480p / 16 matanho ~3 min 40 s, 720p / 6 matanho + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to-Video. Tiled VAE decoding inoderedza VRAM kushandiswa
- Inosanganisira resumable womuenzaniso Download manyorero uye chaiyo akayera nguva (kwete inofungidzirwa)

## Kutanga Nokukurumidza

Dhawunirodha mienzaniso: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB kubva kuModelScope, inogona kudzokororwa).
Kopa JSON mafaira kubva `workflows/` kupinda `<ComfyUI>/user/default/workflows/`, refresh ari padandemutande UI uye kuzarura Via Workflow → Browse Workflows.
Nokuda T2I chete aongorore zvakanaka kukumbira; nokuti T2V tsanangurawo kamera kufamba (semuenzaniso 'zvishoma chinjikira Pan').
Nokuda kwomufananidzo-ku-vhidhiyo, pinda Ctrl+B paLoadImage muboka re'mufananidzo-kune-vhidhiyo' kuti uregere uye upakire firimu rokutanga.

## Zvinodikanwa

ComfyUI 0.34.0+, 12 GB VRAM (8 GB inoshanda nekukurumidza / yakaderera-res), 32 GB RAM inokurudzirwa, ~ 35 GB disk; Windows kana Linux.

## Mashoko

- Pamwero we720p / 20 matanho RAM yehurongwa yakamanikana kupfuura VRAM; RAM isina kukwana inogona kuita kuti muchina wose usashanda.
- Kugadziriswa kwakakundikana kumhanya (semuenzaniso 121 mafuremu) kunonyorwa zvakatendeseka pakupera kweChinese README.

## Zviremera & Credits

[MIT](../../../LICENSE); kodzero dzomunyori womuenzaniso ndedzevabudisi vavo, ona NOTICE uye docs/models.md.

---

Kuti uwane mamwe mashoko, screenshots uye zvinyorwa zvizere, ona [Full Simplified Chinese README](../../../README.md)

