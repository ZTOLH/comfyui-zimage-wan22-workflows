[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · **Čeština** · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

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

[MIT](LICENSE); autorská práva k modelům náleží jejich vydavatelům, viz NOTICE a docs/models.md.

---

Podrobnosti, snímky obrazovky a technické poznámky najdete v [Úplná čínská dokumentace](README.md)

