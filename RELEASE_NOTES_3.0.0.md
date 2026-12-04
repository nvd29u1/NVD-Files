# NVD Files 3.0.0

Bản 3.0.0 build 3: quét xong vẫn giữ viền BorderBeam và nền trong suốt trên thẻ kết quả quét.

- **Giữ viền BorderBeam và nền trong suốt sau khi quét:** hết quét, sóng Siri tắt nhưng viền sáng BorderBeam và nền trong suốt (lộ gradient màu mận phía sau) vẫn ở lại trên thẻ **"Có thể giải phóng"** (màn Dọn bộ nhớ đệm) và trên tiêu đề tiến độ (màn Ứng dụng). Thanh xanh báo tỉ lệ đã chọn lúc rảnh vẫn như cũ.

Bản 3.0.0 build 2: bỏ hẳn dải hiệu ứng Siri trang trí ở đầu màn quét; sóng Siri chỉ còn làm nền của thẻ đang tải, thay thế hẳn nền cũ và thanh tiến độ cũ.

## Mới

- **Bỏ dải hiệu ứng Siri ở đầu màn quét:** không còn dải Siri (kèm nút đổi Wave/Fluid Dots) ở đầu màn **Dọn bộ nhớ đệm**, màn **Ứng dụng** và cửa sổ **Quét toàn bộ tệp**.
- **Sóng Siri làm nền thẻ đang tải:** khi đang quét/dọn, sóng Siri (Wave) làm nền của thẻ **"Đang quét"** (màn Dọn bộ nhớ đệm), của tiêu đề tiến độ (màn Ứng dụng) và của thẻ tải (cửa sổ Quét toàn bộ tệp) — thay hẳn nền cũ và thanh tiến độ cũ; chữ và số vẫn đọc được trên nền sóng. Hết quét, thẻ trở lại bình thường và sóng tắt hẳn.
- **Viền BorderBeam:** viền sáng chạy quanh đúng thẻ đang tải đó, không thêm thẻ trang trí nào khác.
- **Nền danh sách trong suốt:** nền các màn danh sách (Ứng dụng, Dọn bộ nhớ đệm, Bản sao lưu, danh sách tệp/app, Cài đặt và các màn list khác) trong suốt để lộ nền gradient màu mận phía sau, kiểu kính.
