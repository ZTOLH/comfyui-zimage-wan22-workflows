[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# IComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B

Ingqokelela ye-ComfyUI workflows eneneni ivavanyiwe kwi-laptop ye-VRAM ye-12 GB: i-2 text-to-image + 3 text-to-video workflows kusetyenziswa kuphela i-ComfyUI core nodes - akukho zipakethi ze-node zesiqhelo, khuphela nje iimodeli kwaye ungenise i-JSON.

## Iimpawu

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image elinganisiweyo
- 02 Z-Image Turbo Fast: ngqo 10242 kwimiqulu yokwakheka, ~ 24 s / umfanekiso olinganisiweyo
- 03/04/05 Wan2.2 TI2V-5B iividiyo: 720p/20 amanyathelo ~8 min, 480p/16 amanyathelo ~3 min 40 s, 720p/6 amanyathelo + Turbo LoRA ~3 min 25 s
- Umbhalo-ukuya kwividiyo ngokungagqibekanga; unbypass LoadImage ukuguqula umfanekiso-ukuya kuvidiyo. Iithayile zeVAE zokukhuphela zinciphisa ukusetyenziswa kweVRAM
- Iquka iskripthi sokukhuphela imodeli esinokuphinda sisetyenziswe kunye namaxesha okwenene alinganisiweyo (hayi uqikelelo)

## Qalisa Ngokukhawuleza

Umxokozelo weemodeli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ukusuka kwiModelScope, ezinokuphinda zisetyenziswe).
Khuphela iifayile ze-JSON ukusuka kwi-`workflows/` ukuya kwi- `<ComfyUI>/user/default/workflows/`, hlaziya i-web UI uze uyivule nge-Workflow → Browse Workflows.
Kwi-T2I hlela nje umyalelo omhle; kwi-T2V kwakhona uchaze intshukumo yekhamera (umzekelo 'ukuhamba kancinci ngokuthe tyaba').
Kwimifanekiso eya kwividiyo, cinezela u-Ctrl+B kuLoadImage kwiqela 'lokuguqula imifanekiso ibe yividiyo' ukuze uyisuse uze ulayishe isakhelo sokuqala.

## Iimfuno

I-ComfyUI 0.34.0+, 12 GB VRAM (8 GB isebenza ngesantya esiphezulu / esisezantsi), i-32 GB ye-RAM iyacetyiswa, ~ 35 GB yediski; Windows okanye iLinux.

## Amanqaku

- Kwi-720p / 20 amanyathelo inkqubo ye-RAM ingqongqo kuneVRAM; i-RAM engonelanga inokubamba umatshini wonke.
- Iinkqubo ezingaphumelelanga ukusebenza (umzekelo iifreyimu ezili-121) zibhalwe ngokunyanisekileyo ekupheleni kwe-README yaseTshayina.

## Iilayisensi & iikhredithi

[MIT] ((LICENSE); amalungelo okushicilela emodeli ngawabo abapapashi, jonga ISILUMKISO kunye namaxwebhu / iimodeli.md

---

Ukuze ufumane iinkcukacha ezingakumbi, imifanekiso yesikrini kunye namaxwebhu apheleleyo, bona [INDLELA Yokufunda IsiTshayina EYONKE](../../../README.md)

