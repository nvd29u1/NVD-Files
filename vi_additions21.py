#!/usr/bin/env python3
"""NVD Files 2.1: hand Vietnamese translations for NEW strings in WQFiles
0.9.19-0.9.30 (22 keys, found by key-level diff of en.lproj 0.9.18 ->
0.9.30; 0 removed, 0 changed). Keys are the ORIGINAL en.lproj keys
(unescaped); the values are Vietnamese. The fix-keys-2.1.py transform
renames "WQ Files" -> "NVD Files" and "worse_query" -> "the technique" in
the keys themselves, so the values here already say "NVD Files" /
"kỹ thuật này" where the English says "WQ Files" / "worse_query".

Consistency with the 2.0 table: "Cache Cleaner" = "Dọn bộ nhớ đệm",
"Open As" = "Mở bằng", "Select All" = "Chọn tất cả", "Backups" =
"Bản sao lưu", "Apps" = "Ứng dụng", "Back Up Data" = "Sao lưu dữ liệu",
"Allow Deleting" = "Cho phép xoá", "Copy Bundle ID" = "Sao chép Bundle ID".

SWIFT_TITLES21: the Shortcuts action/parameter titles in WQShortcuts.swift.
They are NOT en.lproj keys — they are LocalizedStringResource lookups, so
they only exist in vi.lproj (the English fallback is the key itself).
Titles already covered by the en-driven table ("New Folder", "Folder",
"File", "Name") are NOT repeated here. None of these 15 strings is used
as a WQLocalized key in ObjC code, so they can only affect the Swift
titles. Whether the Shortcuts app actually shows them in Vietnamese is
unverified on a real phone (build worker: check after install).
"""

EXTRA21 = {
    "App Store Icons": "Biểu tượng từ App Store",
    "App Store Icons: other apps' icons can't be read with worse_query. When on, WQ Files asks Apple's App Store for them, which sends the ids of your apps and your region to Apple. Sideloaded apps keep the placeholder.": "Biểu tượng từ App Store: không đọc được biểu tượng của app khác bằng kỹ thuật này. Khi bật, NVD Files hỏi App Store của Apple để lấy chúng, và việc này gửi mã của các app của bạn cùng vùng của bạn tới Apple. App cài ngoài vẫn giữ biểu tượng giữ chỗ.",
    "Another app is using this file and has locked it. Quit that app and try again.": "Một app khác đang dùng tệp này và đã khoá nó. Hãy thoát app đó rồi thử lại.",
    "Not changed: %@ belongs to the same SQLite database and another app is using it. Its files are only changed together. Quit that app and try again.": "Không thay đổi: %@ thuộc cùng cơ sở dữ liệu SQLite và một app khác đang dùng nó. Các tệp của nó chỉ được thay đổi cùng nhau. Hãy thoát app đó rồi thử lại.",
    "Not changed: %@ of the same SQLite database failed, and its files are only changed together.": "Không thay đổi: %@ của cùng cơ sở dữ liệu SQLite đã thất bại, và các tệp của nó chỉ được thay đổi cùng nhau.",
    "%lu of %lu files were imported.\n\n%@": "Đã nhập %lu trên %lu tệp.\n\n%@",
    "This Apps Manager backup has no Documents or Library folder for %@.": "Bản sao lưu Apps Manager này không có thư mục Documents hay Library cho %@.",
    "\n\nThe Apps Manager backup also holds App Group data (%@). It isn't imported: a backup holds the app's own data folder only.": "\n\nBản sao lưu Apps Manager còn chứa dữ liệu Nhóm ứng dụng (%@). Dữ liệu này không được nhập: bản sao lưu chỉ giữ thư mục dữ liệu riêng của app.",
    "\n\nIts keychain items are encrypted by Apps Manager and can't be imported.": "\n\nCác mục keychain của nó đã được Apps Manager mã hoá nên không nhập được.",
    "An interrupted restore of %@ was closed because the app was removed or reinstalled since. The data from before the restore is kept as backup %@.": "Một lần khôi phục bị gián đoạn của %@ đã được đóng vì app đã bị gỡ hoặc cài lại từ đó. Dữ liệu trước khi khôi phục được giữ lại thành bản sao lưu %@.",
    "An interrupted restore of %@ could not be undone because its safety backup %@ no longer exists. The recovery was closed; check the app's data and restore a backup if needed.": "Không thể hoàn tác lần khôi phục bị gián đoạn của %@ vì bản sao lưu an toàn %@ không còn nữa. Quá trình khôi phục đã đóng; hãy kiểm tra dữ liệu của app và khôi phục một bản sao lưu nếu cần.",
    "\n\nSymbolic links in the ZIP that were left out: %lu.": "\n\nLiên kết tượng trưng trong ZIP đã bỏ qua: %lu.",
    "\n\nThis data holds no %@ folder. Restoring it leaves the app's %@ as it is.": "\n\nDữ liệu này không có thư mục %@. Khôi phục nó sẽ giữ nguyên %@ của app.",
    "The connection is not encrypted: others on the same network can read the password and the files. Share only on a network you trust.": "Kết nối không được mã hoá: người khác trên cùng mạng có thể đọc mật khẩu và các tệp. Chỉ chia sẻ trên mạng bạn tin tưởng.",
    "Allow Shortcuts to Change Files": "Cho phép Phím tắt thay đổi tệp",
    "Shortcuts may not change files. Turn on Allow Shortcuts to Change Files in the settings of WQ Files.": "Phím tắt không được thay đổi tệp. Hãy bật “Cho phép Phím tắt thay đổi tệp” trong cài đặt của NVD Files.",
    "Allow Shortcuts to Change Files: WQ Files adds actions to the Shortcuts app. Listing a folder and getting a file always work. When on, shortcuts and automations can also copy, move, rename, save and delete files, clean an app's caches and back up an app, without asking each time. Deleting and cleaning also need Allow Deleting.": "Cho phép Phím tắt thay đổi tệp: NVD Files thêm các tác vụ vào app Phím tắt. Liệt kê thư mục và lấy tệp luôn chạy được. Khi bật, phím tắt và tự động hoá còn có thể sao chép, di chuyển, đổi tên, lưu và xoá tệp, dọn bộ nhớ đệm của app và sao lưu app, mà không hỏi từng lần. Xoá và dọn còn cần Cho phép xoá.",
    "Choose a ZIP or Apps Manager .adbk file, or a folder that holds Documents or Library.": "Chọn tệp ZIP hoặc .adbk của Apps Manager, hoặc thư mục chứa Documents hay Library.",
    "No app with this identifier was found. Use Copy Bundle ID in Apps or Cache Cleaner to get it.": "Không tìm thấy app nào có mã định danh này. Dùng Sao chép Bundle ID trong Ứng dụng hoặc Dọn bộ nhớ đệm để lấy.",
    "This folder can't be moved or renamed: it holds an app's or the system's data.": "Không di chuyển hay đổi tên được thư mục này: nó chứa dữ liệu của app hoặc của hệ thống.",
    "WQ Files was busy for too long, so the action was not run. Try again.": "NVD Files đã bận quá lâu nên tác vụ không được chạy. Hãy thử lại.",
    "WQ Files' own data can't be cleaned or backed up with this action.": "Không dọn dẹp hay sao lưu được dữ liệu của chính NVD Files bằng tác vụ này.",
}

SWIFT_TITLES21 = {
    "List Folder": "Liệt kê thư mục",
    "Get File": "Lấy tệp",
    "Save File": "Lưu tệp",
    "Copy File or Folder": "Sao chép tệp hoặc thư mục",
    "Move File or Folder": "Di chuyển tệp hoặc thư mục",
    "Rename File or Folder": "Đổi tên tệp hoặc thư mục",
    "Delete File or Folder": "Xoá tệp hoặc thư mục",
    "Clean App Caches": "Dọn bộ nhớ đệm của app",
    "Back Up App Data": "Sao lưu dữ liệu app",
    "Item": "Mục",
    "To Folder": "Tới thư mục",
    "New Name": "Tên mới",
    "Replace Existing": "Thay thế tệp có sẵn",
    "In Folder": "Trong thư mục",
    "App": "Ứng dụng",
}
