[简体中文](README.md) · [English](README.en.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Русский](README.ru.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Italiano](README.it.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md) · [Nigerian Pidgin](README.pcm.md) · [مصرى](README.ar.md) · [मराठी](README.mr.md) · [Tiếng Việt](README.vi.md) · [తెలుగు](README.te.md) · [Kiswahili](README.sw.md) · [Hausa](README.ha.md) · [Türkçe](README.tr.md) · [لہندا پنجابی](README.pa.md) · [தமிழ்](README.ta.md) · [粵語](README.yue.md) · [吳語](README.wuu.md) · [فارسی (ایران)](README.fa.md) · [ไทย](README.th.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Suomi](README.fi.md) · [Norsk bokmål](README.nb.md) · **Ελληνικά** · [עברית](README.he.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Български](README.bg.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.tl.md) · [မြန်မာဘာသာ](README.my.md) · [ភាសាខ្មែរ](README.km.md) · [नेपाली](README.ne.md) · [മലയാളം](README.ml.md) · [Azərbaycan](README.az.md) · [Oʻzbekcha](README.uz.md) · [繁體中文](README.zh-TW.md)

# Συλλογή ροών εργασίας ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Συλλογή ροών ComfyUI πραγματικά δοκιμασμένων σε φορητό υπολογιστή με 12 GB VRAM: 2 text-to-image + 3 text-to-video με αποκλειστικά βασικούς κόμβους ComfyUI — χωρίς πακέτα προσαρμοσμένων κόμβων, απλώς κατεβάστε τα μοντέλα και εισαγάγετε τα JSON.

## Κύρια χαρακτηριστικά

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → resample → RealESRGAN 4× → 3072², ~57 s/εικόνα μετρημένα
- 02 Z-Image Turbo Fast: απευθείας 1024² για σχεδιασμούς σύνθεσης, ~24 s/εικόνα μετρημένα
- 03/04/05 βίντεο Wan2.2 TI2V-5B: 720p/20 βήματα ~8 λεπτά, 480p/16 βήματα ~3 λεπτά 40 s, 720p/6 βήματα + Turbo LoRA ~3 λεπτά 25 s
- Εξ ορισμού text-to-video· απενεργοποιήστε την παράκαμψη LoadImage για image-to-video. Η πλακιδωτή αποκωδικοποίηση VAE μειώνει τη χρήση VRAM
- Περιλαμβάνει επαναληπτικό σενάριο λήψης μοντέλων και πραγματικά μετρημένους χρόνους (όχι εκτιμήσεις)

## Γρήγορη εκκίνηση

Κατεβάστε μοντέλα: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB από ModelScope, με δυνατότητα συνέχισης).
Αντιγράψτε τα JSON από `workflows/` στο `<ComfyUI>/user/default/workflows/`, ανανεώστε το περιβάλλον και ανοίξτε μέσω Workflow → Browse Workflows.
Για T2I αρκεί η επεξεργασία του θετικού prompt· για T2V περιγράψτε και την κίνηση της κάμερας (π.χ. 'slow horizontal pan').
Για image-to-video πατήστε Ctrl+B στο LoadImage της ομάδας 'image-to-video' για άρση παράκαμψης και μεταφόρτωση πρώτου καρέ.

## Απαιτήσεις συστήματος

ComfyUI 0.34.0+, 12 GB VRAM (8 GB επαρκεί για γρήγορες/χαμηλές αναλύσεις), 32 GB RAM προτείνονται, ~35 GB δίσκος· Windows ή Linux.

## Σημειώσεις

- Στα 720p / 20 βήματα η μνήμη συστήματος είναι πιο στενή από το VRAM· ανεπαρκής RAM μπορεί να παγώσει όλη τη μηχανή.
- Ρυθμίσεις που δεν εκτελέστηκαν (π.χ. 121 καρέ) τεκμηριώνονται ειλικρινά στο τέλος του κινεζικού README.

## Άδεια και ευχαριστίες

[MIT](LICENSE)· τα πνευματικά δικαιώματα των μοντέλων ανήκουν στους αντίστοιχους εκδότες, δείτε NOTICE και docs/models.md.

---

Για όλες τις λεπτομέρειες, στιγμιότυπα και τεχνικές σημειώσεις, δείτε [Πλήρης τεκμηρίωση στα κινεζικά](README.md)

