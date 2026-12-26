[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Igitabo cy'ibikorwa bya ComfyUI cyageragejwe kuri mudasobwa ya VRAM ifite 12 GB: 2 inyandiko ku ishusho + 3 inyandiko kuri videwo zikoresha gusa imikorere y'ingenzi ya ComfyUI ⁇ nta miganda yimikorere yihariye, kandaho ingero maze ucire JSON.

## Imirimo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image
- 02 Z-Image Turbo Fast: 10242 y'umwimerere w'ibikoresho, ~ 24 s/imashusho
- 03/04/05 Wan2.2 TI2V-5B amashusho: 720p/20 intambwe ~8 min, 480p/16 intambwe ~3 min 40 s, 720p/6 intambwe + Turbo LoRA ~3 min 25 s
- Byumvikanisha ko ari ubutumwa bugufi, utanga amafoto y'ibishushanyo (LoadImage) kugira ngo ujye kuri videwo.
- Rikubiyemo inyandiko yo gukuramo imodoka ishobora kongera gukorwa n'ibihe byukuri byagereranywa (ntibisanzwe)

## Gutangira vuba

Uburyo bwo gukuramo: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ya ModelScope, ishobora kongera gutangwa).
Kopi ya dosiye za JSON kuva kuri `workflows/` kugera kuri `<ComfyUI>/user/default/workflows/`, ushyireho interineti y'urubuga hanyuma uzibure ukoresheje Workflow → Browse Workflows.
Ku T2I, ujye uhindura gusa inyandiko y'ibanze; ku T2V kandi wandike ingendo za kamera (urugero "impande yo mu rwego rwo hejuru itinda").
Kugira ngo ubone ishusho kuri videwo, kanda Ctrl+B kuri LoadImage mu itsinda 'ishusho kuri video' kugira ngo uyireke maze uherereze ifoto ya mbere.

## Ibyo usabwa

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ikora ku buryo bwihuse/bufite ubushobozi buke), 32 GB RAM ihamagarirwa, disiki ya ~ 35 GB; Windows cyangwa Linux.

## Ibimenyetso

- Ku ntambwe 720p / 20, RAM ya sisitemu irakomeye kuruta VRAM; RAM idakwiye ishobora gutuma imashini yose icika.
- Imiterere idashobora gukora (urugero, imiterere 121) igaragazwa neza mu mpera z'igitabo cya ReadME cyo mu Bushinwa.

## Imirimo y'ubucuruzi

[MIT](../../../LICENSE); uburenganzira bw'umwimerere ni ubw'abanditsi babo, reba AMAKURU n'ibitabo/imideli.md.

---

Niba ushaka ibindi bisobanuro, amashusho ya screenshot n'inyandiko yuzuye, reba [Gusoma mu rurimi rw'igishinwa cyoroheje](../../../README.md)

