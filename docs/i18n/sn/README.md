[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Mufananidzo Turbo T2I + Wan2.2 5B T2V

Muunganidzwa weComfyUI workflows yakaedzwa pa12 GB VRAM laptop: 2 mavara-kune-mufananidzo + 3 zvinyorwa-kune-vhidhiyo workflows uchishandisa chete ComfyUI core node - hapana tsika node mapakeji, ingo dhawunirodha modhi uye pinza iyo JSON.

## Zvinhu

- 01 Z-Mufananidzo Turbo Unhu: 10242 → yakavanzwa 1.5 × → resample → RealESRGAN 4 × → 30722, ~ 57 s / mufananidzo wakayerwa
- 02 Z-Mufananidzo Turbo Fast: zvakananga 10242 nokuti anoumba drafts, ~ 24 s / mufananidzo akayera
- 03/04/05 Wan2.2 TI2V-5B mavhidhiyo: 720p/20 matanho ~8 min, 480p/16 matanho ~3 min 40 s, 720p/6 matanho + Turbo LoRA ~3 min 25 s
- Text-to-video by default; unbypass LoadImage to switch to image-to-vide. Tiled VAE decoding inoderedza VRAM kushandiswa
- Inosanganisira resumable womuenzaniso Download manyorero uye chaiyo akayera nguva (kwete inofungidzirwa)

## Kutanga Nokukurumidza

Dhawunirodha mienzaniso: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB kubva kuModelScope, inogona kudzokororwa).
Kopa mafaira eJSON kubva ku`workflows/` kuenda ku`<ComfyUI>/user/default/workflows/`, zorodza webhu UI uye uvhure kuburikidza neWorkflow → Browse Workflows.
Nokuda kweT2I ingochinja chirevo chakanaka; nokuda kweT2V tsanangurawo kufamba kwekamera (semuenzaniso 'kufamba zvishoma nezvishoma kwakatarisana').
Nokuda kwomufananidzo-ku-vhidhiyo, chengeta Ctrl+B paLoadImage muboka re'mufananidzo-kuvhidhiyo' kuti urege kuitora uye upakire firimu rokutanga.

## Zvinodikanwa

ComfyUI 0.34.0+, 12 GB VRAM (8 GB inoshanda nekukurumidza / yakaderera-res), 32 GB RAM inokurudzirwa, ~ 35 GB disk; Windows kana Linux.

## Mashoko

- Pa 720p / 20 nhanho hurongwa RAM iri tighter pane VRAM; kukwana RAM anogona kutonhora muchina wose.
- Kugadziriswa kwakakundikana kumhanya (semuenzaniso 121 mafuremu) kunonyorwa nokutendeseka pakupera kweChinese README.

## Zviremera & Credits

[MIT](../../../LICENSE); kodzero dzomunyori womuenzaniso ndedzevabudisi vavo, ona NOTICE uye docs/models.md.

---

Kuti uwane mamwe mashoko, screenshots uye zvinyorwa zvizere, ona [Full Simplified Chinese README](../../../README.md)

