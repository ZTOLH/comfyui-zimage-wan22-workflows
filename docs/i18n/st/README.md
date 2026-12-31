[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

Pokello ea ComfyUI workflows e hlile e lekoa ho laptop ea 12 GB VRAM: 2 text-to-image + 3 text-to-video workflows e sebelisa feela ComfyUI core node - ha ho na liphutheloana tsa node tse tloaelehileng, feela khoasolla mehlala le ho kenya JSON.

## Likarolo

- 01 Z-Image Turbo Quality: 10242 → latent 1.5× → resample → RealESRGAN 4× → 30722, ~57 s/image e lekantsoeng
- 02 Z-Image Turbo Fast: direct 10242 bakeng sa meralo ea moralo, ~ 24 s / setšoantšo se lekantsoeng
- 03/04/05 Wan2.2 TI2V-5B livideo: 720p / 20 mehato ~ 8 metsotso, 480p / 16 mehato ~ 3 metsotso e 40 s, 720p / 6 mehato + Turbo LoRA ~ 3 metsotso 25 s
- Ho fetolela mongolo ho video ka boiketsetso; tlosa LoadImage ho fetohela setšoantšong ho ea video. Ho kh'outa VAE e nang le lithaelese ho fokotsa tšebeliso ea VRAM
- E akarelletsa resumable ea mohlala jarolla ngotsoeng le sebele lekanya timings (eseng likhakanyo)

## Qala ka Potlako

Download dikai: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ho tloha ModelScope, resumable).
Kopitsa lifaele tsa JSON ho tloha `workflows/` ho ea ho `<ComfyUI>/user/default/workflows/`, khatholla web UI 'me u bule ka Workflow → Browse Workflows.
Bakeng sa T2I fetola feela molaetsa o nepahetseng; bakeng sa T2V hlalosa le motsamao oa khamera (mohlala, 'potoloho e liehang ea sekhutlo').
Bakeng sa ho fetola setšoantšo hore e be video, tobetsa Ctrl+B ho LoadImage sehlopheng sa 'image-to-video' ho e tlohela le ho kenya foreimi ea pele.

## Litlhoko

ComfyUI 0.34.0+, 12 GB VRAM (8 GB e sebetsa bakeng sa li-res tse potlakileng / tse tlase), 32 GB RAM e khothalletsoang, ~ 35 GB disk; Windows kapa Linux.

## Litokomane

- Ka 720p / 20 mehato ea tsamaiso RAM e thata ho feta VRAM; RAM e sa lekaneng e ka emisa mochine oohle.
- Litlhophiso tse sa atlehang ho sebetsa (mohlala, liforeimi tse 121) li tlalehiloe ka botšepehi qetellong ea README ea China.

## Laesense & Likoloto

[MIT](../../../LICENSE); litokelo tsa molao tsa mohlala ke tsa baphatlalatsi ba bona, bona Tsebiso le docs/models.md.

---

Bakeng sa lintlha tse eketsehileng, litšoantšo tsa skrini le litokomane tse feletseng, sheba [README e Feletseng ea Sechaena se Bonolo](../../../README.md)

