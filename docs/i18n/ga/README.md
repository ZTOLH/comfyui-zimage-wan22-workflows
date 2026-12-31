[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Leagan ComfyUI agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach agus díreach

## Features

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 1024² for composition drafts, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Tá díreach agus iad ar fáil chun LoadImage a thabhairt leis an t-íomhá agus a chur in iomdáil. Tá VAE agus díreach ar fáil leis an t-íomhá
- Tá an script deimhe agus an cinníocht ár éifeacht (níos mó ná bád)

## Tosaíocht Ceart

Baint ar an módlaí: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB ó ModelScope, deimhe)
Cuir an t-íomhá JSON i `<ComfyUI>/user/default/workflows/`, fáil an web UI agus d'fhéach ar Workflow → Browse Workflows
Chun T2I, baint an phróimhín; chun T2V, baint an camra agus an t-íomhá (mar 'slow horizontal pan')
Chun íomhá agus tóir, baint Ctrl+B ar LoadImage i gcomhar a chur in iomdáil chun a chur in iomdáil agus a chur in iomdáil

## Requirements

ComfyUI 0.34.0+, 12 GB VRAM (8 GB faoi fáil agus fáil leis an t-íomhá), 32 GB RAM, ~35 GB disk; Windows nó Linux

## Nótaí

- Ar 720p / 20 steps, tá an t-íomhá ar fáil agus an t-íomhá ar fáil; níor bheith ar fáil leis an t-íomhá
- Tá an chúiseáil a bhí ag cur iad (mar 121 frame) agus tá an cinníocht ar fáil i gceart i dtír an Gaeilge i nGhealáin README

## Ceadúnas & Creidtí

[MIT](../../../LICENSE); agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí agus an t-áirdean de dhátaí

---

Le haghaidh tuilleadh sonraí, grianghraifí scáileán agus doiciméadú iomlán, féach an [Cluiche Aistriúcháin Shínis Simplified README](../../../README.md)

