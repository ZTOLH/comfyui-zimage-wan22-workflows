[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI ƒe dɔwɔwɔwo ƒe ƒuƒoƒo si wodze kpɔ le 12 GB VRAM kɔmpiuta dzi: 2 text-to-image + 3 text-to video workflows siwo zãa ComfyUI core nodes ko ⁇ custom node pack aɖeke meli o, download modelwo ko eye nàtsɔ JSON la ayii.

## Nɔnɔmeawo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 na nuŋɔŋlɔwo, ~ 24 s/ nɔnɔmetata si wodze
- 03/04/05 Wan2.2 TI2V-5B videowo: 720p/20 afɔ ~8 min, 480p/16 afɔ ~3 min 40 s, 720p/6 afɔ + Turbo LoRA ~3 min 25 s
- Text-to-video to default; unbypass LoadImage to switch to image-to-videocode. Tiled VAE decoding ɖe VRAM zazã dzi kpɔtɔ
- Eƒo nu tso ale si woate ŋu atrɔ asi le ɖoɖowɔɖi aɖe ŋu la kple ɣeyiɣi si tututu woazã atsɔ adzidzee (menye akɔntabubuwo o)

## Dze egɔme kaba

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB tso ModelScope, ate ŋu atrɔ asi le eŋu).
Copy JSON files from `workflows/` into `<ComfyUI>/user/default/workflows/`, refresh the web UI and open via Workflow → Browse Workflows.
Le T2I gome la, trɔ asi le nya si wogblɔ na wò la ŋu ko; le T2V gome la, gblɔ ale si fotoɖemɔ̃a zɔnae hã (le kpɔɖeŋu me, 'mɔa zɔna blewu.').
Ne èdi be yeaɖe video ɖe foto me la, zi Ctrl+B ɖe LoadImage dzi le 'image-to-video' ƒuƒoƒo si me nèdi be yeagbugbɔe ayii eye nàna woaɖe foto gbãtɔ.

## Ele be woawɔ nu

ComfyUI 0.34.0+, 12 GB VRAM (8 GB wɔa dɔ le fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Ŋɔŋlɔwo

- Le 720p / 20 step me la, RAM si le kɔmpiutaa me nɔa te wu VRAM; ne RAM mesɔ gbɔ o la, ate ŋu ana mɔ̃ bliboa natsi.
- Woŋlɔ ɖoɖo siwo dzi womete ŋu wɔ dɔ le o (le kpɔɖeŋu me, nɔnɔmetata 121) ɖe Chinatɔwo ƒe agbalẽ si nye README la ƒe nuwuwu.

## Mɔɖeɖe & Gaɖenɔnɔ

[MIT](../../../LICENSE); model copyright woe nye wo tɔ, kpɔ NOTICE kple docs/models.md.

---

Ne èdi numeɖeɖe bubuwo, screenshots kple agbalẽ bliboa la, kpɔ [Kpeɖodzi si me nyawo le bɔbɔe wu](../../../README.md)

