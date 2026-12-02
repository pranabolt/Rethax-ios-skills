#!/usr/bin/env python3
"""Check WCAG contrast of the color pairs in appdev/brand.md, in light and dark.

Reads the '## Colors' table (Token | Role | Light | Dark) and the
'## Contrast pairs' table (Text | On). Body text needs 4.5:1; pairs whose
text token is brand/success/danger (icons, large text) need 3:1.
Exit 1 if any pair fails.
"""
import re
import sys


def rows(text, heading):
    m = re.search(r"^## %s\s*\n(.*?)(?=^## |\Z)" % re.escape(heading), text, re.S | re.M)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells if c):
            continue
        out.append(cells)
    return out[1:]  # drop header


def lum(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "appdev/brand.md"
    text = open(path, encoding="utf-8").read()
    colors = {}
    for c in rows(text, "Colors"):
        if len(c) >= 4 and re.fullmatch(r"#[0-9A-Fa-f]{3,6}", c[2]) and re.fullmatch(r"#[0-9A-Fa-f]{3,6}", c[3]):
            colors[c[0]] = (c[2], c[3])
    pairs = [(c[0], c[1]) for c in rows(text, "Contrast pairs") if len(c) >= 2]
    if not colors or not pairs:
        sys.exit("Could not read the Colors and Contrast pairs tables in %s" % path)
    fails = 0
    for fg, bg in pairs:
        if fg not in colors or bg not in colors:
            print("UNKNOWN  %s on %s (token missing in Colors table)" % (fg, bg))
            fails += 1
            continue
        need = 3.0 if fg in ("brand", "success", "danger", "separator") else 4.5
        for i, mode in enumerate(("light", "dark")):
            r = ratio(colors[fg][i], colors[bg][i])
            ok = r >= need
            fails += 0 if ok else 1
            print("%-4s %-14s on %-14s %-5s %5.2f:1 (need %.1f)" % ("OK" if ok else "FAIL", fg, bg, mode, r, need))
    print("\n%d failing pair(s)" % fails)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
