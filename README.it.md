[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Italiano** · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Suite di workflow ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Raccolta di workflow ComfyUI realmente testati su un portatile da 12 GB di VRAM: 2 text-to-image e 3 text-to-video, usando solo i nodi core di ComfyUI — nessun nodo custom: scarica i modelli e importa il JSON.

## Funzionalità principali

- 01 Z-Image Turbo Quality: 1024² → ingrandimento latente → RealESRGAN 4× → 3072², ~57 s/immagine misurati
- 02 Z-Image Turbo Fast: output diretto 1024² per bozze di composizione, ~24 s/immagine
- 03/04/05 Wan2.2 TI2V-5B: 720p/20 passi ~8 min, 480p/16 passi ~3 min 40 s, 720p/6 passi + Turbo LoRA ~3 min 25 s
- Predefinito text→video; rimuovi il bypass di LoadImage per image→video. Decodifica VAE a riquadri riduce la VRAM
- Script di download riprendibile e tempi misurati sul campo (non stime)

## Avvio rapido

Scaricare i modelli: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB da ModelScope, riprendibile).
Copia i JSON da `workflows/` in `<ComfyUI>/user/default/workflows/`, aggiorna l'interfaccia e apri da Workflow → Browse Workflows.
Per T2I modifica il prompt positivo; per T2V descrivi anche il movimento della camera (es. «lenta panning orizzontale»).
Per image→video premi Ctrl+B su LoadImage nel gruppo « 图生视频 » per togliere il bypass e carica un fotogramma iniziale.

## Requisiti

ComfyUI 0.34.0+, 12 GB VRAM (8 GB per modalità rapide/bassa risoluzione), 32 GB RAM consigliati, ~35 GB disco; Windows / Linux.

## Note

- A 720p / 20 passi la RAM di sistema è più critica della VRAM; carenza di RAM può bloccare l'intera macchina.
- Le configurazioni non eseguibili (es. 121 fotogrammi) sono segnalate onestamente in fondo al README cinese completo.

## Licenza e crediti

[MIT](LICENSE); i diritti dei modelli appartengono ai rispettivi autori, vedi NOTICE e docs/models.md.

---

Per dettagli completi, screenshot e note tecniche, consultare [Documentazione completa in cinese](README.md)
