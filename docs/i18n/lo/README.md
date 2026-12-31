[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ComfyUI Workflow Suite · Z-Image Turbo T2I + Wan2.2 5B T2V

ຄໍເລັກຊັນຂອງ ComfyUI workflows ທົດສອບຕົວຈິງຢູ່ໃນແລັບທັອບ VRAM 12 GB: 2 text-to-image + 3 text-to-video workflows using only ComfyUI core nodes — node custom packs, just download the model and import the JSON.

## ຄຸນລັກສະນະ

- 01 Z-Image Turbo Quality: 10242 → laten 1.5× → resample → RealESRGAN 4× → 30722, ~57 s / ຮູບພາບທີ່ຖືກວັດແທກ
- 02 Z-Image Turbo Fast: ໂດຍກົງ 10242 ສໍາ ລັບຮ່າງການປະກອບ, ~ 24 ວິນາທີ / ຮູບພາບທີ່ຖືກວັດແທກ
- 03/04/05 Wan2.2 ວິດີໂອ TI2V-5B: 720p / 20 ຂັ້ນຕອນ ~ 8 ນາທີ, 480p / 16 ຂັ້ນຕອນ ~ 3 ນາທີ 40 ວິນາທີ, 720p / 6 ຂັ້ນຕອນ + Turbo LoRA ~ 3 ນາທີ 25 ວິນາ
- ຂໍ້ຄວາມກັບວີດີໂອໂດຍຄ່າເລີ່ມຕົ້ນ; ຍົກເລີກ LoadImage ເພື່ອປ່ຽນໄປເປັນຮູບພາບກັບວິດີໂອ. ການປົດລະຫັດ VAE ທີ່ເຮັດດ້ວຍແຜ່ນເຮັດໃຫ້ການໃຊ້ VRAM ຫຼຸດລົງ
- ປະກອບມີແບບຟອມການດາວໂຫລດແບບຟອມແລະເວລາທີ່ຖືກວັດແທກຕົວຈິງ (ບໍ່ແມ່ນການຄາດຄະເນ)

## ເລີ່ມຕົ້ນໄວ

ດາວໂຫລດຮູບແບບ: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~ 35 GB ຈາກ ModelScope, ສາມາດຟື້ນຟູໄດ້).
ສໍາເນົາເອກະສານ JSON ຈາກ `workflows/` ເຂົ້າໄປໃນ `<ComfyUI>/user/default/workflows/`, ປັບປຸງ UI ເວັບແລະເປີດຜ່ານ Workflow → Browse Workflows.
ສໍາ ລັບ T2I ພຽງແຕ່ດັດແກ້ ຄໍາ ແນະ ນໍາ ທີ່ເປັນບວກ; ສໍາ ລັບT2V ຍັງອະທິບາຍການເຄື່ອນໄຫວຂອງກ້ອງ (ຕົວຢ່າງ: 'ເລັ່ງຄ່ອຍໆທາງລຸ່ມ').
ສໍາລັບຮູບຕໍ່ວີດີໂອ, ກົດ Ctrl+B ໃສ່ LoadImage ໃນກຸ່ມ 'ຮູບຕໍ່ວິດີໂອ' ເພື່ອຍົກເລີກມັນແລະອັບໂຫລດກອບທໍາອິດ.

## ຄວາມຕ້ອງການ

ComfyUI 0.34.0+, 12 GB VRAM (8 GB ເຮັດວຽກ ສໍາ ລັບຄວາມໄວ / ຄວາມລະອຽດຕ່ ໍາ), 32 GB RAM ແນະ ນໍາ, ~ 35 GB ແຜ່ນ; Windows ຫຼື Linux.

## ບັນທຶກ

- ໃນ 720p / 20 ຂັ້ນຕອນລະບົບ RAM ແມ່ນແຫນ້ນກວ່າ VRAM; RAM ທີ່ບໍ່ພຽງພໍສາມາດກັກເຄື່ອງທັງ ຫມົດ.
- ການຕັ້ງຄ່າທີ່ບໍ່ສາມາດແລ່ນໄດ້ (ເຊັ່ນ: 121 ກອບ) ແມ່ນຖືກບັນທຶກໄວ້ຢ່າງຈິງໃຈໃນຕອນທ້າຍຂອງ README ຂອງຈີນ.

## ໃບອະນຸຍາດ & ກູ້ຢືມ

[MIT] ((LICENSE); ສິດທິປະລິມານແບບແມ່ນຂອງຜູ້ເຜີຍແຜ່ຂອງພວກເຂົາ, ເບິ່ງ NOTICE ແລະ docs/models.md.

---

ສໍາລັບລາຍລະອຽດເພີ່ມເຕີມ, ຮູບພາບຈໍແລະເອກະສານທີ່ເຕັມໄປດ້ວຍ, ເບິ່ງ [README ຈີນທີ່ງ່າຍດາຍເຕັມ](../../../README.md)

