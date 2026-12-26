[简体中文](../../../README.md) · [English](../en/README.md) · [한국어](../ko/README.md) · [日本語](../ja/README.md) · [Русский](../ru/README.md) · [Español](../es/README.md) · [Français](../fr/README.md) · [Deutsch](../de/README.md) · [Português](../pt/README.md) · [Italiano](../it/README.md) · [全部 149 种语言 →](../LANGUAGES.md)

# Bộ quy trình ComfyUI · Z-Image Turbo T2I + Wan2.2 5B T2V

Bộ quy trình ComfyUI đã thử nghiệm thực tế trên laptop 12 GB VRAM: 2 văn bản-sang-ảnh + 3 văn bản-sang-video chỉ dùng nút lõi ComfyUI — không cần gói nút tùy biến, chỉ tải mô hình và nhập JSON.

## Tính năng chính

- 01 Z-Image Turbo Quality: 1024² → latent 1,5× → lấy mẫu lại → RealESRGAN 4× → 3072², đo được ~57 s/ảnh
- 02 Z-Image Turbo Fast: trực tiếp 1024² cho bản nháp bố cục, đo được ~24 s/ảnh
- 03/04/05 Video Wan2.2 TI2V-5B: 720p/20 bước ~8 phút, 480p/16 bước ~3 phút 40 s, 720p/6 bước + Turbo LoRA ~3 phút 25 s
- Mặc định văn bản-sang-video; để dùng ảnh-sang-video hãy bỏ bypass LoadImage. Giải mã VAE dạng ô giảm dùng VRAM
- Kèm script tải mô hình có thể tiếp tục và thời gian đo thực tế (không phải ước tính)

## Bắt đầu nhanh

Tải mô hình: `python tools/download_models.py --comfy-dir "D:/ComfyUI"` (~35 GB từ ModelScope, có thể tiếp tục).
Chép tệp JSON từ `workflows/` vào `<ComfyUI>/user/default/workflows/`, làm mới giao diện web và mở qua Workflow → Browse Workflows.
Với T2I chỉ sửa positive prompt; với T2V cũng mô tả chuyển động máy quay (vd. 'slow horizontal pan').
Với ảnh-sang-video nhấn Ctrl+B trên LoadImage trong nhóm 'image-to-video' để bỏ bypass và tải khung đầu tiên.

## Yêu cầu hệ thống

ComfyUI 0.34.0+, 12 GB VRAM (8 GB vẫn chạy được chế độ nhanh/độ phân giải thấp), khuyên dùng 32 GB RAM, ~35 GB đĩa; Windows hoặc Linux.

## Lưu ý

- Ở 720p / 20 bước, RAM hệ thống căng hơn VRAM; thiếu RAM có thể làm đông cứng toàn máy.
- Các cấu hình không chạy được (vd. 121 khung) được ghi lại trung thực ở cuối README tiếng Trung.

## Giấy phép & Ghi công

[MIT](../../../LICENSE); bản quyền mô hình thuộc nhà xuất bản tương ứng, xem NOTICE và docs/models.md.

---

Để xem chi tiết, ảnh chụp màn hình và ghi chú kỹ thuật, hãy xem [Tài liệu đầy đủ bằng tiếng Trung](../../../README.md)

