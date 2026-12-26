[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ingqokelela ye-ComfyUI yokusebenza ngokuvavanywa kwi-laptop ye-12 GB ye-VRAM: 2 umbhalo-kuya kumfanekiso + 3 isicatshulwa somsebenzi wevidiyo usebenzisa kuphela amaqhosha esiseko se-Comfy UI ⁇ akukho zipakethi ze-node ezenzelwe wena, khuphela nje imodeli uze ungenise iJSON.

## Iimpawu

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image
- 02 Z-Image Turbo Fast: ngqo 10242 kwiimveliso zokwakha, ~ 24 s/imfanekiso elilinganiselweyo
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 amanyathelo ~8 min, 480p/16 amanyathelo ~3 min 40 s, 720p/6 amanyathelo + Turbo LoRA ~3 min 25 s
- Ukubhalwa kwevidiyo ngokuzenzekelayo; ukucima i-LoadImage ukuze utshintshele kumfanekiso ukuya kwividiyo.
- Iquka kwakhona imodeli download script kunye real timings kulinganiswa (hayi uqikelelo)

## Qalisa Ngokukhawuleza

Umzekelo wokukhuphela: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ukusuka kwiModelScope, iyaqhubeka).
Khuphela iifayile ze-JSON kwi-`workflows/` ukuya kwi-ZTF1Z, uhlaziye i-UI yewebhu kwaye uyivule nge-Workflow → Bukhokela ii-Workflows.
Kwi-T2I lungisa nje umyalezo wesigqibo; kwi-T2V uchaze kwakhona intshukumo yekhamera (umz. "ipaneli ehamba kancinci").
Ukuze ufumane umfanekiso-kuya kwividiyo, cinezela uCtrl+B kwiLoadImage kwiqela 'Umfanekiso-kuya-vidiyo' ukuze uyigqithe uze ulayishe isakhelo sokuqala.

## Iimfuno

ComfyUI 0.34.0+, 12 GB VRAM (8 GB isebenza ngokukhawuleza / low-resolution), 32 GB RAM icebiswa, ~ 35 GB disk; Windows okanye Linux.

## Amanqaku

- Xa i-720p / 20 inqanaba le-RAM yenkqubo inzima kuneVRAM; i-RAM enganeleyo ingakwazi ukucima umatshini wonke.
- Iinkqubo zokulungiswa ezingaphumelelanga (umzekelo, i-121 yeefreyimu) zichazwe ngokunyanisekileyo ekupheleni kwe-README yaseTshayina.

## Iilayisensi & iikhredithi

[MIT](../../../LICENSE); amalungelo okubhala imodeli angawabakhi babo, bona INTYALELO kunye namaxwebhu/imodeli.md.

---

Ukuze ufumane iinkcukacha ezingakumbi, imifanekiso yesikrini kunye namaxwebhu apheleleyo, bona [INDLELA Yokufunda IsiTshayina EYONKE](../../../README.md)

