#!/usr/bin/env python3
"""Apply NVD Files 2.1 build 14 personalization to the WQFiles v0.9.32 source.

Run from ~/workspace/nvd-files-v21-b14-src. Mirrors the 2.1 personalization
(apply-nvd-2.1.py), adapted to the 0.9.31-0.9.32 code, which adds:
- 0.9.19: Settings -> App Store Icons (off by default; fetches other
  apps' icons from Apple's public App Store lookup — KEPT as upstream,
  off by default, opt-in like Wi-Fi Sharing); one-word bundle ids fixed;
  Apps list header on iOS 27 fixed.
- 0.9.20: Import Apps Manager backups (.adbk); databases in use are only
  changed together with their -wal/-shm/-journal files.
- 0.9.30: Shortcuts actions (WQShortcuts.swift/.m/.h — the FIRST Swift file
  in the tree; List Folder, Get File, Save File, Copy/Move/Rename/New
  Folder/Delete, Clean App Caches, Back Up App Data; changing files needs
  Settings -> Allow Shortcuts to Change Files, off by default — KEPT as
  upstream); Check for Updates FIXED upstream (it looked in the wrong
  place) — NVD still REMOVES it entirely (see below); Cache Cleaner
  long-press gains Copy Bundle ID; many fixes (Sort by Size rows, folders
  with accented characters, pictures over 4 MB, SQLite/Plist/Hex editors,
  Wi-Fi Sharing now says the connection is not encrypted).
New in 0.9.31-0.9.32 (see §3k, §12, RELEASE_NOTES_2.1.md):
- 0.9.31: Change permissions in Get Info; "Backup was edited" names files;
  Import as Backup fixed on iOS 27.2.1.
- 0.9.32: Back up App Groups; Release Notes in the app (Settings ->
  Release Notes; the notes ship as RELEASE_NOTES_*.md in the bundle);
  file actions work while searching; clearer restore errors naming the
  file; Language works in LiveContainer.
- NVD ships ONLY its own RELEASE_NOTES_2.1.md (Vietnamese): the upstream
  notes name WQ Files / worse_query and link GitHub, so they must not
  reach the bundle. The wq_open_release_notes() web fallback (it opened
  the WQFiles releases page when no notes shipped) is removed too (§3k).
- Effects (§12): Siri iOS 27 animation strip under the Prism hero
  (Effects/SiriMetalView.swift + SiriShaders.metal, MIT Will Suo), glass
  card via vendored LiquidGlassKit 2.1.0 (MIT Muhittin Camdali), plum
  BorderBeam (MIT ismnoiet, shape matches the view: .rounded(22) for the
  strip card, .circle for the round mode button). The .metal files are
  compiled on macOS (see the workflow) into default.metallib; the strip
  is skipped at runtime when Metal or the shaders are unavailable.
The new WQ Prism design (tabs Home/Apps/Clean/Backups) stays the default
alongside the classic start screen.
- Info.plist: NVD Files 2.1 (build 14), bundle com.NVD.st, + vi localization.
- vi.lproj is built by fix-keys-2.1.py (step 11) from the 2.0 vi.lproj table
  + vi_additions21.py (22 new strings in 0.9.19-0.9.30, hand-translated,
  plus 15 Shortcuts action/parameter titles from WQShortcuts.swift,
  which are LocalizedStringResource lookups, not en.lproj keys);
  the table is recovered from the 2.0 vi.lproj itself (same reverse
  transform as 2.0 did from 1.9).
- en.lproj kept as the identity fallback; all other .lproj removed
  (including the new ja.lproj).
- Check for Updates REMOVED ENTIRELY — both the classic and the new Prism
  copies of the method + banner + Settings toggle + UserDefaults keys +
  any reference to source.json / raw.githubusercontent. Binary must have
  zero network access, as in 1.6. (Wi-Fi Sharing is a SEPARATE, opt-in
  local-network feature — it is KEPT, not removed.)
- 0.9.12 Themes: the Default theme IS the plum theme (palette default
  branch + accent fallback + window tint + color-well default are plum);
  Midnight/Sunset/imported themes keep working with their own colors.
  The two shipped .wqtheme files have author "NVD Files".
  0.9.14 Colored Cards: cards take their icon color (or the picked Card
  Color) — that is the feature working as designed; the Default theme
  accent stays plum (wq_theme_accent fallback), and the Card Color well
  defaults to the accent (plum). No extra change.
- 0.9.12 Wi-Fi Sharing: kept, translated, Keychain service renamed to
  com.NVD.st.WiFiSharing. It is opt-in, local-Wi-Fi only, password
  protected (user "wq"), stops when leaving the app.
- Generic-icon bug (1.8): NOT fixed here — research found no usable
  file-based icon source on iOS 27 (the LSD IconsCache is UUID-named
  .isdata with no public decoder and no bundle-ID index, and its
  readability on 27.0 is unproven). No network artwork lookup was added
  either (the build keeps zero network access). The icon chain is
  unchanged from 1.9.
- authorFooter rewritten: single line "NVD Files 2.1 by NVD", no links,
  no worse_query credit, height 40 (as in 1.5/1.6). The Prism About alert
  loses its GitHub button + worse_query credit the same way.
- Signing Help button removed from the health-failure screen (it opened the
  WQFiles GitHub signing docs); Reset Access Cache renumbered 4 -> 3.
- The iOS 18-and-older notice keeps its text but loses the "Cyanide on
  GitHub" button (a GitHub link out of the app).
- Plum UI: nvdHeader banner, plum tint, cache-first tools, nav bar hidden
  on the classic home screen (as in 1.2/1.3/1.5/1.6). The NEW design is kept
  as the default; the plum theme is applied onto it: plum background
  gradient + glows (Plain Background behavior untouched — plain black when
  on), pig logo tile in the hero (replaces the shield), plum nav-bar tint,
  plum window tint, cache-first tools rail, "New Design" and "Plain
  Background" toggle (now in the Theme screen) stays functional.
- Internal renames: [wqfiles] log prefix, wqfiles.* GCD queues -> nvdfiles.*,
  placeholder bundle cz.kolbi.wqfiles -> com.NVD.st, version strip "WQ Files"
  -> "NVD Files", "vi" flag region added.
- WQLocalized keys stay English in code; their Vietnamese values live in
  vi.lproj (so "WQ Files" never reaches the user).
- 0.9.15 health messages name worse_query (keys + one log line in
  WQHealth.m): fix-keys-2.1.py renames it to "the technique" everywhere,
  so the binary stays clean.
"""
import plistlib
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # the tree being personalized

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print("FAIL:", msg)


def replace(path, old, new, count=1):
    p = ROOT / path
    text = p.read_text()
    n = text.count(old)
    if n < count:
        failures.append(f"{path}: expected {count}x {old[:70]!r}, found {n}")
        print(f"FAIL {path}: expected {count}x {old[:70]!r}, found {n}")
        return
    p.write_text(text.replace(old, new, count))
    print(f"{path}: replaced {count}x {old[:60]!r}")


def replace_all(path, old, new):
    p = ROOT / path
    text = p.read_text()
    n = text.count(old)
    if n == 0:
        failures.append(f"{path}: no occurrence of {old[:70]!r}")
        print(f"FAIL {path}: no occurrence of {old[:70]!r}")
        return
    p.write_text(text.replace(old, new))
    print(f"{path}: replaced all {n}x {old[:60]!r}")


def remove_block(path, start_marker, end_marker, what):
    """Remove text from start_marker (inclusive) to end_marker (exclusive)."""
    p = ROOT / path
    text = p.read_text()
    i = text.find(start_marker)
    j = text.find(end_marker, i if i >= 0 else 0)
    if i < 0 or j < 0 or j <= i:
        failures.append(f"{path}: block markers not found for {what}")
        print(f"FAIL {path}: block markers not found for {what}")
        return
    p.write_text(text[:i] + text[j:])
    print(f"{path}: removed {what} ({j - i} chars)")


PLUM = "[UIColor colorWithRed:121.0/255.0 green:26.0/255.0 blue:60.0/255.0 alpha:1.0]"

# --- 1. localizations: keep only vi + en ------------------------------------
# --- 1b. shipped themes: the two .wqtheme files name their author "WQ Files";
# make it "NVD Files". Colors are untouched (Midnight/Sunset keep working).
for _th in ("midnight.wqtheme", "sunset.wqtheme"):
    replace(f"themes/{_th}", '"author": "WQ Files"', '"author": "NVD Files"')


for d in sorted(ROOT.glob("*.lproj")):
    if d.name not in ("vi.lproj", "en.lproj"):
        shutil.rmtree(d)
        print(f"removed {d.name}")
(ROOT / "vi.lproj").mkdir(exist_ok=True)

# --- 2. Info.plist ----------------------------------------------------------
p = ROOT / "Info.plist"
with open(p, "rb") as f:
    d = plistlib.load(f)
check(d["CFBundleIdentifier"] == "cz.kolbi.wqfiles", "Info.plist bundle id")
d["CFBundleDisplayName"] = "NVD Files"
d["CFBundleExecutable"] = "NVDFiles"
d["CFBundleIdentifier"] = "com.NVD.st"
d["CFBundleName"] = "NVDFiles"
d["CFBundleShortVersionString"] = "2.1"
d["CFBundleVersion"] = "14"
# Only en + vi are packaged (all other .lproj dirs were removed above), so
# declare exactly those two — the author's list named 14 languages (0.9.18
# added Japanese), and 1.6 kept that list by mistake (it shipped declaring
# languages it does not have).
d["CFBundleLocalizations"] = ["en", "vi"]
# The .wqtheme file type is declared with the author's UTI + type name
# ("WQ Files Theme" / cz.kolbi.wqfiles.theme) — the only author trace left
# in Info.plist (found by the whole-bundle scan in 1.9; 1.8 missed it).
# Rename it: the code looks themes up by extension ("wqtheme"), never by
# this identifier, so the rename is safe. (0.9.18 added a second document
# type, "ZIP Archive (custom inspector)" on public.zip-archive — it has no
# author UTI, so it is left alone.)
_n_uti = 0
for _dt in d.get("CFBundleDocumentTypes", []):
    if _dt.get("CFBundleTypeName") == "WQ Files Theme":
        _dt["CFBundleTypeName"] = "NVD Files Theme"
        _n_uti += 1
    _dt["LSItemContentTypes"] = ["com.NVD.st.theme" if _x == "cz.kolbi.wqfiles.theme" else _x
                                 for _x in _dt.get("LSItemContentTypes", [])]
for _ut in d.get("UTExportedTypeDeclarations", []):
    if _ut.get("UTTypeIdentifier") == "cz.kolbi.wqfiles.theme":
        _ut["UTTypeIdentifier"] = "com.NVD.st.theme"
        _n_uti += 1
    if _ut.get("UTTypeDescription") == "WQ Files Theme":
        _ut["UTTypeDescription"] = "NVD Files Theme"
        _n_uti += 1
check(_n_uti == 3, f"theme UTI rename (got {_n_uti}, want 3)")
with open(p, "wb") as f:
    plistlib.dump(d, f)
print("Info.plist: NVD Files 2.1 (14), bundle com.NVD.st, +vi")

# --- 3. main.m: remove Check for Updates (BOTH copies: Prism + classic) -----
# 3a. prefs constants
replace("main.m",
        "// Reopen Last Folder (issue #41) and Check for Updates: both on by default.\n"
        "static NSString *const kWQReopenOffPref = @\"WQReopenLastFolderOff\";\n"
        "static NSString *const kWQLastFolderPref = @\"WQLastFolder\";\n"
        "static NSString *const kWQUpdateCheckOffPref = @\"WQUpdateCheckOff\";\n"
        "static NSString *const kWQUpdateCheckedPref = @\"WQUpdateCheckedAt\";",
        "// Reopen Last Folder (issue #41), on by default.\n"
        "// NVD 2.1: Check for Updates removed — NVD Files must not read\n"
        "// WQFiles' GitHub release list. No network access in this build.\n"
        "static NSString *const kWQReopenOffPref = @\"WQReopenLastFolderOff\";\n"
        "static NSString *const kWQLastFolderPref = @\"WQLastFolder\";")
# --- 3c0. the shared update function (NEW in 0.9.30) ----------------------
# 0.9.30 refactored the update check: both checkForUpdate wrappers call
# one file-scope wq_check_for_update(), which fetches source.json from
# raw.githubusercontent.com. Removing only the wrappers would leave the
# URL, the WQUpdateAvailable defaults key and the pref constants in the
# binary — remove the shared function too. Its version helpers
# (WQVersionIsNewer / WQUpdateVersionInSource, static inline in
# WQAccessSafety.h) stay: unused static inlines emit no code.
remove_block("main.m",
             "// Check for Updates, for both start screens: at most every 12 hours, one\n",
             "// Shared by both start screens (new design in a tab bar, classic without).\n",
             "shared wq_check_for_update function")

# --- 3b. the two call sites (Prism home + classic root) -----
replace_all("main.m", "    [self checkForUpdate];\n",
            "    // NVD 2.1: no update check (removed).\n")
# 3c. the Prism copy of the two methods (ends at the @end of the home VC)
remove_block("main.m",
             "// MARK: Update check\n",
             "\n@end",
             "Prism checkForUpdate + showUpdateBanner methods")
# 3c. the classic copy of the two methods
remove_block("main.m",
             "// Check for Updates: at most every 12 hours, one request for the public\n",
             "- (void)showUpdateBanner:(NSString *)version",
             "classic checkForUpdate method")
remove_block("main.m",
             "- (void)showUpdateBanner:(NSString *)version",
             "// Idle: the start screen is the visible screen, the app is active and",
             "classic showUpdateBanner method")
# 3d. the ivars (Prism _updateBanner + _availableVersion, classic _availableVersion)
replace("main.m", "    UIView *_updateBanner;\n", "")
replace("main.m", "    NSString *_availableVersion;\n}\n", "}\n")
replace("main.m", "    NSString *_availableVersion;   // a newer release on GitHub\n", "")

# --- 3e. settings footers (classic + Prism): drop the Check for Updates sentence
replace_all("main.m",
        'WQLocalized(@"Reopen Last Folder: WQ Files starts in the folder you were in. Check for Updates: twice a day WQ Files reads the public release list on GitHub and shows a note when a new version is out; nothing about your device is sent.")',
        'WQLocalized(@"Reopen Last Folder: NVD Files starts in the folder you were in.")')

# --- 3f. classic settings: 11 rows -> 10 (drop "Check for Updates";
# Sharing Password row 7 -> 6, Show Folder Sizes row 8 -> 7, App Store
# Icons row 9 -> 8, Shortcuts row 10 -> 9; New Design row 6 -> 5) --
# (0.9.19 added App Store Icons as row 9 and 0.9.30 added Shortcuts as
# row 10, so the 2.0 row numbers shifted.)
replace("main.m", "    if (section == 2) return 11;   // row 7: Sharing Password, row 8: Show Folder Sizes, row 9: App Store Icons, row 10: Shortcuts",
        "    if (section == 2) return 10;   // row 6: Sharing Password, row 7: Show Folder Sizes, row 8: App Store Icons, row 9: Shortcuts (NVD 2.1: Check for Updates removed)")
# App Store Icons row 9 -> 8 and Shortcuts row 10 -> 9 (their cells are
# handled by early returns above the generic section-2 block).
replace("main.m",
        "    if (indexPath.section == 2 && indexPath.row == 9) {",
        "    if (indexPath.section == 2 && indexPath.row == 8) {")
replace("main.m",
        "    if (indexPath.section == 2 && indexPath.row == 10) {",
        "    if (indexPath.section == 2 && indexPath.row == 9) {")
replace("main.m",
        "    if (indexPath.section == 2 && indexPath.row == 7) {",
        "    if (indexPath.section == 2 && indexPath.row == 6) {")
replace("main.m",
        "        // Rows 0-2, 4-6 and 8 are switches; row 3 is Language, row 7 Sharing Password (above).",
        "        // NVD 2.1: rows 0-2, 4-5 and 7 are switches; row 3 is Language, row 6 Sharing Password (above).\n"
        "        // (Check for Updates removed; App Store Icons is row 8, Shortcuts row 9.)")
replace("main.m",
        "        NSUInteger index = (NSUInteger)(row == 8 ? 6 : row > 3 ? row - 1 : row);",
        "        NSUInteger index = (NSUInteger)(row == 7 ? 5 : row > 3 ? row - 1 : row);")
replace("main.m",
        'c.text = WQLocalized(@[@"Allow Deleting", @"Show Item Counts", @"Keep Data Before Restore", @"Reopen Last Folder", @"Check for Updates", @"New Design", @"Show Folder Sizes"][index]);',
        'c.text = WQLocalized(@[@"Allow Deleting", @"Show Item Counts", @"Keep Data Before Restore", @"Reopen Last Folder", @"New Design", @"Show Folder Sizes"][index]);')
replace("main.m",
        'c.image = [UIImage systemImageNamed:@[@"trash.slash", @"number", @"clock.arrow.circlepath", @"arrow.uturn.forward", @"arrow.down.circle", @"paintbrush", @"externaldrive"][index]];',
        'c.image = [UIImage systemImageNamed:@[@"trash.slash", @"number", @"clock.arrow.circlepath", @"arrow.uturn.forward", @"paintbrush", @"externaldrive"][index]];')
replace("main.m",
        "        toggle.on = row == 1 ? wq_show_item_counts() : row == 2 ? wq_keep_before_restore()\n"
        "                  : row == 4 ? ![defaults boolForKey:kWQReopenOffPref] : row == 5 ? ![defaults boolForKey:kWQUpdateCheckOffPref]\n"
        "                  : row == 6 ? wq_prism_enabled()\n"
        "                  : row == 8 ? wq_show_folder_sizes()\n"
        "                  : wq_deleting_allowed();",
        "        toggle.on = row == 1 ? wq_show_item_counts() : row == 2 ? wq_keep_before_restore()\n"
        "                  : row == 4 ? ![defaults boolForKey:kWQReopenOffPref]\n"
        "                  : row == 5 ? wq_prism_enabled()\n"
        "                  : row == 7 ? wq_show_folder_sizes()\n"
        "                  : wq_deleting_allowed();")
replace("main.m",
        "            if (row == 1) [defaults setBool:on forKey:kWQShowItemCountsPref];\n"
        "            else if (row == 8) [defaults setBool:on forKey:kWQShowFolderSizesPref];\n"
        "            else if (row == 2) wq_set_keep_before_restore(on);\n"
        "            else if (row == 4) { [defaults setBool:!on forKey:kWQReopenOffPref]; if (!on) [defaults removeObjectForKey:kWQLastFolderPref]; }\n"
        "            else if (row == 5) [defaults setBool:!on forKey:kWQUpdateCheckOffPref];\n"
        "            else if (row == 6) { wq_set_prism_enabled(on); wq_apply_design(); }",
        "            if (row == 1) [defaults setBool:on forKey:kWQShowItemCountsPref];\n"
        "            else if (row == 7) [defaults setBool:on forKey:kWQShowFolderSizesPref];\n"
        "            else if (row == 2) wq_set_keep_before_restore(on);\n"
        "            else if (row == 4) { [defaults setBool:!on forKey:kWQReopenOffPref]; if (!on) [defaults removeObjectForKey:kWQLastFolderPref]; }\n"
        "            else if (row == 5) { wq_set_prism_enabled(on); wq_apply_design(); }")
# The Sharing-Password row check occurs twice (cellForRow + didSelectRow):
# the replace above takes the first (cellForRow); this one takes didSelectRow.
replace_all("main.m",
        "    if (indexPath.section == 2 && indexPath.row == 7) {\n"
        "        __weak UITableView *table = tableView;",
        "    if (indexPath.section == 2 && indexPath.row == 6) {\n"
        "        __weak UITableView *table = tableView;")

# --- 3g. Prism settings: 8 rows -> 7 (drop "Check for Updates"; Theme row
# 7 -> 6, Show Folder Sizes row 6 -> 5; Plain Background moved into the
# Theme screen in 0.9.12) ----------------------------------------------------
# (0.9.14 added Show Folder Sizes as row 6 and 0.9.18 added the Inspectors
# row in section 1, so the 1.9 row numbers shifted.)
replace("main.m", "    return section == 0 ? 10 : section == 1 ? 6 : 1;   // row 6: Show Folder Sizes, row 7: Theme, row 8: App Store Icons, row 9: Shortcuts; section 1 row 2: Inspectors, row 4: Release Notes",
        "    return section == 0 ? 9 : section == 1 ? 6 : 1;   // row 5: Show Folder Sizes, row 6: Theme, row 7: App Store Icons, row 8: Shortcuts; section 1 row 2: Inspectors, row 4: Release Notes (NVD 2.1: Check for Updates removed)")
# Theme row check occurs twice (cellForRow + didSelectRow); both move 7 -> 6.
replace_all("main.m", "    if (indexPath.section == 0 && indexPath.row == 7) {",
        "    if (indexPath.section == 0 && indexPath.row == 6) {")
# NOW renumber the rows after Theme (order matters — see above).
replace("main.m", "    if (indexPath.section == 0 && indexPath.row == 8) {",
        "    if (indexPath.section == 0 && indexPath.row == 7) {")
replace("main.m", "    if (indexPath.section == 0 && indexPath.row == 9) {",
        "    if (indexPath.section == 0 && indexPath.row == 8) {")
replace("main.m",
        'NSArray<NSString *> *titles = @[@"Allow Deleting", @"Show Item Counts", @"Keep Data Before Restore", @"Reopen Last Folder", @"Check for Updates", @"New Design", @"Show Folder Sizes"];',
        'NSArray<NSString *> *titles = @[@"Allow Deleting", @"Show Item Counts", @"Keep Data Before Restore", @"Reopen Last Folder", @"New Design", @"Show Folder Sizes"];')
replace("main.m",
        'NSArray<NSString *> *symbols = @[@"trash.slash", @"number", @"clock.arrow.circlepath", @"arrow.uturn.forward", @"arrow.down.circle", @"paintbrush", @"externaldrive"];',
        'NSArray<NSString *> *symbols = @[@"trash.slash", @"number", @"clock.arrow.circlepath", @"arrow.uturn.forward", @"paintbrush", @"externaldrive"];')
replace("main.m",
        "        toggle.on = indexPath.row == 1 ? wq_show_item_counts()\n"
        "                   : indexPath.row == 2 ? wq_keep_before_restore()\n"
        "                   : indexPath.row == 3 ? ![defaults boolForKey:kWQReopenOffPref]\n"
        "                   : indexPath.row == 4 ? ![defaults boolForKey:kWQUpdateCheckOffPref]\n"
        "                   : indexPath.row == 5 ? wq_prism_enabled()\n"
        "                   : indexPath.row == 6 ? wq_show_folder_sizes()\n"
        "                   : wq_deleting_allowed();",
        "        // NVD 2.1: Check for Updates removed (was row 4); New Design is\n"
        "        // now row 4, Show Folder Sizes row 5.\n"
        "        toggle.on = indexPath.row == 1 ? wq_show_item_counts()\n"
        "                   : indexPath.row == 2 ? wq_keep_before_restore()\n"
        "                   : indexPath.row == 3 ? ![defaults boolForKey:kWQReopenOffPref]\n"
        "                   : indexPath.row == 4 ? wq_prism_enabled()\n"
        "                   : indexPath.row == 5 ? wq_show_folder_sizes()\n"
        "                   : wq_deleting_allowed();")
replace("main.m",
        "            else if (indexPath.row == 6) [defaults setBool:on forKey:kWQShowFolderSizesPref];",
        "            else if (indexPath.row == 5) [defaults setBool:on forKey:kWQShowFolderSizesPref];")
replace("main.m",
        "            } else if (indexPath.row == 4) [defaults setBool:!on forKey:kWQUpdateCheckOffPref];\n"
        "            else if (indexPath.row == 5) {",
        "            } else if (indexPath.row == 4) {")

# --- 3h. Prism About alert: drop the worse_query credit + GitHub button -----
replace("main.m",
        '        NSString *version = [NSString stringWithFormat:@"%@\\n\\n%@", wq_app_version_line(), WQLocalizedNullable(@"Sandbox escape: worse_query by @forcequitOS")];\n'
        '        UIAlertController *alert = wq_alert_controller(@"WQ Files", version, UIAlertControllerStyleAlert);\n'
        '        [alert addAction:wq_alert_action(@"GitHub", UIAlertActionStyleDefault, ^(UIAlertAction *__unused a) {\n'
        '            [UIApplication.sharedApplication openURL:[NSURL URLWithString:@"https://github.com/kolbicz/WQFiles"] options:@{} completionHandler:nil];\n'
        '        })];\n'
        '        [alert addAction:wq_alert_action(@"OK", UIAlertActionStyleCancel, nil)];',
        '        // NVD 2.1: About shows only name + version (no credit line, no GitHub button).\n'
        '        UIAlertController *alert = wq_alert_controller(@"NVD Files", wq_app_version_line(), UIAlertControllerStyleAlert);\n'
        '        [alert addAction:wq_alert_action(@"OK", UIAlertActionStyleCancel, nil)];')

# --- 3i. iOS 18-and-older notice: drop the "Cyanide on GitHub" button -------
remove_block("main.m",
             '    UIButtonConfiguration *config = [UIButtonConfiguration filledButtonConfiguration];\n'
             '    config.title = WQLocalized(@"Cyanide on GitHub");',
             '    UIStackView *stack = [[UIStackView alloc] initWithArrangedSubviews:@[icon, title, body, cyanide]];',
             "Cyanide on GitHub button")
replace("main.m",
        '    UIStackView *stack = [[UIStackView alloc] initWithArrangedSubviews:@[icon, title, body, cyanide]];',
        '    // NVD 2.1: the Cyanide GitHub button is removed; the notice text stays.\n'
        '    UIStackView *stack = [[UIStackView alloc] initWithArrangedSubviews:@[icon, title, body]];')

# --- 3k. Release Notes web fallback (NEW in 0.9.32): when no notes ship,
# the row opened the WQFiles releases page on GitHub. NVD ships its own
# notes in the bundle, so the fallback never triggers — but the URL literal
# would still reach the binary and fail the zero-trace scan. Drop it.
replace("main.m",
        '    [UIApplication.sharedApplication openURL:[NSURL URLWithString:@"https://github.com/kolbicz/WQFiles/releases"] options:@{} completionHandler:nil];',
        '    // NVD 2.1 build 14: no web fallback — the notes ship in the app;\n'
        '    // without them the row does nothing instead of opening a browser.')

# --- 3j. Wi-Fi Sharing keychain service: the author used "WQFiles.WiFiSharing"
# as the Keychain service name; rename it so no "WQFiles" literal survives in
# the binary. Safe: the feature is new in 0.9.12, so no 1.8 install has a
# saved sharing password to lose.
replace("WQWebServer.m", '@"WQFiles.WiFiSharing"', '@"com.NVD.st.WiFiSharing"')

# --- 4. main.m: authorFooter rewrite (1.5/1.6 style) --------------------------
remove_block("main.m",
             '// "by kolbicz" with GitHub and X links, under the last section.\n',
             "- (NSInteger)numberOfSectionsInTableView:(UITableView *)tableView { return 4; }",
             "authorFooter method")
footer = '''// NVD Files 1.5: footer is one line only — no author links, no
// worse_query credit (those stay in LICENSE / README, not in the app).
- (UIView *)authorFooter
{
    UIView *footer = [[UIView alloc] initWithFrame:CGRectMake(0, 0, 320, 40)];
    UILabel *by = [UILabel new];
    NSDictionary *info = NSBundle.mainBundle.infoDictionary;
    by.text = [NSString stringWithFormat:@"NVD Files %@ by NVD",
               info[@"CFBundleShortVersionString"] ?: @"?"];
    by.font = [UIFont preferredFontForTextStyle:UIFontTextStyleFootnote];
    by.textColor = UIColor.secondaryLabelColor;

    UIStackView *stack = [[UIStackView alloc] initWithArrangedSubviews:@[by]];
    stack.axis = UILayoutConstraintAxisVertical;
    stack.alignment = UIStackViewAlignmentCenter;
    stack.spacing = 8;
    stack.translatesAutoresizingMaskIntoConstraints = NO;
    [footer addSubview:stack];
    [NSLayoutConstraint activateConstraints:@[
        [stack.centerXAnchor constraintEqualToAnchor:footer.centerXAnchor],
        [stack.topAnchor constraintEqualToAnchor:footer.topAnchor constant:8],
    ]];
    return footer;
}

'''
p = ROOT / "main.m"
text = p.read_text()
anchor = "- (NSInteger)numberOfSectionsInTableView:(UITableView *)tableView { return 4; }"
# 0.9.31 added a second "{ return 4; }" (WQPermissionsViewController); the
# classic root's is the LAST one — insert before that, not the first.
idxs = [j for j in range(len(text)) if text.startswith(anchor, j)]
check(len(idxs) == 2, "numberOfSections anchors (Permissions + classic)")
text = text[:idxs[-1]] + footer + text[idxs[-1]:]
p.write_text(text)
print("main.m: authorFooter rewritten (NVD Files 2.1 by NVD, height 40)")

# --- 4b. Prism home buildFooter: same treatment (second footer) -------------
# The new-design Home tab has its OWN footer with the same GitHub/X links
# and worse_query credit as the classic authorFooter — rewrite it to the
# same one line.
remove_block("main.m",
             "- (UIView *)buildFooter\n{\n",
             "- (void)rebuildLocations\n",
             "Prism buildFooter method")
p = ROOT / "main.m"
text = p.read_text()
anchor2 = "- (void)rebuildLocations\n"
# Two definitions exist (Prism home + classic root); the replace inserts
# before the FIRST one, which is the Prism home's — the right place.
check(text.count(anchor2) == 2, "rebuildLocations anchors (Prism + classic)")
prism_footer = '''- (UIView *)buildFooter
{
    // NVD 2.1: footer is one line only — no author links, no worse_query
    // credit (those stay in LICENSE / README, not in the app).
    UILabel *version = [UILabel new];
    version.text = [NSString stringWithFormat:@"NVD Files %@ by NVD",
                    NSBundle.mainBundle.infoDictionary[@"CFBundleShortVersionString"] ?: @"?"];
    version.font = [UIFont monospacedSystemFontOfSize:9 weight:UIFontWeightRegular];
    version.textColor = UIColor.tertiaryLabelColor;
    version.textAlignment = NSTextAlignmentCenter;

    UIStackView *stack = [[UIStackView alloc] initWithArrangedSubviews:@[version]];
    stack.axis = UILayoutConstraintAxisVertical;
    stack.alignment = UIStackViewAlignmentCenter;
    stack.spacing = 7;
    return stack;
}

'''
text = text.replace(anchor2, prism_footer + anchor2, 1)
p.write_text(text)
print("main.m: Prism buildFooter rewritten (NVD Files 2.1 by NVD)")

# --- 5. main.m: plum UI — banner, tint, tools order, hidden nav bar --------
p = ROOT / "main.m"
text = p.read_text()
anchor = "    self.tableView.tableFooterView = [self authorFooter];"
check(text.count(anchor) == 1, "footer attach anchor")
header = '''// NVD Files 1.1: plum header banner with the green pig logo, so the home
// screen no longer looks like WQFiles.
- (UIView *)nvdHeader
{
    CGFloat width = UIScreen.mainScreen.bounds.size.width;
    UIView *header = [[UIView alloc] initWithFrame:CGRectMake(0, 0, width, 132)];
    header.backgroundColor = [UIColor colorWithRed:121.0/255.0 green:26.0/255.0 blue:60.0/255.0 alpha:1.0];
    NSString *iconPath = [NSBundle.mainBundle pathForResource:@"AppIcon60x60@3x" ofType:@"png"];
    UIImageView *icon = [[UIImageView alloc] initWithImage:[UIImage imageWithContentsOfFile:iconPath]];
    icon.frame = CGRectMake((width - 64) / 2, 12, 64, 64);
    icon.layer.cornerRadius = 14;
    icon.clipsToBounds = YES;
    icon.autoresizingMask = UIViewAutoresizingFlexibleLeftMargin | UIViewAutoresizingFlexibleRightMargin;
    UILabel *title = [[UILabel alloc] initWithFrame:CGRectMake(0, 80, width, 26)];
    title.text = @"NVD Files";
    title.font = [UIFont boldSystemFontOfSize:20];
    title.textColor = UIColor.whiteColor;
    title.textAlignment = NSTextAlignmentCenter;
    title.autoresizingMask = UIViewAutoresizingFlexibleWidth;
    UILabel *sub = [[UILabel alloc] initWithFrame:CGRectMake(0, 106, width, 18)];
    sub.text = @"Quản lý tệp ứng dụng · Dọn bộ nhớ đệm";
    sub.font = [UIFont systemFontOfSize:13];
    sub.textColor = [UIColor colorWithWhite:1.0 alpha:0.85];
    sub.textAlignment = NSTextAlignmentCenter;
    sub.autoresizingMask = UIViewAutoresizingFlexibleWidth;
    [header addSubview:icon];
    [header addSubview:title];
    [header addSubview:sub];
    return header;
}

'''
idx = text.index(anchor)
vd = text.rfind("- (void)viewDidLoad", 0, idx)
check(vd > 0, "viewDidLoad for banner insert")
text = text[:vd] + header + text[vd:]
text = text.replace(anchor, "    self.tableView.tableHeaderView = [self nvdHeader];\n" + anchor, 1)
p.write_text(text)
print("main.m: nvdHeader banner + tableHeaderView added (classic home)")

# 5b. hide nav bar on classic home screen (1.3)
replace("main.m",
        "- (void)viewWillAppear:(BOOL)animated\n"
        "{\n"
        "    [super viewWillAppear:animated];\n"
        "    // The Language row shows the choice made in the language list.",
        "// NVD Files 1.3: hide the navigation bar on the home screen only, so the\n"
        "// plum banner sits at the very top (no big \"NVD Files\" title above it).\n"
        "// Child screens get the bar back when pushed, and it hides again on return.\n"
        "- (void)viewWillAppear:(BOOL)animated\n"
        "{\n"
        "    [super viewWillAppear:animated];\n"
        "    [self.navigationController setNavigationBarHidden:YES animated:animated];\n"
        "    // The Language row shows the choice made in the language list.")
replace("main.m",
        "    if (self.isViewLoaded && self.tableView.numberOfSections > 2)\n"
        "        [self.tableView reloadRowsAtIndexPaths:@[[NSIndexPath indexPathForRow:3 inSection:2]] withRowAnimation:UITableViewRowAnimationNone];\n"
        "}",
        "    if (self.isViewLoaded && self.tableView.numberOfSections > 2)\n"
        "        [self.tableView reloadRowsAtIndexPaths:@[[NSIndexPath indexPathForRow:3 inSection:2]] withRowAnimation:UITableViewRowAnimationNone];\n"
        "}\n"
        "\n"
        "- (void)viewWillDisappear:(BOOL)animated\n"
        "{\n"
        "    [super viewWillDisappear:animated];\n"
        "    [self.navigationController setNavigationBarHidden:NO animated:animated];\n"
        "}")

# 5c. classic tools order: cache cleaner first, apps second
replace("main.m",
        'NSArray *tools = @[@[@"Apps", @"square.grid.3x3"], @[@"Cache Cleaner", @"trash"], @[@"Go to Path…", @"arrow.right.circle"],',
        '        // NVD Files 1.1: the two main tools first — cache cleaning, then apps.\n'
        '        NSArray *tools = @[@[@"Cache Cleaner", @"trash"], @[@"Apps", @"square.grid.3x3"], @[@"Go to Path…", @"arrow.right.circle"],')
replace("main.m",
        "    } else if (indexPath.row == 0) {\n"
        "        if (!_apps || _apps.parentViewController) _apps = [WQAppsViewController new];\n"
        "        next = _apps;\n"
        "    } else if (indexPath.row == 1) {\n"
        "        if (!_cacheCleaner || _cacheCleaner.parentViewController) _cacheCleaner = [WQCacheCleanerViewController new];\n"
        "        next = _cacheCleaner;",
        "    } else if (indexPath.row == 0) {\n"
        "        if (!_cacheCleaner || _cacheCleaner.parentViewController) _cacheCleaner = [WQCacheCleanerViewController new];\n"
        "        next = _cacheCleaner;\n"
        "    } else if (indexPath.row == 1) {\n"
        "        if (!_apps || _apps.parentViewController) _apps = [WQAppsViewController new];\n"
        "        next = _apps;")

# 5d. plum tint: in 0.9.12 the accent comes from wq_theme_accent(), whose
# fallback is made plum in WQUI.m (§7c); the window tint follows the accent
# via applyThemeTint (also §7c). In 0.9.14 the author changed the hero Quick
# Check button to use wq_theme_accent() too (was a hardcoded blue in 0.9.13),
# so there is nothing left to retint here — just check the accent is used.
check("    _quickButton.tintColor = wq_theme_accent();" in (ROOT / "main.m").read_text(),
      "quickButton uses wq_theme_accent (plum via §7c)")

# 5e. Prism hero: pig logo tile replaces the shield tile
replace("main.m",
        '    WQPrismIconTile *shield = [[WQPrismIconTile alloc] initWithSymbol:@"checkmark.shield.fill" tone:@"mint" size:58];\n'
        '    [shield setContentCompressionResistancePriority:UILayoutPriorityRequired forAxis:UILayoutConstraintAxisHorizontal];\n'
        '\n'
        '    UIStackView *row = [[UIStackView alloc] initWithArrangedSubviews:@[text, shield]];',
        '    // NVD 2.1: the green pig logo replaces the shield tile in the hero.\n'
        '    NSString *pigPath = [NSBundle.mainBundle pathForResource:@"AppIcon60x60@3x" ofType:@"png"];\n'
        '    UIImageView *pig = [[UIImageView alloc] initWithImage:[UIImage imageWithContentsOfFile:pigPath]];\n'
        '    pig.frame = CGRectMake(0, 0, 58, 58);\n'
        '    pig.layer.cornerRadius = 13;\n'
        '    pig.clipsToBounds = YES;\n'
        '    [pig setContentCompressionResistancePriority:UILayoutPriorityRequired forAxis:UILayoutConstraintAxisHorizontal];\n'
        '\n'
        '    UIStackView *row = [[UIStackView alloc] initWithArrangedSubviews:@[text, pig]];')

# 5f. Prism tools rail: cache cleaner first, apps second (same order as classic)
replace("main.m",
        '        @[@"Apps", @"square.grid.3x3.fill", @"sky", @"App Data"],\n'
        '        @[@"Cache Cleaner", @"sparkles", @"mint", @"Library/Caches"],',
        '        // NVD 2.1: cache cleaning first, then apps (same order as classic).\n'
        '        @[@"Cache Cleaner", @"sparkles", @"mint", @"Library/Caches"],\n'
        '        @[@"Apps", @"square.grid.3x3.fill", @"sky", @"App Data"],')
replace("main.m",
        "    switch (sender.tag) {\n"
        "        case 0: [self openTab:1]; break;\n"
        "        case 1: [self openTab:2]; break;",
        "    switch (sender.tag) {\n"
        "        case 0: [self openTab:2]; break;\n"
        "        case 1: [self openTab:1]; break;")

# --- 6. main.m: remove Signing Help button (health screen) -------------------
replace("main.m",
        "// The buttons under the checks: 0 Try Again, 1 Log, 3 Signing Help (when\n"
        "// the App Group is missing), 4 Reset Access Cache (when no folder opens),\n"
        "// 2 Continue Anyway.",
        "// The buttons under the checks: 0 Try Again, 1 Log,\n"
        "// 3 Reset Access Cache (when no folder opens), 2 Continue Anyway.\n"
        "// NVD 2.1: the Signing Help button (it opened the WQFiles GitHub\n"
        "// signing docs) is removed; Reset Access Cache renumbered 4 -> 3.\n"
        "// (0.9.15: Reset Access Cache is also hidden where Apple patched\n"
        "// worse_query — the wq_worse_query_patched() guard stays.)")
replace("main.m", "    if (noGroup) return @[@0, @1, @3, @2];",
        "    if (noGroup) return @[@0, @1, @2];")
replace("main.m", "    return noAccess && !wq_worse_query_patched() ? @[@0, @4, @1, @2] : @[@0, @1, @2];",
        "    return noAccess && !wq_worse_query_patched() ? @[@0, @3, @1, @2] : @[@0, @1, @2];")
replace("main.m",
        '        NSArray *titles = @[@"Try Again", @"Log", @"Continue Anyway", @"Signing Help", @"Reset Access Cache"];',
        '        NSArray *titles = @[@"Try Again", @"Log", @"Continue Anyway", @"Reset Access Cache"];')
replace("main.m",
        "        case 3:\n"
        "            [UIApplication.sharedApplication openURL:[NSURL URLWithString:@\"https://github.com/kolbicz/WQFiles#signing-the-app-group\"]\n"
        "                                             options:@{} completionHandler:nil];\n"
        "            break;\n"
        "        case 4:\n"
        "            [self resetAccessCache];\n"
        "            break;",
        "        case 3:\n"
        "            [self resetAccessCache];\n"
        "            break;")

# --- 7. WQUI.m ----------------------------------------------------------------
replace("WQUI.m", '@"WQ Files %@ (%@)"', '@"NVD Files %@ (%@)"')
replace("WQUI.m", '@"cz.kolbi.wqfiles.no-such-app"', '@"com.NVD.st.no-such-app"')
replace("WQUI.m", 'dispatch_queue_create("wqfiles.io", DISPATCH_QUEUE_SERIAL)',
        'dispatch_queue_create("nvdfiles.io", DISPATCH_QUEUE_SERIAL)')
# 7b. Plum background: in 0.9.12 the backdrop colors moved into
# wq_prism_palette() (WQUI.m) — the Default branch at its end. Theme,
# Custom Color and Plain Background branches are untouched: an imported
# theme brings its own colors, a picked color tints, plain stays black/white.
replace("WQUI.m",
        "    if (dark) {\n"
        "        p.baseTop = [UIColor colorWithRed:0.024 green:0.033 blue:0.062 alpha:1];\n"
        "        p.baseBottom = [UIColor colorWithRed:0.043 green:0.063 blue:0.125 alpha:1];\n"
        "        p.glows = @[[UIColor colorWithRed:0.30 green:0.42 blue:0.95 alpha:0.62], [UIColor colorWithRed:0.55 green:0.36 blue:0.95 alpha:0.48],\n"
        "                    [UIColor colorWithRed:0.12 green:0.76 blue:0.66 alpha:0.32], [UIColor colorWithRed:0.95 green:0.34 blue:0.60 alpha:0.22]];\n"
        "    } else {\n"
        "        p.baseTop = [UIColor colorWithRed:0.92 green:0.95 blue:1.0 alpha:1];\n"
        "        p.baseBottom = [UIColor colorWithRed:0.86 green:0.91 blue:1.0 alpha:1];\n"
        "        p.glows = @[[UIColor colorWithRed:0.56 green:0.69 blue:1.0 alpha:0.48], [UIColor colorWithRed:0.78 green:0.65 blue:1.0 alpha:0.38],\n"
        "                    [UIColor colorWithRed:0.52 green:0.92 blue:0.84 alpha:0.30], [UIColor colorWithRed:1.0 green:0.72 blue:0.84 alpha:0.24]];\n"
        "    }",
        "    // NVD 2.1: plum background (RGB 121,26,60) as the Default theme.\n"
        "    if (dark) {\n"
        "        p.baseTop = [UIColor colorWithRed:0.10 green:0.03 blue:0.06 alpha:1];\n"
        "        p.baseBottom = [UIColor colorWithRed:0.23 green:0.05 blue:0.11 alpha:1];\n"
        "        p.glows = @[[UIColor colorWithRed:0.47 green:0.10 blue:0.24 alpha:0.62], [UIColor colorWithRed:0.80 green:0.38 blue:0.52 alpha:0.48],\n"
        "                    [UIColor colorWithRed:0.60 green:0.15 blue:0.30 alpha:0.32], [UIColor colorWithRed:0.90 green:0.55 blue:0.65 alpha:0.22]];\n"
        "    } else {\n"
        "        p.baseTop = [UIColor colorWithRed:0.98 green:0.93 blue:0.94 alpha:1];\n"
        "        p.baseBottom = [UIColor colorWithRed:0.94 green:0.85 blue:0.88 alpha:1];\n"
        "        p.glows = @[[UIColor colorWithRed:0.72 green:0.35 blue:0.47 alpha:0.48], [UIColor colorWithRed:0.85 green:0.55 blue:0.65 alpha:0.38],\n"
        "                    [UIColor colorWithRed:0.60 green:0.25 blue:0.38 alpha:0.30], [UIColor colorWithRed:0.95 green:0.70 blue:0.78 alpha:0.24]];\n"
        "    }")

# 7c. Plum accent: wq_theme_accent() falls back to blue when the active theme
# has no accent (the Default theme has none). Make the fallback plum, so the
# nav bar, tab bar and (via applyThemeTint) the window tint are plum.
replace("WQTheme.m",
        "        return accent ?: [UIColor colorWithRed:0.37 green:0.50 blue:1.0 alpha:1.0];",
        "        return accent ?: [UIColor colorWithRed:121.0/255.0 green:26.0/255.0 blue:60.0/255.0 alpha:1.0];  // NVD 2.1: was blue")
# 7c. applyThemeTint (main.m): without a theme accent the window tint was
# left nil (system default). Give the Default theme the plum tint instead.
replace("main.m",
        "    self.window.tintColor = accent ? wq_theme_accent() : nil;",
        "    self.window.tintColor = accent ? wq_theme_accent() : [UIColor colorWithRed:121.0/255.0 green:26.0/255.0 blue:60.0/255.0 alpha:1.0];  // NVD 2.1: Default theme keeps the plum tint")
# 7c. Custom Color picker (WQTheme.m): the color well's default was blue.
replace("WQTheme.m",
        "            well.selectedColor = wq_prism_background_color() ?: [UIColor colorWithRed:0.30 green:0.42 blue:0.95 alpha:1];",
        "            well.selectedColor = wq_prism_background_color() ?: [UIColor colorWithRed:121.0/255.0 green:26.0/255.0 blue:60.0/255.0 alpha:1.0];  // NVD 2.1: was blue")
# 7d. Scan queue label (new in 0.9.11): same rename as the other queues.
replace("WQUI.m", 'dispatch_queue_create("wqfiles.scans",',
        'dispatch_queue_create("nvdfiles.scans",')

# "vi" flag region: upstream 0.9.12 already ships @"vi": @"VN" (official
# Vietnamese landed in 0.9.11), so the 1.8 "add vi flag" edit is unnecessary.
check('"vi": @"VN"' in (ROOT / "main.m").read_text(), "vi flag region present")

# --- 8. WQAccess.m: log strings + prefix --------------------------------------
replace("WQAccess.m", 'NSLog(@"[wqfiles] %@", line);', 'NSLog(@"[nvdfiles] %@", line);')
# 0.9.12 adds WQScanTask.m, which logs its own save failure with the same
# [wqfiles] prefix — rename it too.
replace("WQScanTask.m", 'NSLog(@"[wqfiles] Cannot save scan task %@; in-memory results retained", _name);',
        'NSLog(@"[nvdfiles] Cannot save scan task %@; in-memory results retained", _name);')
replace_all("WQAccess.m", "outside WQ Files (ids up to", "outside NVD Files (ids up to")
replace_all("WQAccess.m", "only resolves WQ Files' own files", "only resolves NVD Files' own files")

# --- 9. queue labels -----------------------------------------------------------
replace("WQHexViewer.m", 'dispatch_queue_create("wqfiles.hex", DISPATCH_QUEUE_SERIAL)',
        'dispatch_queue_create("nvdfiles.hex", DISPATCH_QUEUE_SERIAL)')
replace("WQHexViewer.m", 'dispatch_queue_create("wqfiles.hex.search",',
        'dispatch_queue_create("nvdfiles.hex.search",')
replace("WQSQLiteViewer.m", 'dispatch_queue_create("wqfiles.sqlite", DISPATCH_QUEUE_SERIAL)',
        'dispatch_queue_create("nvdfiles.sqlite", DISPATCH_QUEUE_SERIAL)')
replace("main.m", 'dispatch_queue_create("wqfiles.folder-search", DISPATCH_QUEUE_SERIAL)',
        'dispatch_queue_create("nvdfiles.folder-search", DISPATCH_QUEUE_SERIAL)')

# --- 10. leftover checks (string literals only; // header comments and
# #pragma marks naming the original technique are source-only and never
# reach the binary — the binary scan after the build is authoritative) -----
import re as _re
_LIT = _re.compile(r'(@?)"((?:[^"\\\n]|\\.)*)"')  # @"..." and plain C strings, single-line only (see fix-keys-2.1.py)
for f in ["main.m", "WQAccess.m", "WQUI.m", "WQApps.m", "WQCache.m", "WQHealth.m",
          "WQHexViewer.m", "WQSQLiteViewer.m", "WQWebServer.m", "WQTheme.m",
          "WQScanTask.m", "WQInspector.m", "WQShortcuts.m", "WQShortcuts.swift"]:
    for m in _LIT.finditer((ROOT / f).read_text()):
        for bad in ["github.com", "kolbicz", "forcequitOS", "cz.kolbi"]:
            if bad in m.group(2):
                failures.append(f"{f}: literal contains {bad!r}")
                print(f"FAIL {f}: literal contains {bad!r}")
    n_wq = sum(1 for m in _LIT.finditer((ROOT / f).read_text())
               if "WQ Files" in m.group(2) or "WQFiles" in m.group(2) or "WQ FILES" in m.group(2))
    print(f"{f}: 'WQ Files'/'WQFiles' literals: {n_wq} (fixed by fix-keys-2.1.py)")
print("leftover check done (key renames are step 11; Swift literals are\n"
      "renamed by fix-keys-2.1.py, which also scans *.swift)")

# --- 10b. rename wq_worse_query_patched -> wq_technique_patched -----------
# 0.9.15 added this function (WQHealth.h/.m, called from main.m's health
# actions guard). Its NAME contains "worse_query", which would leak into
# the binary's symbol table and fail the zero-trace scan — the technique
# must not be named anywhere in the binary, same rule as 1.5/1.6. It is an
# internal C function, so the rename is mechanical: declaration, definition,
# the one call site in main.m, and the §6 comment that names it.
# (WQWorseQueryPatchedBuild is a different, CamelCase helper — its name has
# no underscores, so it does not match the scan term.)
for _f, _n in (("WQHealth.h", 1), ("WQHealth.m", 1), ("main.m", 2)):
    _p = ROOT / _f
    _t = _p.read_text()
    _c = _t.count("wq_worse_query_patched")
    check(_c == _n, f"{_f}: wq_worse_query_patched occurrences (got {_c}, want {_n})")
    _p.write_text(_t.replace("wq_worse_query_patched", "wq_technique_patched"))
    print(f"{_f}: renamed wq_worse_query_patched -> wq_technique_patched ({_c}x)")

# --- 12. Effects: Siri strip under the Prism hero -------------------------
# NVDEffects.h declares the @_cdecl entry point from NVDEffects.swift
# (Effects/NVDEffects.swift). The strip is a glass card (vendored
# LiquidGlassKit) holding the Siri Metal animation (Wave / Fluid Dots,
# round mode button) with a plum BorderBeam whose shape matches the view
# (.rounded(22) for the card, .circle for the round button — never a
# square beam on a round button). It returns nil when Metal or the shader
# library is unavailable, so the home screen stays intact anywhere.
replace("main.m", '#import "WQMediaStream.h"', '#import "WQMediaStream.h"\n#import "NVDEffects.h"')
replace("main.m",
        "    [_contentStack addArrangedSubview:glass];\n    [self updateHealthUI];",
        "    [_contentStack addArrangedSubview:glass];\n"
        "    // NVD 2.1 build 14: Siri animation strip (Metal) in a glass card\n"
        "    // with a plum border beam, under the hero. nvd_siri_strip_view()\n"
        "    // returns nil when Metal or the shader library is unavailable.\n"
        "    UIView *siriStrip = nvd_siri_strip_view();\n"
        "    if (siriStrip) [_contentStack addArrangedSubview:siriStrip];\n"
        "    [self updateHealthUI];")

# --- 11. rename localization keys (see fix-keys-2.1-b14.py) -----------------
import subprocess
r = subprocess.run([sys.executable, str(ROOT / "fix-keys-2.1-b14.py")],
                   capture_output=True, text=True)
print(r.stdout)
if r.returncode != 0:
    failures.append("fix-keys-2.1-b14.py failed")
    print(r.stderr)

print()
if failures:
    print(f"FAILURES: {len(failures)}")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("OK: 2.1 build 14 personalization applied")
