#!/usr/bin/env python3
"""NVD Files 2.1 build 14, step 2: rename the localization KEYS in code from
"WQ Files" to "NVD Files", so the English fallback strings compiled into the
binary also read "NVD Files" (and no iOS-27.3 health key names worse_query).
The vi.lproj table is regenerated with the same key transform, so lookups
keep working. Keys that are no longer used at all (footer credit,
update banner, Check for Updates row, old combined footer text, Cyanide
button) are dropped from vi.lproj.

DIFFERENCE vs 2.0: the translation table is recovered from the 2.0
vi.lproj itself: its keys are the 2.0-transformed keys ("NVD Files ..."),
which are reversed back to the original WQFiles keys ("WQ Files ..." /
"WQFiles ...") here. Both reversals are added because the forward transform
collapses "WQFiles" and "WQ Files" into the same "NVD Files". New strings
in 0.9.19-0.9.30 (22 keys) come from vi_additions21.py (EXTRA21).
Kept from 2.0: key_fix replaces "worse_query" generally (the 0.9.15 health
messages name it in keys AND in a log literal) and strips the GitHub
mention from the custom-inspectors description key.
New in 2.1: code literals are also fixed in *.swift (the WQShortcuts.swift
action descriptions say "WQ Files"), and the 15 Shortcuts action/parameter
titles from that Swift file are appended to vi.lproj as vi-only entries
(SWIFT_TITLES21) — they are LocalizedStringResource lookups, not en.lproj
keys, so they never appear in en.lproj.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent  # the tree being personalized
sys.path.insert(0, str(ROOT))
from vi_additions21_b14 import EXTRA21B14 as EXTRA21, SWIFT_TITLES21  # noqa: E402

# NOTE: matches @"..." ObjC literals AND plain "..." C strings. The Wi-Fi
# Sharing HTML template (WQWebServer.m) is built from concatenated C-string
# segments, so a @"..."-only regex misses its "WQ Files" title / "WQ FILES"
# brand and leaks them into the binary (found in the first 1.9 build).
LIT = re.compile(r'(@?)"((?:[^"\\\n]|\\.)*)"')  # single-line only (see note above)


def key_fix(k):
    k = k.replace("WQ Files", "NVD Files")
    k = k.replace("WQFiles", "NVD Files")
    k = k.replace("WQ FILES", "NVD FILES")
    # New in 0.9.15: the iOS 27.3-beta-2 health messages name worse_query in
    # keys AND in a log literal (WQHealth.m). The technique must not be named
    # in the binary (same rule as 1.5/1.6). This also covers the iOS-26 note
    # "(worse_query covers them on iOS 27 only)" from 1.9.
    k = k.replace("worse_query", "the technique")
    k = k.replace("the sandbox escape NVD Files is built on",
                  "the technique NVD Files is built on")
    # New in 0.9.9 (unsupported-VC body): no "sandbox escape" in the binary.
    k = k.replace("The sandbox escape it uses", "The technique it uses")
    # New in 0.9.12 (theme-format key): no GitHub reference in the binary.
    k = k.replace("; the format is described in the README on GitHub.", ".")
    # New in 0.9.18 (custom-inspectors description key): same rule.
    k = k.replace("The README on GitHub describes the format.",
                  "The README describes the format.")
    return k


def unesc(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            out.append({"n": "\n", "t": "\t", "r": "\r", '"': '"', "'": "'",
                        "\\": "\\"}.get(n, "\\" + n))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def esc(s):
    return (s.replace("\\", "\\\\").replace('"', '\\"')
             .replace("\n", "\\n").replace("\t", "\\t").replace("\r", "\\r"))


def parse_strings(path):
    txt = open(path, encoding="utf-8").read()
    out = []
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"\s*=\s*"((?:[^"\\]|\\.)*)";', txt):
        out.append((unesc(m.group(1)), unesc(m.group(2))))
    return out


# --- 1. code: replace inside @"..." literals only (comments untouched) ------
total = 0
for p in sorted(ROOT.glob("*.m")) + sorted(ROOT.glob("*.h")) + sorted(ROOT.glob("*.swift")):
    text = p.read_text()

    def sub(m):
        global total
        inner = m.group(2)
        new = key_fix(inner)
        if new != inner:
            total += 1
        return m.group(1) + '"' + new + '"'

    new_text = LIT.sub(sub, text)
    if new_text != text:
        p.write_text(new_text)
        print(f"{p.name}: literals fixed")
print(f"code literals fixed: {total}")

# --- 2. vi.lproj: regenerate with transformed keys ---------------------------
# NOTE: read the ORIGINAL v0.9.18 en.lproj (pristine source), NOT the copy in
# this dir — step 2b below rewrites that copy with transformed keys.
ORIG_EN = Path("/home/hatch/workspace/wqfiles-v0932-src/en.lproj/Localizable.strings")
BASE_VI = Path("/home/hatch/workspace/nvd-files-v21-src/vi.lproj/Localizable.strings")


def reverse_key(k):
    """Undo the 2.0 key transform: 'NVD Files' was 'WQ Files' or 'WQFiles'."""
    rev = []
    for cand in (k.replace("NVD Files", "WQ Files"),
                 k.replace("NVD Files", "WQFiles")):
        cand = cand.replace("(the technique covers them on iOS 27 only)",
                            "(worse_query covers them on iOS 27 only)")
        # The iOS-18 notice key: 1.8 forward-transformed "The sandbox escape
        # it uses" to "The technique it uses"; reverse it or the key is lost.
        cand = cand.replace("The technique it uses",
                            "The sandbox escape it uses")
        # The theme-format key: 1.8 key_fix dropped "; the format is
        # described in the README on GitHub." from it; reverse that or
        # the key loses its Vietnamese translation in 1.9.
        cand = cand.replace("Export Current Colors gives you one to start from. Open a",
                            "Export Current Colors gives you one to start from; the format is described in the README on GitHub. Open a")
        # The 0.9.15 health keys: 2.0 key_fix replaced "worse_query" with
        # "the technique" and "the sandbox escape WQ Files is built on"
        # with "the technique NVD Files is built on"; reverse both or the
        # keys lose their Vietnamese translations in 2.1 (trial 1 bug:
        # both health keys fell back to English).
        cand = cand.replace("Apple patched the technique",
                            "Apple patched worse_query")
        cand = cand.replace("the technique WQ Files is built on",
                            "the sandbox escape WQ Files is built on")
        cand = cand.replace("the technique WQFiles is built on",
                            "the sandbox escape WQFiles is built on")
        # The custom-inspectors description key: 2.0 key_fix dropped
        # "on GitHub" from "The README on GitHub describes the format.";
        # reverse it or the key loses its Vietnamese translation in 2.1.
        cand = cand.replace("The README describes the format.",
                            "The README on GitHub describes the format.")
        rev.append(cand)
    return rev


table = {}
for tk, tv in parse_strings(BASE_VI):
    for orig in reverse_key(tk):
        table.setdefault(orig, tv)
table.update(EXTRA21)


def nvd_value(v):
    v = v.replace("WQ Files", "NVD Files").replace("WQFiles", "NVD Files")
    v = v.replace("worse_query", "kỹ thuật này")
    return v


UNUSED = {
    "WQ Files %@ is available",
    "Check for Updates",
    "Reopen Last Folder: WQ Files starts in the folder you were in. "
    "Check for Updates: twice a day WQ Files reads the public release list "
    "on GitHub and shows a note when a new version is out; nothing about "
    "your device is sent.",
    "Cyanide on GitHub",
}
en_keys = parse_strings(ORIG_EN)
lines = ["/* Vietnamese localization for NVD Files 2.1 build 14. */\n"]
n = 0
missing = []
for key, _val in en_keys:
    if key in UNUSED:
        continue
    nk = key_fix(key)
    if any(t in nk for t in ("kolbicz", "github.com", "forcequitOS", "worse_query")):
        print(f"  SKIP (author trace in key): {nk[:80]!r}")
        continue
    if key in table:
        lines.append(f'"{esc(nk)}" = "{esc(nvd_value(table[key]))}";\n')
        n += 1
    else:
        missing.append(key)
# The short Reopen key does not exist in en.lproj (only the combined
# Reopen+Check-for-Updates key does, which is UNUSED). Its Vietnamese value
# comes from the 2.0 table via the reverse lookup (the 2.0 vi.lproj already
# carries this key); fall back to the 2.0 wording if it is ever missing.
new_key = "Reopen Last Folder: NVD Files starts in the folder you were in."
new_val = table.get("Reopen Last Folder: WQ Files starts in the folder you were in.",
                    "Mở lại thư mục cuối: NVD Files mở lại thư mục bạn đang ở.")
lines.append(f'"{esc(new_key)}" = "{esc(new_val)}";\n')
n += 1
# Shortcuts action/parameter titles (WQShortcuts.swift, LocalizedString-
# Resource lookups): vi-only entries, not en.lproj keys. They are appended
# after the en-driven entries so a clash with an en key can never occur
# (all 15 were checked absent from en.lproj and from ObjC WQLocalized use).
for _k, _v in SWIFT_TITLES21.items():
    lines.append(f'"{esc(_k)}" = "{esc(_v)}";\n')
    n += 1
print(f"vi.lproj: +{len(SWIFT_TITLES21)} Shortcuts titles (vi-only)")
(ROOT / "vi.lproj").mkdir(exist_ok=True)
(ROOT / "vi.lproj" / "Localizable.strings").write_text("".join(lines), encoding="utf-8")
print(f"vi.lproj regenerated: {n} entries")
print(f"vi.lproj: {len(missing)} en keys left English (deliberate: Apple app "
      f"names, technical terms, format fragments)")
for k in missing:
    print(f"  EN-LEFT: {k[:100]!r}")

# --- 2b. en.lproj: rewrite with transformed keys, so the English fallback
# also reads "NVD Files" (and no "WQ Files" remains in any packaged table).
en_lines = ["/* English identity fallback for NVD Files 2.1 build 14. */\n"]
kept = 0
for key, val in en_keys:
    if key in UNUSED:
        continue
    nk, nv = key_fix(key), key_fix(val)
    if any(t in nk for t in ("kolbicz", "github.com", "forcequitOS", "worse_query")):
        continue
    en_lines.append(f'"{esc(nk)}" = "{esc(nv)}";\n')
    kept += 1
(ROOT / "en.lproj" / "Localizable.strings").write_text("".join(en_lines), encoding="utf-8")
print(f"en.lproj rewritten: {kept} entries")

# --- 3. verify ---------------------------------------------------------------
bad = []
for p in sorted(ROOT.glob("*.m")) + sorted(ROOT.glob("*.h")) + sorted(ROOT.glob("*.swift")):
    for m in LIT.finditer(p.read_text()):
        inner = m.group(2)
        for t in ("WQ Files", "WQFiles", "worse_query", "kolbicz", "github.com",
                  "forcequitOS", "cz.kolbi", "Sandbox escape"):
            if t in inner:
                bad.append(f"{p.name}: literal contains {t!r}: {inner[:80]!r}")
print("bad literals left:", len(bad))
for b in bad:
    print(" ", b)
vi = (ROOT / "vi.lproj" / "Localizable.strings").read_text()
for t in ("kolbicz", "github.com", "forcequitOS", "worse_query", "WQ Files", "WQFiles"):
    print(f"vi.lproj contains {t!r}: {t in vi}")
sys.exit(1 if bad else 0)
