#!/usr/bin/env bash
# Build NVD-Files-v21-VN.ipa (NVD Files 2.1, bundle com.NVD.st) tren Linux.
# Dua tren build-nvd20.sh. WQFiles v0.9.30 them 1 file .m moi (WQShortcuts.m)
# + 1 file Swift DAU TIEN trong cay source (WQShortcuts.swift, App Intents
# cho Shortcuts) + 2 header chi-ho-tro (WQStoreIconsSupport.h, WQWebSupport.h,
# khong can bien dich rieng). Copy them vi.lproj + en.lproj vao app.
# Min iOS 26.0. Them 3 icon 1024 (light/dark/tinted, hinh lon) vao bundle —
# iOS chi chon dark/tinted qua asset catalog (actool, chi co tren macOS)
# nen tren ban build Linux nay icon classic van duoc dung o moi che do;
# 3 file 1024 co mat de khong con icon nao cua tac gia trong app.
# Ky ad-hoc bang ldid neu co; neu khong thi de chua ky — ky lai bang zsign
# voi entitlements.plist (App Group group.com.NVD.st).
#
# LUU Y (Swift, moi o 0.9.30): WQShortcuts.swift duoc bien dich bang swiftc
# cua toolchain Linux roi link chung voi cac file ObjC (co -import-objc-header
# WQShortcuts.h, giong build.sh goc). NHUNG buoc tao Metadata.appintents
# (xcrun appintentsmetadataprocessor) CHI CO TREN macOS/Xcode — tren Linux
# khong chay duoc, nen app build ra SE KHONG CO Metadata.appintents: code
# Shortcuts co trong binary nhung cac action SE KHONG HIEN trong app
# Shortcuts cho toi khi metadata duoc tao (can macOS/CI chay build.sh goc
# hoac appintentsmetadataprocessor len file .swiftconstvalues duoc xuat ra
# o day). Build worker kiem tra lai diem nay truoc khi giao.
# CA 3 CO SWIFT (sua 27/11, worker build 2.1): swiftc Linux 6.4.2-RELEASE
# khong tai duoc stdlib Apple cua SDK 27.3 neu thieu (1) -resource-dir tro
# toi tai nguyen Swift cua toolchain Apple trong xtool SDK (prebuilt modules
# khop SDK, SwiftShims); (2) -fmodule-feature found_incompatible_headers__
# check_search_paths (SDK modulemap _c_standard_library_obsolete yeu cau);
# (3) -resource-dir clang cua toolchain Linux (stddef.h tu chua, pha vong
# lap phu thuoc _DarwinFoundation1->_c_standard_library_obsolete->
# _DarwinFoundation2). Thieu 1 trong 3 thi swiftc loi (xem log build).
set -euo pipefail
cd "$(dirname "$0")"
SWIFT_BIN="${SWIFT_BIN:-/home/hatch/workspace/swift-6.4.2/usr/bin}"
# Tai nguyen Swift cua Apple (prebuilt modules khop SDK 27.3, SwiftShims...).
# Toolchain Linux khong co, nen swiftc mac dinh khong tai duoc stdlib cua SDK.
SWIFT_RES="${SWIFT_RES:-/home/hatch/workspace/xtool-hello-ipa/sdk-out/darwin.xtoolsdk/Developer/Toolchains/XcodeDefault.xctoolchain/usr/lib/swift}"
# Thu muc clang cua toolchain Linux (co stddef.h... tu chua) — de module
# _c_standard_library_obsolete cua SDK khong roi vao vong lap phu thuoc
# (SDK stddef.h keo _DarwinFoundation2, von phu thuoc nguoc lai).
CLANG_RES="${CLANG_RES:-/home/hatch/workspace/swift-6.4.2/usr/lib/clang/21}"
SDK="${SDK:-/home/hatch/workspace/xtool-hello-ipa/swiftpm-config/swiftpm/swift-sdks/darwin.artifactbundle/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS.sdk}"
LD64="${LD64:-/home/hatch/workspace/xtool-hello-ipa/swiftpm-config/swiftpm/swift-sdks/darwin.artifactbundle/toolset/bin/ld64.lld}"
OUT=build-nvd21
APP=$OUT/Payload/NVDFiles.app
rm -rf "$OUT"; mkdir -p "$APP"
LOG="../wqfiles/logs/build-nvd21.log"
mkdir -p ../wqfiles/logs
exec > >(tee "$LOG") 2>&1
echo "SDK=$SDK"
# Shortcuts actions: App Intents chi co trong Swift, nen file Swift duy nhat
# duoc bien dich o day (giong build.sh goc cua tac gia, tru buoc metadata
# chi-co-tren-macOS). -emit-const-values-path xuat file .swiftconstvalues
# de buoc metadata sau nay (tren macOS) dung duoc.
SWIFT_OBJ="$OUT/WQShortcutsIntents.o"
cat > "$OUT/appintents-protocols.json" <<'JSON'
["AppIntent","EntityQuery","AppEntity","TransientEntity","AppEnum","AppShortcutProviding","AppShortcutsProvider","AnyResolverProviding","AppIntentsPackage","DynamicOptionsProvider","_IntentValueRepresentable","_AssistantIntentsProvider","_GenerativeFunctionExtractable","IntentValueQuery","Resolver"]
JSON
"$SWIFT_BIN/swiftc" -target arm64-apple-ios26.0 -sdk "$SDK" -resource-dir "$SWIFT_RES" -module-name WQFiles -parse-as-library -O \
    -swift-version 5 -module-cache-path "$OUT/ModuleCache" -import-objc-header WQShortcuts.h \
    -Xcc -Xclang -Xcc -fmodule-feature -Xcc -Xclang -Xcc found_incompatible_headers__check_search_paths \
    -Xcc -resource-dir -Xcc "$CLANG_RES" \
    -emit-const-values-path "$OUT/WQShortcutsIntents.swiftconstvalues" \
    -Xfrontend -const-gather-protocols-file -Xfrontend "$OUT/appintents-protocols.json" \
    -c WQShortcuts.swift -o "$SWIFT_OBJ"
[[ -f "$SWIFT_OBJ" ]] || { echo "build failed: swiftc wrote no Shortcuts object" >&2; exit 1; }
echo "WARNING: Metadata.appintents NOT generated on Linux (appintentsmetadataprocessor is Xcode-only) — Shortcuts actions will not appear in the Shortcuts app until the metadata is generated on macOS."
"$SWIFT_BIN/clang" -target arm64-apple-ios26.0 -fobjc-arc -fmodules -arch arm64 \
    -miphoneos-version-min=26.0 -isysroot "$SDK" -fuse-ld="$LD64" -Wl,-platform_version,ios,26.0,27.3 -Wall -O2 \
    -framework UIKit -framework Foundation -framework Security -framework UniformTypeIdentifiers \
    -framework AVKit -framework AVFoundation -framework CoreImage -framework JavaScriptCore \
    WQCore.m WQAccess.m WQLocalization.m WQLaunchServices.m WQUI.m WQSharing.m WQApps.m WQCache.m WQPlistEditor.m WQHexViewer.m WQSQLiteViewer.m WQSQLiteSave.m WQHealth.m WQTrash.m WQArchive.m WQSyntax.m WQMediaStream.m WQScanTask.m WQTheme.m WQWebServer.m WQInspector.m WQShortcuts.m main.m "$SWIFT_OBJ" \
    -L "$SDK/usr/lib/swift" -Xlinker -rpath -Xlinker /usr/lib/swift -lsqlite3 -lz -o "$APP/NVDFiles"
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
(cd "$OUT" && zip -qry ../../wqfiles/NVD-Files-v21-VN.ipa Payload)
# Giu lai 2 file dau vao cho buoc Metadata.appintents tren macOS (xem header):
# build.sh goc can ca .swiftconstvalues va appintents-protocols.json.
cp "$OUT/WQShortcutsIntents.swiftconstvalues" "$OUT/appintents-protocols.json" ../wqfiles/ 2>/dev/null || echo "WARNING: khong giu duoc file metadata inputs (thieu .swiftconstvalues hoac appintents-protocols.json)"
rm -rf "$OUT"
echo "wrote $(pwd)/../wqfiles/NVD-Files-v21-VN.ipa"
ls -lh ../wqfiles/NVD-Files-v21-VN.ipa
sha256sum ../wqfiles/NVD-Files-v21-VN.ipa
