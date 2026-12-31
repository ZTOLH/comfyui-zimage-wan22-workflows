[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Komplikuotų ComfyUI scenarijų rinkinys, faktiškai patikėtas 12 GB VRAM kompiuterio: 2 tekstas į vaizdą + 3 tekstas į vaizdą scenarijai, naudojant tik ComfyUI pagrindinius ženklus – be specialių ženklų paketų, tik atsisiųskite modelius ir įkelti JSON.

## Įvairūs požymiai

- 01 Z-Image Turbo Kokybė: 1024² → latent 1.5× → atspindėjimas → RealESRGAN 4× → 3072², ~57 s/vaizdas matuota
- 02 Z-Image Turbo Greitas: tiesioginis 1024² kompozicijos būdų kūrimui, ~24 s/vaizdas matuota
- 03/04/05 Wan2.2 TI2V-5B vaizdai: 720p/20 žingsnių ~8 min, 480p/16 žingsnių ~3 min 40 s, 720p/6 žingsnių + Turbo LoRA ~3 min 25 s
- Pagrindinėje veikloje – tekstas į vaizdą; norint pakeisti į vaizdas į vaizdą, atsijungti LoadImage. Tiled VAE dekodavimas sumažina VRAM naudojimą
- Sprendžia modelių atsisiuntimą ir realiai matuotas laikas (ne apytiksliai)

## Greitas pradžia

Atsisiunčia modelius: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB iš ModelScope, atsisiunčiamas)
Kopijuoti JSON failus iš `workflows/` į `<ComfyUI>/user/default/workflows/`, atnaujinti web UI ir atidaryti per Workflow → Browse Workflows
T2I atveju – tik pakeisk teigiamą pranešimą; T2V atveju – aprašyk kamera judėjimą (pvz., 'lėtus horizontalų pan')
Vaizdas į vaizdą – paspausk Ctrl+B LoadImage „vaizdas į vaizdą“ grupėje, kad atsijungtum ir įkeltum pirmą vaizdą

## Reikalavimas

ComfyUI 0.34.0+, 12 GB VRAM (8 GB veikia greitai/laikui priklausant), rekomenduojama 32 GB RAM, ~35 GB disko vietos; Windows arba Linux

## Pastabos

- 720p / 20 žingsnių – sistemos RAM yra tarsi traukiamas, nei VRAM; nepakankamas RAM gali sustoti visą kompiuterį
- Nepavykusios konfigūracijos (pvz., 121 vaizdai) išsamiai aprašytos pabaigoje lietuviškojo README.

## Licencijos ir kreditai

[MIT](../../../LICENSE); modelų autorių teisės priklauso jų atitinkamoms leidimų, žiūrėkite NOTICE ir docs/models.md.

---

Daugiau informacijos, ekrano nuotraukų ir išsamios dokumentacijos galima rasti [Visas paprastesnis kinų kalbos skaitymas](../../../README.md)

