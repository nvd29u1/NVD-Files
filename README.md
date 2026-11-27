# NVD Files

[![Platform](https://img.shields.io/badge/Platform-iOS%2026.0%2B-blue?style=flat-square)](https://github.com/nvd29u1/NVD-Files)
[![Language](https://img.shields.io/badge/Language-Objective--C-blue?style=flat-square)](https://github.com/nvd29u1/NVD-Files)
[![License](https://img.shields.io/badge/License-GPL--3.0-green?style=flat-square)](LICENSE)

[🇻🇳 Tiếng Việt](#tiếng-việt) · [🇬🇧 English](#english)

---

<a id="tiếng-việt"></a>
## 🇻🇳 Tiếng Việt

**NVD Files** là trình quản lý file cho iOS: duyệt file của app, quản lý dữ liệu
app và dọn bộ nhớ đệm — không cần jailbreak. Bản cá nhân hoá từ
[WQFiles v0.9.30](https://github.com/kolbicz/WQFiles) của kolbicz, giao diện
tiếng Việt, logo lợn, chỉ giữ 2 ngôn ngữ Việt + Anh.

Nhờ kỹ thuật `worse_query`, app mở được thư mục dữ liệu của các app khác, App
Group, Extension Data và Internal Daemons. Tính năng chính:

- **Duyệt file app** — xem dữ liệu app, bundle app, App Group theo tên app và
  bundle ID thay vì UUID.
- **Dọn bộ nhớ đệm (Cache Cleaner)** — quét và dọn cache của app; tự thêm
  thư mục/file của mình vào danh sách dọn, chọn dọn luôn hoặc dọn tay.
- **Custom inspectors** — chương trình JavaScript nhỏ (Open As → Custom
  Inspector), chỉ đọc, không mạng, giới hạn 2 giây.
- **Phím tắt (Shortcuts)** — 10 tác vụ trong app Phím tắt (liệt kê thư mục, lấy/lưu/sao chép/di chuyển/đổi tên/xoá file, dọn bộ nhớ đệm app, sao lưu dữ liệu app). ⚠️ Bản build trên Linux chưa có `Metadata.appintents` nên các tác vụ chưa hiện trong app Phím tắt cho tới khi tạo metadata trên macOS.
- **Biểu tượng từ App Store** — tuỳ chọn, tắt mặc định: lấy icon app khác từ App Store của Apple thay cho biểu tượng giữ chỗ.
- **Trình sửa Plist / Hex / SQLite**, nén ZIP, tìm trong thư mục, file lớn
  nhất, Get Info (kèm SHA-256), Mục yêu thích, Đã xoá gần đây, trình phát
  media, tô sáng cú pháp, chia sẻ qua Wi-Fi, giao diện theo chủ đề.

### Cài đặt

1. Tải file `.ipa` ở mục [Releases](https://github.com/nvd29u1/NVD-Files/releases)
   (bản mới nhất là 2.1).
2. Cài qua **SideStore** bằng chứng chỉ cá nhân của bạn. App cần App Group
   `group.com.NVD.st` (đã có trong entitlements đi kèm mã nguồn).
3. **Không chạy trong LiveContainer** — app khách trong LiveContainer không có
   App Group riêng nên `worse_query` không chạy được.

### Cách dùng cơ bản

- Mở app, chờ quét xong: màn chính liệt kê dữ liệu app, App Group, Extension
  Data và Internal Daemons.
- Vào **Dọn bộ nhớ đệm** để quét rồi chọn mục cần dọn; bấm **Add to Cache
  Cleaner** để tự thêm thư mục/file của mình.
- Mở một file bằng **Mở bằng → Custom Inspector** để xem tóm tắt chỉ đọc
  (xem ví dụ trong thư mục `examples/inspectors`).
- Cài đặt trong app: đổi ngôn ngữ (Việt/Anh), bật/tắt hiện kích thước thư
  mục, đổi chủ đề, xem nhật ký (Log).

### Hỗ trợ iOS

- iOS tối thiểu 26.0. Đã dùng trên iPhone chạy **iOS 27.0**.
- ⚠️ **Đừng cập nhật quá iOS 27.3 beta 1.** Apple đã vá `worse_query` ở
  **iOS 27.3 beta 2** (build 24C5049d): trên bản đó app không mở được thư mục
  của app khác. App vẫn dùng được tới iOS 27.3 beta 1.

### Giấy phép

Giấy phép **GPL-3.0** (xem file `LICENSE`). Mã nguồn gốc thuộc về kolbicz
(WQFiles); bản này chỉ cá nhân hoá giao diện, bản dịch và tên/bundle.

---

<a id="english"></a>
## 🇬🇧 English

**NVD Files** is a file manager for iOS: browse app files, manage app data and
clean caches — no jailbreak required. A personalised build based on
[WQFiles v0.9.30](https://github.com/kolbicz/WQFiles) by kolbicz, with a
Vietnamese interface, a pig logo, and only Vietnamese + English kept.

Built on the `worse_query` technique, it opens other apps' data folders, App
Groups, Extension Data and Internal Daemons. Main features:

- **App file browser** — app data, app bundles and App Groups listed by app
  name and bundle ID instead of UUID.
- **Cache Cleaner** — scan and clean app caches; add your own folders/files
  to the clean list, always selected or selected by hand.
- **Custom inspectors** — small JavaScript programs (Open As → Custom
  Inspector), read-only, no network, 2-second limit.
- **Shortcuts** — 10 actions in the Shortcuts app (list folder, get/save/copy/move/rename/delete files, clean app caches, back up app data). ⚠️ This Linux-built release has no `Metadata.appintents` yet, so the actions do not appear in the Shortcuts app until the metadata is generated on macOS.
- **App Store Icons** — optional, off by default: fetches other apps' icons from Apple's App Store instead of the placeholder.
- **Plist / Hex / SQLite editors**, ZIP, search inside folders, largest
  files, Get Info (with SHA-256), Favorites, Recently Deleted, media player,
  syntax highlighting, Wi-Fi Sharing, themes.

### Installation

1. Download the `.ipa` from
   [Releases](https://github.com/nvd29u1/NVD-Files/releases) (latest is 2.1).
2. Install via **SideStore** with your own personal certificate. The app
   needs the App Group `group.com.NVD.st` (included in the entitlements
   shipped with the source).
3. **Do not run inside LiveContainer** — a guest app in LiveContainer has no
   App Group of its own, so `worse_query` cannot work there.

### Basic usage

- Open the app and wait for the scan: the home screen lists app data, App
  Groups, Extension Data and Internal Daemons.
- Open **Cache Cleaner** to scan and pick what to clean; use **Add to Cache
  Cleaner** to add your own folders/files.
- Open a file with **Open As → Custom Inspector** for a read-only summary
  (see examples in `examples/inspectors`).
- In-app Settings: switch language (Vietnamese/English), toggle folder sizes,
  change theme, view the Log.

### iOS support

- Minimum iOS 26.0. Used on an iPhone running **iOS 27.0**.
- ⚠️ **Do not update past iOS 27.3 beta 1.** Apple patched `worse_query` in
  **iOS 27.3 beta 2** (build 24C5049d): on that build the app cannot open
  other apps' folders. It works up to iOS 27.3 beta 1.

### License

Licensed under **GPL-3.0** (see `LICENSE`). The original source belongs to
kolbicz (WQFiles); this build only personalises the interface, translations
and app name/bundle.
