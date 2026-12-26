[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · **Português** · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Conjunto de fluxos ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Coleção de fluxos ComfyUI testados de verdade em um notebook com 12 GB de VRAM: 2 texto→imagem e 3 texto→vídeo, usando apenas os nós nativos do ComfyUI — sem pacotes custom, baixe os modelos e importe o JSON.

## Recursos principais

- 01 Z-Image Turbo Quality: 1024² → ampliação latente → RealESRGAN 4× → 3072², ~57 s/imagem medidos
- 02 Z-Image Turbo Fast: saída direta 1024² para rascunhos de composição, ~24 s/imagem
- 03/04/05 Wan2.2 TI2V-5B: 720p/20 passos ~8 min, 480p/16 passos ~3 min 40 s, 720p/6 passos + Turbo LoRA ~3 min 25 s
- Padrão texto→vídeo; desative o bypass do LoadImage para imagem→vídeo. Decodificação VAE em blocos reduz o uso de VRAM
- Script de download com retomada e tempos realmente medidos (não estimativas)

## Início rápido

Baixar modelos: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB do ModelScope, com retomada).
Copie os JSON de `workflows/` para `<ComfyUI>/user/default/workflows/`, atualize a interface e abra em Workflow → Browse Workflows.
Para T2I edite o prompt positivo; para T2V descreva também o movimento de câmera (ex.: «deslizamento lateral lento»).
Para imagem→vídeo, desative o bypass de LoadImage no grupo « 图生视频 » com Ctrl+B e envie um primeiro quadro.

## Requisitos

ComfyUI 0.34.0+, 12 GB de VRAM (8 GB serve para modos rápidos/baixa resolução), 32 GB de RAM recomendados, ~35 GB em disco; Windows / Linux.

## Observações

- Em 720p / 20 passos a RAM do sistema fica mais crítica que a VRAM; falta de RAM pode travar a máquina inteira.
- Configurações que não rodaram (ex.: 121 quadros) são documentadas com honestidade no fim do README chinês completo.

## Licença e créditos

[MIT](../../../LICENSE); os direitos dos modelos pertencem a seus respectivos autores, veja NOTICE e docs/models.md.

---

Para detalhes completos, capturas de tela e notas técnicas, consulte [Documentação completa em chinês](../../../README.md)
