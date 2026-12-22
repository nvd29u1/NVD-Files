#!/usr/bin/env bash
# Build NVD-Files-v301.ipa (NVD Files 3.0.0 build 4, bundle com.NVD.st) tren Linux.
# Dua tren build-nvd21-b14.sh (2.1 build 14, nen WQFiles v0.9.32). Build 4 cua 3.0.0: rebase len WQFiles v0.9.50, giu nguyen tuy bien NVD
# len WQFiles v0.9.50 + them hieu ung giao dien (xem Effects/).
#
# Swift duoc bien dich bang 2 lan swiftc RIENG (cung -module-name WQFiles):
#  (A) WQShortcuts.swift mot minh, y het 2.1 — de file .swiftconstvalues xuat
#      ra giong het build 13 (buoc Metadata.appintents tren macOS dung lai
#      duoc, khong doi input).
#  (B) cac file Swift hieu ung (Effects/): SiriMetalView + BorderBeam x3 +
#      LiquidGlassKit (vendored, MIT) + NVDEffects — khong can bridging
#      header, khong xuat const-values.
# Ca 2 object link chung voi cac file ObjC. .metal (SiriShaders.metal,
# BorderBeam.metal) KHONG bien dich duoc tren Linux — buoc macOS se bien
# dich chung thanh default.metallib roi moi ky lai (xem workflow).
# Min iOS 26.0. Them 3 icon 1024 (light/dark/tinted, hinh lon) vao bundle.
# Ky ad-hoc bang ldid neu co; neu khong thi de chua ky — ky lai bang zsign
# voi entitlements.plist (App Group group.com.NVD.st) o buoc macOS.
#
# LUU Y (Swift, moi o 0.9.30): xem build-nvd21.sh — 3 co bat buoc cho
# swiftc Linux 6.4.2-RELEASE voi SDK 27.3 (-resource-dir Swift cua Apple,
# -fmodule-feature found_incompatible_headers__check_search_paths,
# -resource-dir clang cua toolchain Linux). Thieu 1 trong 3 thi swiftc loi.
set -euo pipefail
cd "$(dirname "$0")"
SWIFT_BIN="${SWIFT_BIN:-/home/hatch/workspace/swift-6.4.2/usr/bin}"
# Tai nguyen Swift cua Apple (prebuilt modules khop SDK 27.3, SwiftShims...).
SWIFT_RES="${SWIFT_RES:-/home/hatch/workspace/xtool-hello-ipa/sdk-out/darwin.xtoolsdk/Developer/Toolchains/XcodeDefault.xctoolchain/usr/lib/swift}"
# Thu muc clang cua toolchain Linux (co stddef.h... tu chua).
CLANG_RES="${CLANG_RES:-/home/hatch/workspace/swift-6.4.2/usr/lib/clang/21}"
SDK="${SDK:-/home/hatch/workspace/xtool-hello-ipa/swiftpm-config/swiftpm/swift-sdks/darwin.artifactbundle/Developer/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS.sdk}"
LD64="${LD64:-/home/hatch/workspace/xtool-hello-ipa/swiftpm-config/swiftpm/swift-sdks/darwin.artifactbundle/toolset/bin/ld64.lld}"
# compiler-rt iOS: cung cap ___isPlatformVersionAtLeast (Swift phat ra khi
# code dung if #available — BorderBeam/LiquidGlassKit dung nhieu). Apple
# clang tu link thu vien nay; clang Linux thi khong.
CLANG_RT="${CLANG_RT:-/home/hatch/workspace/xtool-hello-ipa/swiftpm-config/swiftpm/swift-sdks/darwin.artifactbundle/Developer/Toolchains/XcodeDefault.xctoolchain/usr/lib/clang/21/lib/darwin/libclang_rt.ios.a}"
OUT=build-nvd301
APP=$OUT/Payload/NVDFiles.app
rm -rf "$OUT"; mkdir -p "$APP"
LOG="../wqfiles/logs/build-nvd301.log"
mkdir -p ../wqfiles/logs
exec > >(tee "$LOG") 2>&1
echo "SDK=$SDK"
# (A) Shortcuts actions: y het build-nvd21.sh — file Swift duy nhat cua tac
# gia, -emit-const-values-path xuat file .swiftconstvalues de buoc metadata
# tren macOS dung duoc.
SWIFT_OBJ="$OUT/WQShortcutsIntents.o"
cat > "$OUT/appintents-protocols.json" <<'JSON'
["AppIntent","EntityQuery","AppEntity","TransientEntity","AppEnum","AppShortcutProviding","AppShortcutsProvider","AnyResolverProviding","AppIntentsPackage","DynamicOptionsProvider","_IntentValueRepresentable","_AssistantIntentsProvider","_GenerativeFunctionExtractable","IntentValueQuery","Resolver"]
JSON
"$SWIFT_BIN/swiftc" -target arm64-apple-ios15.0 -sdk "$SDK" -resource-dir "$SWIFT_RES" -module-name WQFiles -parse-as-library -O \
    -swift-version 5 -module-cache-path "$OUT/ModuleCache" -import-objc-header WQShortcuts.h \
    -Xcc -Xclang -Xcc -fmodule-feature -Xcc -Xclang -Xcc found_incompatible_headers__check_search_paths \
    -Xcc -resource-dir -Xcc "$CLANG_RES" \
    -emit-const-values-path "$OUT/WQShortcutsIntents.swiftconstvalues" \
    -Xfrontend -const-gather-protocols-file -Xfrontend "$OUT/appintents-protocols.json" \
    -c WQShortcuts.swift -o "$SWIFT_OBJ"
[[ -f "$SWIFT_OBJ" ]] || { echo "build failed: swiftc wrote no Shortcuts object" >&2; exit 1; }
echo "WARNING: Metadata.appintents NOT generated on Linux (appintentsmetadataprocessor is Xcode-only) — Shortcuts actions will not appear in the Shortcuts app until the metadata is generated on macOS."
# (B) Hieu ung giao dien (Siri + BorderBeam + LiquidGlassKit + NVDEffects).
# Bien dich rieng, khong xuat const-values, de file .swiftconstvalues cua
# buoc (A) giong het build 13.
EFFECTS_OBJ="$OUT/NVDEffects.o"
"$SWIFT_BIN/swiftc" -target arm64-apple-ios15.0 -sdk "$SDK" -resource-dir "$SWIFT_RES" -module-name WQFiles -parse-as-library -O -whole-module-optimization \
    -swift-version 5 -module-cache-path "$OUT/ModuleCache" \
    -Xcc -Xclang -Xcc -fmodule-feature -Xcc -Xclang -Xcc found_incompatible_headers__check_search_paths \
    -Xcc -resource-dir -Xcc "$CLANG_RES" \
    -c Effects/SiriMetalView.swift Effects/BorderBeam.swift Effects/BorderBeamModifier.swift Effects/BeamConfiguration.swift Effects/NVDEffects.swift Effects/LiquidGlassKit/*.swift -o "$EFFECTS_OBJ"
[[ -f "$EFFECTS_OBJ" ]] || { echo "build failed: swiftc wrote no Effects object" >&2; exit 1; }
"$SWIFT_BIN/clang" -target arm64-apple-ios15.0 -fobjc-arc -fmodules -arch arm64 \
    -miphoneos-version-min=15.0 -isysroot "$SDK" -fuse-ld="$LD64" -Wl,-platform_version,ios,15.0,27.3 -Wall -O2 \
    -framework UIKit -framework Foundation -framework Security -framework UniformTypeIdentifiers \
    -framework AVKit -framework AVFoundation -framework CoreImage -framework JavaScriptCore \
    -framework SwiftUI -weak_framework AppIntents -framework Metal -framework MetalKit -framework QuartzCore \
    WQCore.m WQAccess.m WQLocalization.m WQLaunchServices.m WQUI.m WQSharing.m WQApps.m WQCache.m WQPlistEditor.m WQHexViewer.m WQSQLiteViewer.m WQSQLiteSave.m WQHealth.m WQTrash.m WQArchive.m WQSyntax.m WQMediaStream.m WQScanTask.m WQTheme.m WQWebServer.m WQInspector.m WQShortcuts.m WQCrash.m WQHotdog.m WQWindows.m main.m "$SWIFT_OBJ" "$EFFECTS_OBJ" "$CLANG_RT" \
    -L "$SDK/usr/lib/swift" -L "$SWIFT_RES/iphoneos" -Xlinker -rpath -Xlinker /usr/lib/swift -lsqlite3 -lz -o "$APP/NVDFiles"
cp Info.plist "$APP/Info.plist"
cp icons/AppIcon*@*.png "$APP/"
cp icons/AppIcon1024.png icons/AppIcon1024-dark.png icons/AppIcon1024-tinted.png "$APP/"
cp -R vi.lproj en.lproj "$APP/"
mkdir -p "$APP/Themes"
cp themes/*.wqtheme "$APP/Themes/"
# Ghi chu phat hanh trong app (Settings -> Release Notes): chi file NVD
# (RELEASE_NOTES_2.*.md). Cac note goc 0.*.md giu trong repo lam lich su
# nhung KHONG copy vao app — chung nhac WQ Files / worse_query / GitHub.
mkdir -p "$APP/ReleaseNotes"
cp RELEASE_NOTES_2.*.md RELEASE_NOTES_3.*.md "$APP/ReleaseNotes/"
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
(cd "$OUT" && zip -qry ../../wqfiles/NVD-Files-v301.ipa Payload)
# Giu lai 2 file dau vao cho buoc Metadata.appintents tren macOS (xem header):
# build.sh goc can ca .swiftconstvalues va appintents-protocols.json.
cp "$OUT/WQShortcutsIntents.swiftconstvalues" "$OUT/appintents-protocols.json" ../wqfiles/ 2>/dev/null || echo "WARNING: khong giu duoc file metadata inputs (thieu .swiftconstvalues hoac appintents-protocols.json)"
rm -rf "$OUT"
echo "wrote $(pwd)/../wqfiles/NVD-Files-v301.ipa"
ls -lh ../wqfiles/NVD-Files-v301.ipa
sha256sum ../wqfiles/NVD-Files-v301.ipa
