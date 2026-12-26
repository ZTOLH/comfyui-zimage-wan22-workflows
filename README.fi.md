[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · **Suomi** · [Norsk bokmål](README.nb.md) · [Ελληνικά](README.el.md) · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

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

[MIT](LICENSE); mallien tekijänoikeudet kuuluvat niiden julkaisijoille, katso NOTICE ja docs/models.md.

---

Kaikki yksityiskohdat, kuvakaappaukset ja tekniset muistiinpanot löytyvät tiedostosta [Täydellinen kiinankielinen dokumentaatio](README.md)

