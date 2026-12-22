<p align="center"><img src="logo.png" width="128" alt="NVD Files"></p>

# NVD Files

[![Platform](https://img.shields.io/badge/Platform-iOS%2015.0%2B-blue?style=flat-square)](https://github.com/nvd29u1/NVD-Files)
[![License](https://img.shields.io/badge/License-GPL--3.0-green?style=flat-square)](LICENSE)
[![Swift](https://img.shields.io/badge/Swift-5-orange?style=flat-square)](https://swift.org)

**NVD Files** là trình quản lý tệp cho iOS: duyệt tệp của app, quản lý dữ liệu app và dọn bộ nhớ đệm — không cần jailbreak. Dựa trên WQFiles 0.9.80.

- Phiên bản: 3.0.1 (build 1)
- Bundle ID: `com.NVD.st`
- App Group: `group.com.NVD.st`
- iOS tối thiểu: 15.0
- Ngôn ngữ: tiếng Việt, tiếng Anh
- Giấy phép: GPL-3.0 (xem `LICENSE`)

Nhờ kỹ thuật `worse_query` và `hotd0g`, app mở được thư mục dữ liệu của các app khác, App Group, Extension Data và Internal Daemons.

## Tính năng chính

- **Duyệt tệp app** — xem dữ liệu app, bundle app, App Group theo tên app và bundle ID thay vì UUID.
- **Dọn bộ nhớ đệm (Cache Cleaner)** — quét và dọn cache của app; tự thêm thư mục/tệp của mình vào danh sách dọn, chọn dọn luôn hoặc dọn tay.
- **Custom inspectors** — chương trình JavaScript nhỏ (Mở bằng → Custom Inspector), chỉ đọc, không mạng, giới hạn 2 giây.
- **Phím tắt (Shortcuts)** — 10 tác vụ trong app Phím tắt (liệt kê thư mục, lấy/lưu/sao chép/di chuyển/đổi tên/xoá tệp, dọn bộ nhớ đệm app, sao lưu dữ liệu app).
- **Cho phép Phím tắt đọc tệp** — công tắc mới trong Cài đặt, mặc định tắt: cần bật thì các tác vụ Phím tắt đọc tệp (liệt kê thư mục, lấy tệp, liệt kê bản sao lưu) mới chạy.
- **Biểu tượng từ App Store** — tuỳ chọn, tắt mặc định: lấy icon app khác từ App Store của Apple thay cho biểu tượng giữ chỗ.
- **Sao lưu Nhóm ứng dụng** — sao lưu/khôi phục dữ liệu Nhóm ứng dụng của app (ví dụ đoạn chat và ảnh WhatsApp giữ ở đó), tách riêng với bản sao lưu của chính app.
- **Sửa quyền tệp** — trong Xem thông tin, đổi quyền Đọc/Ghi/Thực thi cho Chủ sở hữu, Nhóm và Mọi người, hoặc nhập số bát phân như `644` / `755`.
- **Ghi chú phát hành trong app** — Cài đặt → Ghi chú phát hành, đọc được khi không có mạng.
- **Hiệu ứng Siri** — khi đang quét, sóng Siri (Metal) làm nền của chính thẻ đang tải (thẻ "Đang quét" ở Dọn bộ nhớ đệm, tiêu đề tiến độ ở Ứng dụng, thẻ tải của cửa sổ quét toàn bộ tệp), thay hẳn nền cũ và thanh tiến độ, viền là BorderBeam màu mận; quét xong sóng rời đi, viền Beam và nền trong suốt ở lại trên thẻ. Không còn dải Siri trang trí ở đâu.
- **Nền danh sách trong suốt** — nền các màn danh sách trong suốt để lộ nền gradient màu mận phía sau, kiểu kính.
- **Trình sửa Plist / Hex / SQLite**, nén ZIP, tìm trong thư mục, tệp lớn nhất, Get Info (kèm SHA-256), Mục yêu thích, Đã xoá gần đây, trình phát media, tô sáng cú pháp, chia sẻ qua Wi-Fi, giao diện theo chủ đề.

## Cài đặt

1. Tải file `.ipa` ở mục [Releases](https://github.com/nvd29u1/NVD-Files/releases) (bản mới nhất là 3.0.1).
2. Cài qua **SideStore** bằng chứng chỉ cá nhân của bạn. App cần App Group `group.com.NVD.st` (đã có trong entitlements đi kèm mã nguồn).
3. **Không chạy trong LiveContainer** — app khách trong LiveContainer không có App Group riêng nên `worse_query` không chạy được.

## Cách dùng cơ bản

- Mở app, chờ quét xong: màn chính liệt kê dữ liệu app, App Group, Extension Data và Internal Daemons.
- Vào **Dọn bộ nhớ đệm** để quét rồi chọn mục cần dọn; bấm **Add to Cache Cleaner** để tự thêm thư mục/tệp của mình.
- Mở một tệp bằng **Mở bằng → Custom Inspector** để xem tóm tắt chỉ đọc (xem ví dụ trong thư mục `examples/inspectors`).
- Cài đặt trong app: đổi ngôn ngữ (Việt/Anh), bật/tắt hiện kích thước thư mục, đổi chủ đề, xem nhật ký (Log).

## Hỗ trợ iOS

- iOS tối thiểu 15.0. Tác vụ Phím tắt cần iOS 16 trở lên.
- iOS 15–18, iOS 27.3 beta 2 trở lên và chữ ký thiếu App Group dùng lõi `hotd0g` (iOS 18 và 27 cần FileProvider carrier khi ký, quyền Siri cho hotd0g: xem `entitlements-hotd0g.plist`).
- iOS 26/27 tới 27.3 beta 1 dùng lõi `worse_query`, cần chữ ký giữ App Group `group.com.NVD.st`.

## Giấy phép

Giấy phép **GPL-3.0** (xem file `LICENSE`).
