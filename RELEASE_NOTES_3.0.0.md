# NVD Files 3.0.0

Bản 3.0.0 build 4: nâng nền lên WQFiles 0.9.50, giữ nguyên mọi tuỳ biến NVD.

- **Nền mới 0.9.50:** iOS tối thiểu 26.0, dùng được tới iOS 27.3 beta 1.
- **Cho phép Phím tắt đọc tệp:** công tắc mới trong Cài đặt, mặc định tắt — cần bật thì các tác vụ Phím tắt đọc tệp (liệt kê thư mục, lấy tệp, liệt kê bản sao lưu) mới chạy.
- **Sửa kích thước thư mục và khôi phục** theo bản gốc mới.
- **Báo cáo sự cố:** app ghi lại lần chạy trước kết thúc do sự cố và hiện cảnh báo khi mở lại; báo cáo nằm trong Nhật ký (Log).
- Mọi tuỳ biến NVD giữ nguyên: giao diện tiếng Việt, logo lợn, sóng Siri làm nền thẻ đang tải, viền BorderBeam, nền danh sách trong suốt, 10 tác vụ Phím tắt.

Bản 3.0.0 build 3: quét xong vẫn giữ viền BorderBeam và nền trong suốt trên thẻ kết quả quét.

- **Giữ viền BorderBeam và nền trong suốt sau khi quét:** hết quét, sóng Siri tắt nhưng viền sáng BorderBeam và nền trong suốt (lộ gradient màu mận phía sau) vẫn ở lại trên thẻ **"Có thể giải phóng"** (màn Dọn bộ nhớ đệm) và trên tiêu đề tiến độ (màn Ứng dụng). Thanh xanh báo tỉ lệ đã chọn lúc rảnh vẫn như cũ.

Bản 3.0.0 build 2: bỏ hẳn dải hiệu ứng Siri trang trí ở đầu màn quét; sóng Siri chỉ còn làm nền của thẻ đang tải, thay thế hẳn nền cũ và thanh tiến độ cũ.

## Mới

- **Bỏ dải hiệu ứng Siri ở đầu màn quét:** không còn dải Siri (kèm nút đổi Wave/Fluid Dots) ở đầu màn **Dọn bộ nhớ đệm**, màn **Ứng dụng** và cửa sổ **Quét toàn bộ tệp**.
- **Sóng Siri làm nền thẻ đang tải:** khi đang quét/dọn, sóng Siri (Wave) làm nền của thẻ **"Đang quét"** (màn Dọn bộ nhớ đệm), của tiêu đề tiến độ (màn Ứng dụng) và của thẻ tải (cửa sổ Quét toàn bộ tệp) — thay hẳn nền cũ và thanh tiến độ cũ; chữ và số vẫn đọc được trên nền sóng. Hết quét, thẻ trở lại bình thường và sóng tắt hẳn.
- **Viền BorderBeam:** viền sáng chạy quanh đúng thẻ đang tải đó, không thêm thẻ trang trí nào khác.
- **Nền danh sách trong suốt:** nền các màn danh sách (Ứng dụng, Dọn bộ nhớ đệm, Bản sao lưu, danh sách tệp/app, Cài đặt và các màn list khác) trong suốt để lộ nền gradient màu mận phía sau, kiểu kính.
