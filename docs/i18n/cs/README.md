[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Sada workflow ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Kolekce workflow ComfyUI skutečně otestovaných na notebooku s 12 GB VRAM: 2 text-to-image + 3 text-to-video s použitím výhradně jádrových uzlů ComfyUI — bez balíčků vlastních uzlů, stačí stáhnout modely a importovat JSON.

## Hlavní funkce

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², naměřeno ~57 s/obrázek
- 02 Z-Image Turbo Fast: přímo 1024² pro koncepční návrhy, naměřeno ~24 s/obrázek
- 03/04/05 videa Wan2.2 TI2V-5B: 720p/20 kroků ~8 min, 480p/16 kroků ~3 min 40 s, 720p/6 kroků + Turbo LoRA ~3 min 25 s
- Ve výchozím nastavení text-to-video; zrušením bypassu LoadImage přepnete na image-to-video. Dělené dekódování VAE snižuje nároky na VRAM
- Obsahuje obnovitelné skripty pro stahování modelů a skutečně naměřené časy (nikoli odhady)

## Rychlý start

Stáhněte modely: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB z ModelScope, s možností obnovení).
Zkopírujte soubory JSON z `workflows/` do `<ComfyUI>/user/default/workflows/`, obnovte webové rozhraní a otevřete přes Workflow → Browse Workflows.
Pro T2I stačí upravit pozitivní prompt; pro T2V popište i pohyb kamery (např. 'slow horizontal pan').
Pro image-to-video stiskněte Ctrl+B na LoadImage ve skupině 'image-to-video', zrušte bypass a nahrajte první snímek.

## Systémové požadavky

ComfyUI 0.34.0+, 12 GB VRAM (8 GB stačí pro rychlé/nízkorozliškové režimy), doporučeno 32 GB RAM, ~35 GB disku; Windows nebo Linux.

## Poznámky

- Při 720p / 20 krocích je systémová paměť náročnější než VRAM; nedostatek RAM může zmrazit celý počítač.
- Konfigurace, které se nepodařilo spustit (např. 121 snímků), jsou poctivě zdokumentovány na konci čínského README.

## Licence a poděkování

[MIT](../../../LICENSE); autorská práva k modelům náleží jejich vydavatelům, viz NOTICE a docs/models.md.

---

Podrobnosti, snímky obrazovky a technické poznámky najdete v [Úplná čínská dokumentace](../../../README.md)

