[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# ชุดเวิร์กโฟลว์ ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

ชุดเวิร์กโฟลว์ ComfyUI ที่ทดสอบจริงบนแล็ปท็อป VRAM 12 GB: 2 ข้อความ-เป็น-ภาพ + 3 ข้อความ-เป็น-วิดีโอ โดยใช้เฉพาะโหนดหลักของ ComfyUI ไม่ต้องติดตั้งแพ็กโหนดเสริม แค่ดาวน์โหลดโมเดลและนำเข้า JSON

## ฟีเจอร์หลัก

- 01 Z-Image Turbo Quality: 1024² → latent 1.5× → resample → RealESRGAN 4× → 3072² วัดได้ ~57 s/ภาพ
- 02 Z-Image Turbo Fast: ตรงไป 1024² สำหรับร่างองค์ประกอบ วัดได้ ~24 s/ภาพ
- 03/04/05 วิดีโอ Wan2.2 TI2V-5B: 720p/20 ขั้น ~8 นาที, 480p/16 ขั้น ~3 นาที 40 s, 720p/6 ขั้น + Turbo LoRA ~3 นาที 25 s
- ค่าเริ่มต้นเป็นข้อความ-เป็น-วิดีโอ สำหรับภาพ-เป็น-วิดีโอให้ยกเลิก bypass ของ LoadImage การถอดรหัส VAE แบบแบ่งชิ้นช่วยลดการใช้ VRAM
- มีสคริปต์ดาวน์โหลดโมเดลที่ทำต่อได้และเวลาที่วัดจริง (ไม่ใช่ประมาณการ)

## เริ่มต้นอย่างรวดเร็ว

ดาวน์โหลดโมเดล: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB จาก ModelScope ทำต่อได้)
คัดลอกไฟล์ JSON จาก `workflows/` ไป `<ComfyUI>/user/default/workflows/` รีเฟรชเว็บ UI แล้วเปิดผ่าน Workflow → Browse Workflows
สำหรับ T2I แก้ positive prompt อย่างเดียว สำหรับ T2V ให้บรรยายการเคลื่อนไหวของกล้องด้วย (เช่น 'slow horizontal pan')
สำหรับภาพ-เป็น-วิดีโอ กด Ctrl+B ที่ LoadImage ในกลุ่ม 'image-to-video' เพื่อยกเลิก bypass แล้วอัปโหลดเฟรมแรก

## ความต้องการของระบบ

ComfyUI 0.34.0+, VRAM 12 GB (โหมดเร็ว/ความละเอียดต่ำใช้ 8 GB ได้), แนะนำ RAM 32 GB, ดิสก์ ~35 GB; Windows หรือ Linux

## ข้อควรระวัง

- ที่ 720p / 20 ขั้น RAM ของระบบตึงกว่า VRAM หาก RAM ไม่พออาจทำให้เครื่องค้างทั้งหมด
- การตั้งค่าที่รันไม่ได้ (เช่น 121 เฟรม) บันทึกไว้อย่างตรงไปตรงมาท้าย README ภาษาจีน

## ใบอนุญาตและเครดิต

[MIT](../../../LICENSE); ลิขสิทธิ์โมเดลเป็นของผู้เผยแพร่แต่ละราย ดู NOTICE และ docs/models.md

---

ดูรายละเอียด ภาพหน้าจอ และหมายเหตุทางเทคนิคได้ที่ [เอกสารภาษาจีนฉบับเต็ม](../../../README.md)

