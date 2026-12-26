[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# I-ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Iqoqo le-ComfyUI workflows lihlolwe ngempela kwi-laptop ye-12 GB VRAM: 2 text-to-image + 3 text-to -video workflows usebenzisa kuphela ama-comfyUI core nodes ⁇ akukho packs we-custom node, vele ulande amamodeli bese ungenisa i-JSON.

## Izici

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image elinganisiwe
- 02 Z-Image Turbo Fast: 10242 ngqo kumadokhumenti okuhlanganiswa, ~ 24 s/image elinganisiwe
- 03/04/05 Wan2.2 TI2V-5B amavidiyo: 720p/20 izinyathelo ~ 8 amaminithi, 480p/16 izinyathelo ~ 3 amaminithi 40 amasekhondi, 720p/6 izinyathelo + Turbo LoRA ~ 3 ammin 25 amasekhonti
- Umbhalo-kuya-vidiyo ngokuzenzakalelayo; unbypass LoadImage ukuze ushintshele kumfanekiso-kuya kuvidiyo.
- Kuhlanganisa imodeli yokuqaliswa kabusha yeskripthi sokulanda kanye nesikhathi sangempela esilinganisiwe (hhayi ukulinganisa)

## Qala Ngokushesha

Amamodeli okulanda: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB kusuka ku-ModelScope, ivuselelwa).
Kopisha amafayela we-JSON kusuka ku-`workflows/` aye ku-ZTF1Z, uvuselele i-UI yewebhu bese uvula nge-Workflow → Browse Workflows.
Ukuze T2I nje ukuhlela umyalezo omuhle; ngoba T2V futhi achaze ukunyakaza ikhamera (isb 'pan kancane horizontal').
Ukuze usebenzise isithombe-kuya-vidiyo, cindezela uCtrl+B ku-LoadImage eqenjini elithi 'isithombe kuya kuvidiyo' ukuze uyigweme bese ulayisha ifreyimu yokuqala.

## Izidingo

I-ComfyUI 0.34.0+, i-12 GB ye-VRAM (i-8 GB isebenza ngejubane / ukuqaqamba okuphansi), i-32 GB ye-RAM enconyiwe, ~ 35 GB yediski; Windows noma iLinux.

## Amanothi

- Nge 720p / 20 izinyathelo uhlelo RAM kuncane VRAM; ingekho ngokwanele RAM kungavala umshini wonke.
- Izilungiselelo ezingaphumelelanga (isb. izikrini ezingu-121) ziqoshwe ngokwethembeka ekupheleni kwe-README yaseChina.

## Amalayisense Nezikweletu

[MIT](../../../LICENSE); amalungelo okukopisha emodeli angabakhi bawo, bheka INTHOLA nama-docs/models.md.

---

Ukuze uthole imininingwane eyengeziwe, izithombe zesikrini kanye nedokhumenti ephelele, bheka [INDLELA EYENZEKAYO Yokufunda IsiShayina Esenziwe Lula](../../../README.md)

