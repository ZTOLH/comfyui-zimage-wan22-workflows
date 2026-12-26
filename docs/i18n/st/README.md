[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Pokello ea phallo ea mosebetsi oa ComfyUI e hlile e lekoa ka laptop ea 12 GB VRAM: 2 text-to-image + 3 text-to -video workflows e sebelisang feela li-node tsa mantlha tsa ComfyUI ⁇ ha ho na liphutheloana tsa tloaelo tsa node, jarolla feela mehlala ebe u kenya JSON.

## Likarolo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image measured
- 02 Z-Image Turbo Fast: ka ho toba 10242 bakeng sa meralo ea sebopeho, ~ 24 s/image e lekantsoeng
- 03/04/05 Wan2.2 TI2V-5B livideo: 720p/20 mehato ~8 mets, 480p/16 mehato ~3 mets 40s, 720p/6 mehato + Turbo LoRA ~3 mets 25s
- Text-to-video ka ho sa feleng; tlohela LoadImage ho ea ho setšoantšo-to-video. Tiled VAE decoding e fokotsa tšebeliso ea VRAM
- E kenyelletsa mokhoa oa ho jarolla mohlala o ka phetoang hape le linako tsa sebele tse lekantsoeng (eseng likhakanyo)

## Qala ka Potlako

Downloading dikai: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ho tloha ModelScope, resumable).
Kopitsa lifaele tsa JSON ho tloha `workflows/` ho ea ho `<ComfyUI>/user/default/workflows/`, nchafatsa UI ea webo ebe u bula ka Workflow → Browse Workflows.
Bakeng sa T2I feela hlophisa e ntle qoso; bakeng sa T2V hape hlalosa khamera motsamao (mohlala, "motsotsoana sekhutlo se otlolohileng").
Bakeng sa setšoantšo ho video, tobetsa Ctrl+B ka LoadImage sehlopheng sa 'setšoantšo ho video' ho e tlohela le ho kenya foreimi ea pele.

## Litlhoko

ComfyUI 0.34.0+, 12 GB VRAM (8 GB e sebetsa bakeng sa lebelo le tlaase), 32 GB RAM e khothalletsoang, ~ 35 GB disk; Windows kapa Linux.

## Litokomane

- Ka 720p / 20 mehato tsamaiso RAM e thata ho feta VRAM; ha ho lekaneng RAM ka freeze mochine kaofela.
- Litlhophiso tse ileng tsa hloleha ho sebetsa (mohlala, liforeimi tse 121) li tlalehiloe ka botšepehi qetellong ea README ea China.

## Laesense & Likoloto

[MIT](../../../LICENSE); litokelo tsa mohlala ke tsa baphatlalatsi ba tsona, bona NOTICE le docs/models.md.

---

Bakeng sa lintlha tse eketsehileng, litšoantšo tsa skrini le litokomane tse feletseng, sheba [README e Feletseng ea Sechaena se Bonolo](../../../README.md)

