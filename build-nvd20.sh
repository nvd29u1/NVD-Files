#!/usr/bin/env bash
# Build NVD-Files-v20-VN.ipa (NVD Files 2.0, bundle com.NVD.st) tren Linux.
# Dua tren build-nvd18.sh. WQFiles v0.9.13 them 0 file .m moi (danh sach file giong 1.8:
# WQScanTask, WQTheme,
# WQWebServer — can them -framework CoreImage) + thu muc themes/. Copy them vi.lproj
# + en.lproj vao app. Min iOS 26.0. Them 3 icon 1024 (light/dark/tinted, hinh
# lon) vao bundle — iOS chi chon dark/tinted qua asset catalog (actool, chi
# co tren macOS) nen tren ban build Linux nay icon classic van duoc dung o
# moi che do; 3 file 1024 co mat de khong con icon nao cua tac gia trong app.
# Ky ad-hoc bang ldid neu co; neu khong thi de chua ky — ky lai bang zsign
# voi entitlements.plist (App Group group.com.NVD.st).
set -euo pipefail
cd "$(dirname "$0")"
SWIFT_BIN="${SWIFT_BIN:-/home/hatch/workspace/swift-6.4.2/usr/bin}"
SDK="${SDK:-/home/hatch/workspace/xtool-hello-ipa/swiftpm-config/swiftpm/swift-sdks/darwin.artifactbundle/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS.sdk}"
LD64="${LD64:-/home/hatch/workspace/xtool-hello-ipa/swiftpm-config/swiftpm/swift-sdks/darwin.artifactbundle/toolset/bin/ld64.lld}"
OUT=build-nvd20
APP=$OUT/Payload/NVDFiles.app
rm -rf "$OUT"; mkdir -p "$APP"
LOG="../wqfiles/logs/build-nvd20.log"
mkdir -p ../wqfiles/logs
exec > >(tee "$LOG") 2>&1
echo "SDK=$SDK"
"$SWIFT_BIN/clang" -target arm64-apple-ios26.0 -fobjc-arc -fmodules -arch arm64 \
    -miphoneos-version-min=26.0 -isysroot "$SDK" -fuse-ld="$LD64" -Wl,-platform_version,ios,26.0,27.3 -Wall -O2 \
    -framework UIKit -framework Foundation -framework Security -framework UniformTypeIdentifiers \
    -framework AVKit -framework AVFoundation -framework CoreImage -framework JavaScriptCore \
    WQCore.m WQAccess.m WQLocalization.m WQLaunchServices.m WQUI.m WQSharing.m WQApps.m WQCache.m WQPlistEditor.m WQHexViewer.m WQSQLiteViewer.m WQSQLiteSave.m WQHealth.m WQTrash.m WQArchive.m WQSyntax.m WQMediaStream.m WQScanTask.m WQTheme.m WQWebServer.m WQInspector.m main.m -lsqlite3 -lz -o "$APP/NVDFiles"
cp Info.plist "$APP/Info.plist"
cp icons/AppIcon*@*.png "$APP/"
cp icons/AppIcon1024.png icons/AppIcon1024-dark.png icons/AppIcon1024-tinted.png "$APP/"
cp -R vi.lproj en.lproj "$APP/"
mkdir -p "$APP/Themes"
cp themes/*.wqtheme "$APP/Themes/"
python3 -c "
import plistlib
with open('$APP/Info.plist','rb') as f: d = plistlib.load(f)
with open('$APP/Info.plist','wb') as f: plistlib.dump(d, f, fmt=plistlib.FMT_BINARY)
print('Info.plist -> binary')
"
if command -v ldid >/dev/null 2>&1; then
    ldid -S entitlements.plist "$APP/NVDFiles"
    echo "ad-hoc signed with ldid (entitlements.plist, App Group group.com.NVD.st)"
else
    echo "WARNING: ldid not available — leaving binary UNSIGNED (re-sign with zsign + entitlements.plist)"
fi
(cd "$OUT" && zip -qry ../../wqfiles/NVD-Files-v20-VN.ipa Payload)
rm -rf "$OUT"
echo "wrote $(pwd)/../wqfiles/NVD-Files-v20-VN.ipa"
ls -lh ../wqfiles/NVD-Files-v20-VN.ipa
sha256sum ../wqfiles/NVD-Files-v20-VN.ipa
