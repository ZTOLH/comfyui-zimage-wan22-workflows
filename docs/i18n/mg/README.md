[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Fampahalalam-baovana ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Ny fahatongavana maha-ny fahatongavana ComfyUI dia nandritra ny fahatongavana maha-ny fahalalam-baovana anaty ny 12 GB VRAM: 2 fahatongavana maha-ny fahalalam-baovana + 3 fahatongavana maha-ny fahalalam-baovana, nandritra ny fahatongavana maha-ny fahalalam-baovana, dia nandritra ny fahatongavana maha-ny fahalalam-baovana, dia nandritra ny fahatongavana maha-ny fahalalam-baovana.

## Endri-javatra

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072², ~57 s/image measured
- 02 Z-Image Turbo Fast: direct 1024² pour les brouillons de composition, ~24 s/image measured
- 03/04/05 Wan2.2 TI2V-5B videos: 720p/20 steps ~8 min, 480p/16 steps ~3 min 40 s, 720p/6 steps + Turbo LoRA ~3 min 25 s
- Text-to-video par défaut; débarrassez-vous de LoadImage pour passer à image-to-video. Décodage VAE en tuiles réduit l'utilisation de VRAM
- Comprend un script de téléchargement de modèle interrompable et des temps mesurés réels (pas d'estimations)

## Manomboka haingana

Télécharger les modèles: ZTP*Z (~35 GB depuis ModelScope, téléchargeable en continu).
Copiez les fichiers JSON depuis `workflows/` vers `<ComfyUI>/user/default/workflows/`, actualisez l'interface web et ouvrez via Workflow → Browse Workflows.
Pour T2I, modifiez simplement la promesse positive; pour T2V, décrivez aussi le mouvement de la caméra (ex. 'pan horizontal lent').
Pour image-to-video, appuyez sur Ctrl+B sur LoadImage dans le groupe 'image-to-video' pour désactiver ce composant et téléchargez une première frame.

## Fepetra takiana

ComfyUI 0.34.0+, 12 GB VRAM (8 GB fonctionne pour les images rapides/à faible résolution), 32 GB RAM recommandé, ~35 GB de disque; Windows ou Linux.

## Fanamarihana

- À 720p / 20 étapes, la mémoire RAM est plus serrée que la VRAM; une mémoire RAM insuffisante peut figer l'ensemble du système.
- Les configurations qui n'ont pas pu s'exécuter (ex. 121 frames) sont documentées honnêtement à la fin du README en chinois.

## Fahazoan-dàlana sy trosa

[MIT](../../../LICENSE); ny fahatongavana ny model dia nandritra ny maha-izay, dia nandritra ny NOTICE ary docs/models.md.

---

Raha mila tsipiriany bebe kokoa, sary sy antontan-taratasy feno dia jereo ny [Famakiana feno amin'ny teny sinoa tsotra](../../../README.md)

