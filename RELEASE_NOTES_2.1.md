# NVD Files 2.1

Bản 2.1 build 14: lên nền mới, sao lưu Nhóm ứng dụng, sửa quyền tệp, và dải hiệu ứng Siri ở màn chính.

## Mới

- **Sao lưu Nhóm ứng dụng:** nhiều app giữ phần lớn dữ liệu trong Nhóm ứng dụng chứ không phải thư mục riêng (ví dụ WhatsApp giữ đoạn chat và ảnh ở đó). Trong **Ứng dụng**, chạm vào app → **Nhóm ứng dụng…** để xem các nhóm app đó có thể dùng, kèm dung lượng.
  - Mỗi nhóm có **Sao lưu dữ liệu**, **Khôi phục bản sao lưu**, **Chia sẻ bản sao lưu mới nhất**, **Mở thư mục dữ liệu** và **Sao chép mã định danh**. **Sao lưu tất cả** sao lưu mọi nhóm của app cùng lúc.
  - Bản sao lưu nhóm hiện trong **Bản sao lưu của app** theo mã định danh của nhóm, với cùng kiểm tra như bản sao lưu app: hàm băm nội dung, danh sách tệp, cảnh báo "Bản sao lưu đã bị sửa", và sao lưu dữ liệu hiện tại trước mỗi lần khôi phục.
  - Khôi phục nhóm hỏi trước và nêu các app đã cài có thể dùng nhóm đó, vì tất cả đều thấy thay đổi. Hãy đóng các app đó trước khi khôi phục.
  - Bản sao lưu nhóm tách riêng với bản sao lưu của chính app: cần đủ cả hai mới sao lưu hết.
- **Sửa quyền trong Xem thông tin:** trong trình duyệt tệp, bấm giữ một mục → **Xem thông tin** → chạm **Quyền**. Bật/tắt **Đọc**, **Ghi** và **Thực thi** cho **Chủ sở hữu**, **Nhóm** và **Mọi người**, hoặc chạm hàng trên cùng rồi nhập số như `644` hoặc `755`.
  - Bỏ quyền đọc hoặc ghi của chủ sở hữu (hoặc quyền thực thi, đối với thư mục) sẽ hỏi trước: app sở hữu mục đó, và chính NVD Files, có thể không dùng được nó nữa.
  - Chỉ chủ sở hữu của mục mới đổi được quyền, nên hầu hết tệp hệ thống không đổi được; NVD Files sẽ báo rõ.
- **Ghi chú phát hành trong app:** **Cài đặt** → **Ghi chú phát hành** liệt kê mọi phiên bản, mới nhất lên đầu, đọc được khi không có mạng.
- **Dải hiệu ứng Siri ở màn chính:** dưới khung chào là dải hoạt ảnh Siri (Metal), đặt trong thẻ kính với viền sáng màu mận. Nút tròn ở góc dải đổi giữa hai kiểu **Wave** và **Fluid Dots**.
- **Cảnh báo "Bản sao lưu đã bị sửa" nêu tên tệp:** bản sao lưu mới giữ danh sách tệp của nó. Khi bản sao lưu không còn khớp với lúc đã lưu, cảnh báo nêu tối đa ba tệp mỗi thư mục đã đổi, bị gỡ hoặc thêm, và Nhật ký liệt kê tất cả kèm dung lượng.

## Đã sửa

- **Thao tác với tệp khi đang tìm kiếm:** khi ô tìm kiếm đang mở trong trình duyệt tệp, **Chia sẻ dạng ZIP**, **Chia sẻ**, **Đổi tên**, **Xoá** và các thao tác mở bảng hay hỏi trước khác không chạy, và thông báo cũng không hiện. Giờ chúng chạy được từ kết quả tìm kiếm, và đóng cửa sổ tiến trình không còn đóng luôn phần tìm kiếm.
- **Lỗi khôi phục nêu tên tệp:** khi khôi phục dừng vì bản sao của bản sao lưu không khớp với bản sao lưu, thông báo nêu tệp đầu tiên khác nhau, và Nhật ký liệt kê tối đa 20 điểm khác kèm dung lượng và quyền. Nếu chính bản sao lưu đổi trong lúc khôi phục thì báo rõ điều đó. Không có gì bị thay đổi trong cả hai trường hợp.
- **Ngôn ngữ trong LiveContainer:** ngôn ngữ đã chọn trong **Cài đặt** → **Ngôn ngữ** giờ có hiệu lực cả khi NVD Files chạy trong LiveContainer.
- **Nhập bản sao lưu trên iOS 27.2.1:** mọi lần nhập bản sao lưu Apps Manager trước đây đều lỗi "Operation not permitted" vì iOS không cho tạo tệp có tên đó. NVD Files giờ giải nén dưới tên khác mà vẫn kiểm tra được bản sao lưu thuộc về app bạn đã chạm.
- **Không có thông báo sau khi nhập:** khi nhập xong lúc bảng Tệp còn đang đóng, kết quả (thành công hay lỗi) không bao giờ hiện. Thông báo giờ hiện sau khi bảng đã đóng.
