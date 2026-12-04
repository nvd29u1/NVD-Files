#!/usr/bin/env python3
"""NVD Files 2.1 build 14: hand Vietnamese translations for NEW strings in
WQFiles 0.9.31-0.9.32 (30 keys, found by key-level diff of en.lproj
0.9.30 -> 0.9.32; 0 removed, 0 changed). Keys are the ORIGINAL en.lproj
keys (unescaped); the values are Vietnamese. The fix-keys-2.1-b14.py
transform renames "WQ Files" -> "NVD Files" and "worse_query" -> "the
technique" in the keys themselves, so the values here already say
"NVD Files" where the English says "WQ Files".

Consistency with the 2.1 table: "Cache Cleaner" = "Dọn bộ nhớ đệm",
"Backups" = "Bản sao lưu", "Apps" = "Ứng dụng", "App Group" =
"Nhóm ứng dụng", "Back Up Data" = "Sao lưu dữ liệu", "Permissions" =
"Quyền", "Release Notes" = "Ghi chú phát hành".

SWIFT_TITLES21: unchanged from 2.1 (WQShortcuts.swift is identical in
0.9.32, so the same 15 Shortcuts action/parameter titles apply).
"""

EXTRA21B14 = {
    "App Group": "Nhóm ứng dụng",
    "App Groups": "Nhóm ứng dụng",
    "Group": "Nhóm",
    "Everyone": "Mọi người",
    "Read": "Đọc",
    "Write": "Ghi",
    "Execute": "Thực thi",
    "Change Anyway": "Vẫn đổi",
    "Enter three octal digits, like 644 or 755.": "Nhập ba chữ số bát phân, ví dụ 644 hoặc 755.",
    "Execute lets a folder be opened. Only an item's owner can change its permissions.": "Quyền thực thi cho phép mở thư mục. Chỉ chủ sở hữu của mục mới đổi được quyền của nó.",
    "Without read and write for the owner (and execute, for a folder), the app this belongs to and WQ Files may no longer be able to use it. Change anyway?": "Không có quyền đọc và ghi của chủ sở hữu (và quyền thực thi, đối với thư mục), app sở hữu mục này và NVD Files có thể không dùng được nó nữa. Vẫn đổi?",
    "This folder's permissions can't be changed: it holds an app's or the system's data.": "Không đổi được quyền của thư mục này: nó chứa dữ liệu của app hoặc của hệ thống.",
    "Only the permissions of files and folders can be changed.": "Chỉ đổi được quyền của tệp và thư mục.",
    "The item changed while its permissions were being changed.": "Mục đã thay đổi trong lúc đang đổi quyền của nó.",
    "This backup was made before WQ Files 0.9.31, so it can't show which files changed. Newer backups list them here.": "Bản sao lưu này được tạo từ trước bản có danh sách tệp nên không hiện được tệp nào đã đổi. Bản sao lưu mới hơn sẽ liệt kê chúng tại đây.",
    "Looking at App Groups…": "Đang xem Nhóm ứng dụng…",
    "No App Groups": "Không có Nhóm ứng dụng",
    "WQ Files found no App Group folder for %@ that it can open.": "NVD Files không tìm thấy thư mục Nhóm ứng dụng nào của %@ mà nó mở được.",
    "App Groups of %@": "Nhóm ứng dụng của %@",
    "iOS doesn't say which app a group belongs to: these are the groups whose names match this app. Other apps from the same developer can share them.": "iOS không cho biết nhóm thuộc về app nào: đây là các nhóm có tên khớp với app này. Các app khác cùng nhà phát triển có thể dùng chung chúng.",
    "Back Up All (%lu)": "Sao lưu tất cả (%lu)",
    "Probably used by: %@": "Có thể được dùng bởi: %@",
    "Backing up App Groups…": "Đang sao lưu Nhóm ứng dụng…",
    "App Group not found": "Không tìm thấy Nhóm ứng dụng",
    "WQ Files can't find the App Group %@ on this device. A group backup can only be restored into the group: install an app that uses it, open it once, then try again.": "NVD Files không tìm thấy Nhóm ứng dụng %@ trên máy này. Chỉ khôi phục được bản sao lưu nhóm vào đúng nhóm đó: hãy cài một app dùng nhóm này, mở app đó một lần rồi thử lại.",
    "App Groups… (%lu)": "Nhóm ứng dụng… (%lu)",
    "Replaces everything in the App Group %@ with the backup from %@. The current contents are backed up first, and put back if anything fails. Every app that uses this group sees the change: close them first.": "Thay toàn bộ nội dung trong Nhóm ứng dụng %@ bằng bản sao lưu từ %@. Nội dung hiện tại được sao lưu trước, và sẽ trả lại nếu có lỗi. Mọi app dùng nhóm này đều thấy thay đổi: hãy đóng chúng trước.",
    "After a successful restore that backup is deleted (Keep Data Before Restore is off).": "Sau khi khôi phục thành công, bản sao lưu đó sẽ bị xoá (Giữ dữ liệu trước khi khôi phục đang tắt).",
    "The App Group %@ holds the backup's files again. The data from before was not kept (Keep Data Before Restore is off).": "Nhóm ứng dụng %@ đã giữ lại các tệp của bản sao lưu. Dữ liệu trước đó không được giữ (Giữ dữ liệu trước khi khôi phục đang tắt).",
    "The App Group %@ holds the backup's files again. The data from before is kept as backup %@.%@": "Nhóm ứng dụng %@ đã giữ lại các tệp của bản sao lưu. Dữ liệu trước đó được giữ thành bản sao lưu %@.%@",
    "The copy doesn't match the original (%@); the Log lists every difference": "Bản sao không khớp với bản gốc (%@); Nhật ký liệt kê mọi điểm khác nhau",
    "Release Notes": "Ghi chú phát hành",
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
