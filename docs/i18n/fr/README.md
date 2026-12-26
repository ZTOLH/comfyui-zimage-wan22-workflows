[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · **Français** · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Suite de workflows ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Collection de workflows ComfyUI réellement testés sur un portable de 12 Go de VRAM : 2 texte→image et 3 texte→vidéo, uniquement avec les nœuds natifs ComfyUI. Aucun pack de nœuds custom : téléchargez les modèles et importez le JSON.

## Fonctionnalités principales

- 01 Z-Image Turbo Quality : 1024² → agrandissement latent → RealESRGAN 4× → 3072², ~57 s/image mesurées
- 02 Z-Image Turbo Fast : sortie directe 1024² pour esquisser la composition, ~24 s/image
- 03/04/05 Wan2.2 TI2V-5B : 720p/20 pas ~8 min, 480p/16 pas ~3 min 40 s, 720p/6 pas + Turbo LoRA ~3 min 25 s
- Texte→vidéo par défaut ; désactivez le bypass de LoadImage pour image→vidéo. Décodage VAE par tuiles pour économiser la VRAM
- Script de téléchargement reprenable et durées réellement mesurées (pas d'estimations)

## Démarrage rapide

Télécharger les modèles : `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 Go depuis ModelScope, reprenable).
Copiez les JSON de `workflows/` dans `<ComfyUI>/user/default/workflows/`, actualisez l'interface et ouvrez via Workflow → Browse Workflows.
Pour T2I modifiez le prompt positif ; pour T2V décrivez aussi le mouvement de caméra (ex. « panoramique latéral lent »).
Pour image→vidéo, levez le bypass de LoadImage dans le groupe « 图生视频 » avec Ctrl+B et importez une première image.

## Prérequis

ComfyUI 0.34.0+, 12 Go de VRAM (8 Go pour les modes rapides/basse résolution), 32 Go de RAM conseillés, ~35 Go disque ; Windows / Linux.

## Notes

- À 720p / 20 pas, la RAM système est plus sollicitée que la VRAM ; un manque de RAM peut figer la machine.
- Les configurations non fonctionnelles (ex. 121 images) sont signalées honnêtement à la fin du README chinois complet.

## Licence et crédits

[MIT](../../../LICENSE) ; les modèles restent la propriété de leurs auteurs, voir NOTICE et docs/models.md.

---

Pour tous les détails, captures et notes techniques, voir [Documentation complète en chinois](../../../README.md)
