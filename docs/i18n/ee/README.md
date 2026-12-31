[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ComfyUI dɔwɔwɔ ƒe ƒuƒoƒo si wodo kpɔ ŋutɔŋutɔ le 12 GB VRAM kɔmpiuta dzi: 2 nuŋɔŋlɔ-ɖe-nɔnɔmetata + 3 nuŋɔŋlɔ-ɖe-video dɔwɔwɔ ƒe ɖoɖo siwo zãa ComfyUI core nodes ɖeɖeko — node packs tɔxɛ aɖeke meli o, ɖeko nàwɔ kpɔɖeŋuawo ƒe kɔpi eye nàtsɔ JSON la ade eme.

## Nɔnɔmeawo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 10242 na nuŋɔŋlɔ ƒe amadedewo, ~ 24 s/ nɔnɔmetata si wodze
- 03/04/05 Wan2.2 TI2V-5B videowo: 720p/20 afɔ ~8 min, 480p/16 afɔ ~3 min 40 s, 720p/6 afɔ + Turbo LoRA ~3 min 25 s
- Text-to-video le default; unbypass LoadImage to switch to image-to-videogbe. Tile VAE decoding ɖe VRAM zazã dzi kpɔtɔ
- Eƒo nu tso ale si woate ŋu aɖe modelawo ƒe nuŋlɔɖi kple ɣeyiɣi siwo woazã atsɔ adzidze woe la hã ŋu (menye akɔntabubu o)

## Dze egɔme kaba

Download models: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB tso ModelScope, ate ŋu atrɔ asi le eŋu).
Copy JSON files from `workflows/` into `<ComfyUI>/user/default/workflows/`, refresh the web UI and open via Workflow → Browse Workflows.
Ne èle T2I la, trɔ asi le nu si nèdi be yeakpɔ ŋu; ne èle T1V hã la, ɖɔ ale si fotoɖemɔ̃a zɔnae (le kpɔɖeŋu me 'mɔa ƒe akpa si le zɔzɔm blewu').
Ne èdi be yeatrɔ video ɖe foto me la, zi Ctrl+B dzi le LoadImage si le 'image-to-video' ƒuƒoƒo me ne nàtrɔ asi le eŋu eye nàtsɔ foto gbãtɔa aɖo ɖa.

## Ele be woawɔ nu

ComfyUI 0.34.0+, 12 GB VRAM (8 GB wɔa dɔ le fast/low-res), 32 GB RAM recommended, ~35 GB disk; Windows or Linux.

## Ŋɔŋlɔwo

- Ne wowɔa 720p / 20 step la, RAM si le kɔmpiutaa me nɔa te wu VRAM; ne memama mesɔ gbɔ o la, ate ŋu ana mɔ̃ bliboa natsi.
- Woŋlɔ ɖoɖo siwo me womewɔ dɔ le o (le kpɔɖeŋu me, fotoɖemɔ̃ 121) ɖe Chinatɔwo ƒe README la ƒe nuwuwu.

## Mɔɖeɖe & Gaɖenɔnɔ

[MIT](../../../LICENSE); model copyright nye wo tɔ siwo ɖe wo gɔme, kpɔ NOTICE kple docs/models.md.

---

Ne èdi numeɖeɖe bubuwo, screenshots kple agbalẽ bliboa la, kpɔ [Kpeɖodzi si me nyawo le bɔbɔe wu](../../../README.md)

