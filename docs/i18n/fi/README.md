[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI-työnkulkupaketti · Z-Image Turbo T2I + Wan2.2 5B T2V

Kokoelma ComfyUI-työnkulkuja, jotka on tosiasiallisesti testattu 12 Gt VRAM:n kannettavalla: 2 text-to-image + 3 text-to-video vain ComfyUI-ydinsolmuilla — ei mukautettuja solmupaketteja, riittää ladata mallit ja tuoda JSON.

## Pääominaisuudet

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², mitattu ~57 s/kuva
- 02 Z-Image Turbo Fast: suora 1024² sommitelmaluonnoksiin, mitattu ~24 s/kuva
- 03/04/05 Wan2.2 TI2V-5B -videot: 720p/20 askelta ~8 min, 480p/16 askelta ~3 min 40 s, 720p/6 askelta + Turbo LoRA ~3 min 25 s
- Oletuksena text-to-video; poista LoadImage-ohitus image-to-videoa varten. Ruudukoitu VAE-purku vähentää VRAM-käyttöä
- Sisältää jatkettavan mallinlatausskriptin ja todellisia mitattuja aikoja (ei arvioita)

## Pikakäynnistys

Lataa mallit: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 Gt ModelScopesta, jatkettavissa).
Kopioi JSON-tiedostot `workflows/`-kansiosta kohteeseen `<ComfyUI>/user/default/workflows/`, päivitä verkkokäyttöliittymä ja avaa polusta Workflow → Browse Workflows.
T2I:ssä riittää positiivisen kehotteen muokkaus; T2V:ssä kuvaile myös kameran liike (esim. 'slow horizontal pan').
Image-to-videoa varten paina Ctrl+B LoadImage-solmussa ryhmässä 'image-to-video', poista ohitus ja lataa ensimmäinen ruutu.

## Järjestelmävaatimukset

ComfyUI 0.34.0+, 12 Gt VRAM (8 Gt riittää nopeille/matalaresoluutioisille), 32 Gt RAM suositellaan, ~35 Gt levyä; Windows tai Linux.

## Huomautukset

- 720p / 20 askeleen kohdalla järjestelmämuisti on tiukemmalla kuin VRAM; riittämätön RAM voi jäädyttää koko koneen.
- Ajoon epäonnistuneet kokoonpanot (esim. 121 ruutua) on rehellisesti dokumentoitu kiinankielisen README:n lopussa.

## Lisenssi ja kiitokset

[MIT](../../../LICENSE); mallien tekijänoikeudet kuuluvat niiden julkaisijoille, katso NOTICE ja docs/models.md.

---

Kaikki yksityiskohdat, kuvakaappaukset ja tekniset muistiinpanot löytyvät tiedostosta [Täydellinen kiinankielinen dokumentaatio](../../../README.md)

