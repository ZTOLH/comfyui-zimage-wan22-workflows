[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Paquete de flujos ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Colección de flujos de ComfyUI probados en un portátil con 12 GB de VRAM: 2 de texto a imagen y 3 de texto a vídeo, usando solo nodos nucleares de ComfyUI. Sin nodos personalizados: descarga los modelos e importa el JSON.

## Funciones principales

- 01 Z-Image Turbo Quality: 1024² → ampliación latente → RealESRGAN 4× → 3072², ~57 s/imagen medidos
- 02 Z-Image Turbo Fast: salida directa 1024² para borradores de composición, ~24 s/imagen
- 03/04/05 Wan2.2 TI2V-5B: 720p/20 pasos ~8 min, 480p/16 pasos ~3 min 40 s, 720p/6 pasos + Turbo LoRA ~3 min 25 s
- Por defecto texto→vídeo; desactiva el bypass de LoadImage para imagen→vídeo. Decodificación VAE por teselas reduce VRAM
- Incluye script de descarga reanudable y tiempos realmente medidos (no estimados)

## Inicio rápido

Descargar modelos: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB desde ModelScope, reanudable).
Copia los JSON de `workflows/` a `<ComfyUI>/user/default/workflows/`, actualiza la interfaz y ábrelos en Workflow → Browse Workflows.
Para T2I edita el prompt positivo; para T2V describe también el movimiento de cámara (p. ej. «deslizamiento lateral lento»).
Para imagen→vídeo, pulsa Ctrl+B sobre LoadImage en el grupo «图生视频» para quitar el bypass y sube un fotograma inicial.

## Requisitos

ComfyUI 0.34.0+, 12 GB VRAM (8 GB sirve para modos rápidos/baja resolución), 32 GB RAM recomendados, ~35 GB disco; Windows / Linux.

## Notas

- A 720p / 20 pasos la RAM del sistema es más crítica que la VRAM; quedarse sin RAM puede congelar el equipo.
- Las configuraciones que no pudieron ejecutarse (p. ej. 121 fotogramas) se documentan con honestitud al final del README chino completo.

## Licencia y créditos

[MIT](LICENSE); los modelos pertenecen a sus respectivos autores, ver NOTICE y docs/models.md.

---

Para detalles completos, capturas y notas técnicas, consulte [Documentación completa en chino](README.md)
