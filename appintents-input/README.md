# Input cho bước tạo Metadata.appintents trên macOS (Shortcuts actions).
#
# 2 file này do build-nvd21.sh trên Linux sinh ra lúc build NVD Files 2.1
# (xem NOTES-NVD-Files-v21.md, mục Shortcuts actions):
# - WQShortcutsIntents.swiftconstvalues: metadata trích xuất lúc biên dịch
#   WQShortcuts.swift (đủ 10 tiêu đề intent), do swiftc Linux sinh ra.
# - appintents-protocols.json: danh sách protocol AppIntents để trích xuất
#   (y hệt build.sh gốc của WQFiles).
#
# Workflow .github/workflows/appintents-metadata.yml dùng 2 file này để chạy
# xcrun appintentsmetadataprocessor trên runner macOS, tạo thư mục
# Metadata.appintents/ rồi nhúng vào IPA 2.1 (ký lại thành build 13).
# Nếu processor không nhận file .swiftconstvalues của Linux thì workflow tự
# biên dịch lại WQShortcuts.swift trên macOS để sinh file mới rồi chạy lại.
