[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# I-ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Iqoqo lokugeleza komsebenzi kwe-ComfyUI elihlolwe ngempela kukhompuyutha ephathekayo ye-VRAM engu-12 GB: 2 umbhalo-kuya-isithombe + 3 ukugeleza kombhalo ukuya-kuvidiyo kusetshenziswa kuphela amanodi ayinhloko e-ComfyUI — awekho amaphekhi anodi ngokwezifiso, vele ulande amamodeli bese ungenisa i-JSON.

## Izici

- 01 Ikhwalithi ye-Z-Image Turbo: 10242 → i-latent 1.5× → resample → RealESRGAN 4× → 30722, ~ 57 s / isithombe esilinganisiwe
- 02 Z-Image Turbo Fast: ngqo 10242 ngoba ukwakheka drafts, ~ 24 s / isithombe kulinganiswa
- 03/04/05 Wan2.2 TI2V-5B amavidiyo: 720p / 20 izinyathelo ~ 8 amaminithi, 480p / 16 izinyathelo ~ 3 imiz 40 s, 720p / 6 izinyathelo + Turbo LoRA ~ 3 amaminithi 25 s
- Umbhalo-to-video ngokuzenzakalelayo; unbypass LoadImage ukushintshela esithombeni-to-ividiyo. Tiled VAE decoding kunciphisa VRAM ukusetshenziswa
- Kuhlanganisa ukulandwa kweskripthi semodeli okuvuselelekayo kanye nezikhathi ezilinganisiwe zangempela (hhayi izilinganiso)

## Qala Ngokushesha

Ukulanda amamodeli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB kusuka ku-ModelScope, okuvuselelekayo).
Kopisha amafayela e-JSON ukusuka ku-`workflows/` ukuya kokuthi `<ComfyUI>/user/default/workflows/`, vuselela i-UI yewebhu futhi uvule ngokugeleza komsebenzi → Phequlula Ukugeleza komsebenzi.
Ku-T2I mane uhlele umyalo omuhle; ku-T2V futhi uchaze ukunyakaza kwekhamera (isib. 'ukuhamba kancane okuqondile').
Ukuze ushintshe isithombe sibe ividiyo, cindezela okuthi Ctrl+B ku-LoadImage eqenjini elithi 'isithombe sibe ividiyo' ukuze uyishintshe bese ulayisha ifreyimu yokuqala.

## Izidingo

I-ComfyUI 0.34.0+, i-12 GB VRAM (8 GB isebenza ngesivinini esisheshayo / esiphansi), i-32 GB RAM inconyelwe, ~ 35 GB disk; Windows noma iLinux.

## Amanothi

- Ngo-720p / 20 izinyathelo uhlelo lwe-RAM luqinile kune-VRAM; i-RAM enganele ingamisa umshini wonke.
- Ukucushwa okuhlulekile ukugijima (isibonelo, amafreyimu angu-121) kubhalwe ngokwethembeka ekugcineni kwe-README yaseChina.

## Amalayisense Nezikweletu

[MIT](../../../LICENSE); amalungelo okushicilela amamodeli angabakushicileli babo, bheka ISIZINDAZO kanye nama-docs/models.md.

---

Ukuze uthole imininingwane eyengeziwe, izithombe zesikrini kanye nedokhumenti ephelele, bheka [INDLELA EYENZEKAYO Yokufunda IsiShayina Esenziwe Lula](../../../README.md)

