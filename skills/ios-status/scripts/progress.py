#!/usr/bin/env python3
"""Step gate for the ios-* skills.

Keeps appdev/progress.json and refuses to open a step until every step
before it is done. Standard library only.

Usage (run from anywhere inside the app's repo):
  progress.py init                      create appdev/progress.json
  progress.py status                    show all steps and the next one
  progress.py gate <step>               exit 0 if <step> may run, 2 if not
  progress.py start <step>              gate, then mark <step> in-progress
  progress.py done <step>               validate outputs, then mark done
  progress.py skip <step> --reason "…"  only for skippable steps of a free app
  progress.py reopen <step>             redo a step; later done steps -> stale
  progress.py check-metadata <file>     check App Store text limits in a file
  progress.py next                      print the next step: '<key> | <label> | <skill folder>' or 'all-done'
  progress.py brief                     3-6 lines: where the app is, what's next, warnings (run at every skill start)
  progress.py log "<what was done>"     remember work done outside a step (a fix, a tweak)
  progress.py history                   the last 30 events
  progress.py changes                   app files changed since the last passed App Review checks
  progress.py checked <name>            snapshot after the checks of an ios-extend change passed
  progress.py ship-check [--testflight] READY TO SHIP or NOT READY, with what to run
  progress.py shipped --device-tested   record the uploaded version and build (after the user uploaded)
"""
import hashlib
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

STEPS = [
    # key, label, required outputs (relative to repo root)
    ("new-app", "Setup", ["appdev/app.md", "appdev/features.md"]),
    ("offer", "Step 1 of 17: offer", ["appdev/brief.md"]),
    ("research", "Step 2 of 17: research", ["appdev/research/icp.md"]),
    ("competitors", "Step 3 of 17: competitors", ["appdev/competitors.md"]),
    ("compliance", "Step 4 of 17: compliance plan", ["appdev/compliance.md"]),
    ("story", "Step 5 of 17: story", ["appdev/story.md"]),
    ("aso", "Step 6 of 17: App Store search", ["appdev/aso-brief.md"]),
    ("flows", "Step 7 of 17: flows and copy", ["appdev/flows.md"]),
    ("functionality", "Step 8 of 17: functionality", ["appdev/functionality.md"]),
    ("lofi", "Step 9 of 17: wireframes", ["appdev/wireframes/wireframe.html"]),
    ("design-system", "Step 10 of 17: design system", ["appdev/brand.md"]),
    ("build", "Step 11 of 17: build and tests", ["appdev/build/build-report.md"]),
    ("paywall", "Step 12 of 17: paywall and StoreKit 2", ["appdev/paywall.md"]),
    ("assets", "Step 13 of 17: icon and screenshots", ["appdev/assets/assets.md"]),
    ("polish", "Step 14 of 17: polish and flow tests", ["appdev/polish.md"]),
    ("review-checks", "Step 15 of 17: App Review checks", ["appdev/review-checks.md"]),
    ("store-listing", "Step 16 of 17: store listing", ["appdev/store-listing.md"]),
    ("measure", "Step 17 of 17: measure", ["appdev/measure.md"]),
]
KEYS = [s[0] for s in STEPS]
LABEL = {s[0]: s[1] for s in STEPS}
OUTPUTS = {s[0]: s[2] for s in STEPS}
SKILL = {k: "/ios-" + k for k in KEYS}
SKIPPABLE = {"paywall", "measure"}  # only when the app is free with no purchases
EXTRA_GATES = {"extend": "store-listing"}  # ios-extend needs steps up to 15

LIMITS = {  # App Store Connect limits, checked 2026-12-02
    "name": (2, 30, "chars"),
    "subtitle": (0, 30, "chars"),
    "keywords": (0, 100, "bytes"),
    "promotional text": (0, 170, "chars"),
}
DESCRIPTION_MAX = 4000
REVIEW_NOTES_MAX = 4000  # bytes


def die(msg, code=2):
    print(msg)
    sys.exit(code)


def repo_root():
    try:
        out = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, check=True)
        root = out.stdout.strip()
        if root:
            return root
    except Exception:
        pass
    # Walk up from cwd looking for appdev/
    d = os.getcwd()
    while True:
        if os.path.isdir(os.path.join(d, "appdev")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            return os.getcwd()
        d = parent


ROOT = repo_root()
PFILE = os.path.join(ROOT, "appdev", "progress.json")


def load():
    if not os.path.exists(PFILE):
        die("No appdev/progress.json in %s.\nRun /ios-new-app first (setup)." % ROOT)
    with open(PFILE) as f:
        return json.load(f)


def save(p):
    os.makedirs(os.path.dirname(PFILE), exist_ok=True)
    with open(PFILE, "w") as f:
        json.dump(p, f, indent=2)
        f.write("\n")


def today():
    return datetime.date.today().isoformat()


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def git(*args):
    try:
        r = subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True)
        return r.stdout if r.returncode == 0 else None
    except Exception:
        return None


def log_event(p, event, detail=""):
    h = p.setdefault("history", [])
    head = (git("rev-parse", "--short", "HEAD") or "").strip()
    h.append({"at": now(), "event": event, "detail": detail, "commit": head})
    del h[:-300]


# ---------- app files, snapshots, versions ----------

SKIP_DIRS = {".git", "appdev", "DerivedData", "build", ".build", "Pods", "node_modules", "xcuserdata", ".swiftpm"}
VERSION_LINE = re.compile(r"(MARKETING_VERSION|CURRENT_PROJECT_VERSION)\s*=\s*[^;\n]*;?")
PLIST_VERSION = re.compile(r"<key>(CFBundleShortVersionString|CFBundleVersion)</key>\s*<string>[^<]*</string>")
SNAPFILE = os.path.join(ROOT, "appdev", "checks-snapshot.json")


def app_files():
    """Files that make up the app (not appdev/, not Markdown docs)."""
    out = git("ls-files", "-co", "--exclude-standard", "-z")
    if out is not None:
        files = [f for f in out.split("\0") if f]
    else:
        files = []
        for d, dirs, names in os.walk(ROOT):
            dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".") and not x.endswith(".xcresult")]
            for n in names:
                files.append(os.path.relpath(os.path.join(d, n), ROOT))
    keep = []
    for f in files:
        parts = f.split("/")
        if parts[0] == "appdev" or any(x in SKIP_DIRS or x.endswith(".xcresult") for x in parts[:-1]):
            continue
        if f.endswith((".md", ".DS_Store", ".xcuserstate")) or f in (".gitignore",):
            continue
        keep.append(f)
    return sorted(keep)


def file_hash(rel):
    path = os.path.join(ROOT, rel)
    try:
        if os.path.islink(path):
            data = os.readlink(path).encode()
        else:
            with open(path, "rb") as f:
                data = f.read()
    except (IsADirectoryError, FileNotFoundError, PermissionError):
        return None
    if rel.endswith((".pbxproj", ".xcconfig", ".plist")):  # a version or build bump is not a code change
        text = data.decode("utf-8", "replace")
        text = PLIST_VERSION.sub("", VERSION_LINE.sub("", text))
        data = text.encode()
    return hashlib.sha1(data).hexdigest()


def snapshot():
    return {f: h for f in app_files() for h in [file_hash(f)] if h}


def save_snapshot(by):
    snap = {"by": by, "at": now(), "commit": (git("rev-parse", "--short", "HEAD") or "").strip(), "files": snapshot()}
    with open(SNAPFILE, "w") as f:
        json.dump(snap, f, indent=1)
        f.write("\n")
    return snap


def load_snapshot():
    if not os.path.exists(SNAPFILE):
        return None
    with open(SNAPFILE) as f:
        return json.load(f)


def changed_since_checks():
    """(snapshot or None, sorted list of 'M path' / 'A path' / 'D path')."""
    snap = load_snapshot()
    if not snap:
        return None, []
    cur = snapshot()
    old = snap["files"]
    ch = ["M " + f for f in cur if f in old and cur[f] != old[f]]
    ch += ["A " + f for f in cur if f not in old]
    ch += ["D " + f for f in old if f not in cur]
    return snap, sorted(ch, key=lambda x: x[2:])


def app_version():
    """(marketing version, build) from the Xcode project, or (None, None)."""
    mv, bv = set(), set()
    for f in app_files():
        if f.endswith((".pbxproj", ".xcconfig")):
            t = read(f)
            mv.update(re.findall(r"MARKETING_VERSION\s*=\s*\"?([^\";\s]+)", t))
            bv.update(re.findall(r"CURRENT_PROJECT_VERSION\s*=\s*\"?([^\";\s]+)", t))
    mv = {v for v in mv if not v.startswith("$")}
    bv = {v for v in bv if not v.startswith("$")}
    return (", ".join(sorted(mv)) or None), (", ".join(sorted(bv)) or None)


def open_extends():
    """[(name, first unchecked stage line)] from appdev/features/*/brief.md checklists."""
    out = []
    base = os.path.join(ROOT, "appdev", "features")
    if not os.path.isdir(base):
        return out
    for name in sorted(os.listdir(base)):
        t = read(os.path.join("appdev", "features", name, "brief.md"))
        boxes = re.findall(r"^\s*- \[( |x|X)\]\s*(.+)$", t, re.M)
        if boxes and any(b[0] == " " for b in boxes):
            first = next(b[1] for b in boxes if b[0] == " ")
            out.append((name, first.strip()))
    return out


PLACEHOLDERS = re.compile(r"PRIVACY_URL_HERE|APP_STORE_ID_HERE|REPLACE_ME|YOUR_API_KEY|appl_X{4,}|lorem ipsum", re.I)


def placeholder_hits():
    hits = []
    for f in app_files():
        if f.endswith((".swift", ".plist", ".xcstrings", ".strings", ".storekit", ".json", ".xcconfig")):
            for i, line in enumerate(read(f).splitlines(), 1):
                if PLACEHOLDERS.search(line):
                    hits.append("%s:%d" % (f, i))
    return hits


def status_of(p, key):
    return p["steps"].get(key, {}).get("status", "not-started")


def passes(st):
    return st in ("done", "skipped", "stale")


def check_gate(p, key):
    """Return (ok, message)."""
    if key in EXTRA_GATES:
        upto = KEYS.index(EXTRA_GATES[key])
    elif key in KEYS:
        upto = KEYS.index(key) - 1
    else:
        die("Unknown step '%s'. Steps: %s, extend" % (key, ", ".join(KEYS)))
    warnings = []
    for k in KEYS[: upto + 1]:
        st = status_of(p, k)
        if not passes(st):
            return False, (
                "BLOCKED: %s cannot start.\n"
                "%s is '%s'. Finish it first: run %s.\n"
                "Each step builds on the one before it, so the order is fixed."
                % (key, LABEL[k], st, SKILL[k]))
        if st == "stale":
            warnings.append("%s is stale (an earlier step changed). Re-check it with %s." % (LABEL[k], SKILL[k]))
    msg = "OK: %s may run." % key
    if warnings:
        msg += "\nWARNING:\n  " + "\n  ".join(warnings)
    return True, msg


# ---------- output validators ----------

def read(rel):
    path = os.path.join(ROOT, rel)
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except (FileNotFoundError, IsADirectoryError):
        return ""


def metadata_problems(text, where):
    """Check ```metadata blocks: `Field: value` lines against App Store limits."""
    problems = []
    blocks = re.findall(r"```metadata\n(.*?)```", text, re.S)
    for block in blocks:
        for line in block.splitlines():
            m = re.match(r"\s*([A-Za-z ]+?)\s*:\s*(.*)$", line)
            if not m:
                continue
            field, value = m.group(1).strip().lower(), m.group(2).strip()
            if field not in LIMITS:
                continue
            lo, hi, unit = LIMITS[field]
            n = len(value.encode("utf-8")) if unit == "bytes" else len(value)
            if n < lo or n > hi:
                problems.append("%s: %s is %d %s (allowed %d-%d): %r" % (where, field, n, unit, lo, hi, value))
            if field == "keywords":
                if ", " in value:
                    problems.append("%s: separate keywords with commas and no spaces (spaces waste bytes)" % where)
                short = [k for k in (x.strip() for x in value.split(",")) if k and len(k) <= 2]
                if short:
                    problems.append("%s: keywords must be longer than 2 characters: %s" % (where, ", ".join(short)))
    m = re.search(r"^## Description\s*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if m and len(m.group(1).strip()) > DESCRIPTION_MAX:
        problems.append("%s: description is %d chars (max %d)" % (where, len(m.group(1).strip()), DESCRIPTION_MAX))
    m = re.search(r"^## Review notes\s*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if m and len(m.group(1).strip().encode("utf-8")) > REVIEW_NOTES_MAX:
        problems.append("%s: review notes are over %d bytes" % (where, REVIEW_NOTES_MAX))
    return problems, len(blocks)


def table_rows(text):
    """Yield dicts for markdown table rows, keyed by lower-case header."""
    header = None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if len(cells) == len(header):
            yield dict(zip(header, cells))


def validate(key):
    problems = []
    for rel in OUTPUTS[key]:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            problems.append("missing %s" % rel)
            continue
        if os.path.getsize(path) < 50:
            problems.append("%s is almost empty" % rel)
            continue
        if rel.endswith((".md", ".html")):
            text = read(rel)
            for i, line in enumerate(text.splitlines(), 1):
                if "[OPEN]" in line:
                    problems.append("%s:%d has an open item: %s" % (rel, i, line.strip()[:100]))
    if problems:
        return problems

    if key == "offer":
        if not re.search(r"Business model:\**\s*[A-Za-z]", read("appdev/brief.md"), re.I):
            problems.append("brief.md has no 'Business model:' line")
    if key == "compliance":
        t = read("appdev/compliance.md")
        if "Privacy policy URL" not in t:
            problems.append("compliance.md has no 'Privacy policy URL' line")
    if key in ("aso", "store-listing"):
        rel = OUTPUTS[key][0]
        p, n = metadata_problems(read(rel), rel)
        if n == 0:
            problems.append("%s has no ```metadata block" % rel)
        problems += p
    if key in ("build", "paywall", "polish"):
        rel = OUTPUTS[key][0]
        if "BUILD SUCCEEDED" not in read(rel):
            problems.append("%s does not record a 'BUILD SUCCEEDED' build" % rel)
    if key in ("build", "paywall", "polish", "review-checks"):
        rel = OUTPUTS[key][0]
        if "TEST SUCCEEDED" not in read(rel):
            problems.append("%s does not record a 'TEST SUCCEEDED' test run (unit and UI tests)" % rel)
        if re.search(r"TEST FAILED", read(rel)) and read(rel).rfind("TEST FAILED") > read(rel).rfind("TEST SUCCEEDED"):
            problems.append("%s: the last recorded test run failed" % rel)
    if key == "functionality":
        t = read("appdev/functionality.md")
        for h in ("## Data model", "## Rules", "## Acceptance criteria", "## Test plan"):
            if h not in t:
                problems.append("functionality.md has no '%s' section" % h)
    if key == "assets":
        d = os.path.join(ROOT, "appdev", "assets", "screenshots")
        pngs = []
        for dp, _, files in os.walk(d) if os.path.isdir(d) else []:
            pngs += [f for f in files if f.lower().endswith((".png", ".jpg", ".jpeg"))]
        if len(pngs) < 1:
            problems.append("no screenshots in appdev/assets/screenshots/")
    if key == "polish":
        for r in table_rows(read("appdev/polish.md")):
            if r.get("status", "").lower() in ("open", "agreed"):
                problems.append("polish row #%s is still '%s'" % (r.get("#", "?"), r.get("status")))
    if key == "review-checks":
        t = read("appdev/review-checks.md")
        if "BUILD SUCCEEDED" not in t:
            problems.append("review-checks.md does not record a final 'BUILD SUCCEEDED' build")
        rows = list(table_rows(t))
        if not rows:
            problems.append("review-checks.md has no findings table")
        for r in rows:
            sev, st = r.get("severity", "").lower(), r.get("status", "").lower()
            if sev == "blocker" and st != "done":
                problems.append("blocker #%s is '%s', not done: %s" % (r.get("#", "?"), st, r.get("problem", "")[:80]))
            if st in ("open", "agreed"):
                problems.append("row #%s is still '%s'" % (r.get("#", "?"), st))
    return problems


# ---------- commands ----------

def cmd_init(_):
    if os.path.exists(PFILE):
        die("appdev/progress.json already exists.", 0)
    save({"version": 1, "created": today(), "steps": {}})
    print("Created %s" % PFILE)


def cmd_status(_):
    p = load()
    nxt = None
    print("Progress for %s\n" % ROOT)
    for k in KEYS:
        st = status_of(p, k)
        d = p["steps"].get(k, {}).get("date", "")
        mark = {"done": "[x]", "skipped": "[-]", "stale": "[!]", "in-progress": "[>]"}.get(st, "[ ]")
        print("%s %-40s %-12s %s" % (mark, LABEL[k], st, d))
        if nxt is None and not passes(st):
            nxt = k
    print()
    for w in warnings_list(p):
        print("WARNING: " + w)
    rel = p.get("releases", [])
    if rel:
        print("Last release: %s (%s) on %s" % (rel[-1]["version"], rel[-1]["build"], rel[-1]["date"]))
    if nxt:
        print("Next: %s  (%s)" % (SKILL[nxt], LABEL[nxt]))
    else:
        print(after_path_next(p))


def cmd_next(_):
    p = load()
    for k in KEYS:
        if not passes(status_of(p, k)):
            state = status_of(p, k)
            print("%s | %s | ios-%s | %s" % (k, LABEL[k], k, state))
            return
    stale = [k for k in KEYS if status_of(p, k) == "stale"]
    if stale:
        print("%s | %s | ios-%s | stale" % (stale[0], LABEL[stale[0]], stale[0]))
        return
    print("all-done")


def warnings_list(p):
    w = []
    for k in KEYS:
        if status_of(p, k) == "stale":
            w.append("%s is stale (an earlier step changed): re-check it with %s." % (LABEL[k], SKILL[k]))
    for name, stage in open_extends():
        w.append("Change '%s' is not finished (next stage: %s): continue with /ios-extend." % (name, stage))
    snap, ch = changed_since_checks()
    if snap and ch:
        names = ", ".join(c[2:] for c in ch[:5]) + (" and %d more" % (len(ch) - 5) if len(ch) > 5 else "")
        w.append("%d app file(s) changed since the App Review checks passed (%s): %s. "
                 "The checks must run again before shipping (/ios-ship tells you how)." % (len(ch), snap["at"], names))
    return w


def after_path_next(p):
    snap, ch = changed_since_checks()
    if open_extends():
        return "Next: /ios-extend  (finish the open change)"
    if ch:
        return "Next: /ios-extend for a new feature, or /ios-ship to re-check and ship these changes"
    if not p.get("releases"):
        return "Next: /ios-ship  (check and record the release before you upload)"
    return "All 17 steps are done and nothing changed since the last checks. For a new feature, run /ios-extend."


def cmd_brief(_):
    if not os.path.exists(PFILE):
        print("This app is not set up for the ios- skills yet. Start with /ios-next (or /ios-new-app).")
        return
    p = load()
    done = [k for k in KEYS if status_of(p, k) in ("done", "skipped")]
    cur = [k for k in KEYS if status_of(p, k) == "in-progress"]
    nxt = next((k for k in KEYS if not passes(status_of(p, k))), None)
    n = len([k for k in done if k != "new-app"])
    print("Path: %d of 17 steps done%s." % (n, " + setup" if "new-app" in done else ""))
    if cur:
        print("In progress: %s." % ", ".join(LABEL[k] for k in cur))
    rel = p.get("releases", [])
    if rel:
        print("Last release: %s (%s) on %s." % (rel[-1]["version"], rel[-1]["build"], rel[-1]["date"]))
    last = [e for e in p.get("history", []) if e["event"] in ("log", "done", "checked", "shipped")][-3:]
    if last:
        print("Recently: " + "; ".join("%s %s %s" % (e["at"][:10], e["event"], e["detail"]) for e in last) + ".")
    for w in warnings_list(p):
        print("WARNING: " + w)
    print("Next: %s  (%s)" % (SKILL[nxt], LABEL[nxt]) if nxt else after_path_next(p))


def cmd_log(a):
    p = load()
    log_event(p, "log", a.text)
    save(p)
    print("Logged: %s" % a.text)


def cmd_history(_):
    for e in load().get("history", [])[-30:]:
        print("%s  %-8s %s %s" % (e["at"], e["event"], e["detail"], ("(" + e["commit"] + ")") if e.get("commit") else ""))


def cmd_changes(_):
    snap, ch = changed_since_checks()
    if not snap:
        print("No passed App Review checks recorded yet (step 15, or stage 7 of /ios-extend).")
        return
    print("Since the checks passed (%s, by %s):" % (snap["at"], snap["by"]))
    print("\n".join("  " + c for c in ch) if ch else "  nothing changed")


def cmd_checked(a):
    rel = os.path.join("appdev", "features", a.name, "checks.md")
    t = read(rel)
    probs = []
    if not t:
        probs.append("%s does not exist" % rel)
    if "BUILD SUCCEEDED" not in t:
        probs.append("%s does not record 'BUILD SUCCEEDED' (Release build)" % rel)
    if "TEST SUCCEEDED" not in t or t.rfind("TEST FAILED") > t.rfind("TEST SUCCEEDED"):
        probs.append("%s does not record a passing test run ('TEST SUCCEEDED' last)" % rel)
    if "[OPEN]" in t:
        probs.append("%s still has [OPEN] items" % rel)
    if probs:
        die("NOT CHECKED:\n  - " + "\n  - ".join(probs))
    p = load()
    save_snapshot("extend:" + a.name)
    log_event(p, "checked", "extend " + a.name)
    save(p)
    print("CHECKED: %s. Snapshot saved; /ios-ship will compare against it." % a.name)


def ship_problems(p, testflight=False):
    """(blockers, notes)."""
    b, notes = [], []
    upto = "build" if testflight else "review-checks"
    for k in KEYS[: KEYS.index(upto) + 1]:
        st = status_of(p, k)
        if st == "stale":
            b.append("%s is stale: re-check it with %s." % (LABEL[k], SKILL[k]))
        elif not passes(st):
            b.append("%s is %s: run %s." % (LABEL[k], st, SKILL[k]))
    if testflight:
        t = read("appdev/build/build-report.md")
        if t and t.rfind("TEST FAILED") > t.rfind("TEST SUCCEEDED"):
            b.append("The last recorded test run failed (build-report.md): fix it with /ios-build.")
        notes.append("TestFlight internal testers only. External testers go through Beta App Review: run /ios-ship without --testflight first.")
    else:
        if status_of(p, "store-listing") not in ("done", "in-progress"):
            b.append("The App Store text is not written: run /ios-store-listing.")
        elif os.path.exists(os.path.join(ROOT, "appdev", "store-listing.md")):
            probs, n = metadata_problems(read("appdev/store-listing.md"), "store-listing.md")
            b.extend(probs)
        for name, stage in open_extends():
            b.append("Change '%s' is not finished (next stage: %s): continue with /ios-extend." % (name, stage))
        snap, ch = changed_since_checks()
        if snap is None:
            b.append("No passed App Review checks recorded: run /ios-review-checks.")
        elif ch:
            more = " and %d more" % (len(ch) - 8) if len(ch) > 8 else ""
            b.append("%d app file(s) changed since the checks passed on %s (%s%s). Re-check before shipping: "
                     "a new feature or screen goes through /ios-extend; fixes only: run /ios-review-checks again "
                     "(it re-checks the app and records the new state)." % (len(ch), snap["at"], ", ".join(c[2:] for c in ch[:8]), more))
    hits = placeholder_hits()
    if hits:
        b.append("Placeholders left in the app: %s." % ", ".join(hits[:10]))
    ver, build = app_version()
    if not ver or not build:
        notes.append("Could not read the version and build number from the project: check them in Xcode (target > General).")
    else:
        rel = p.get("releases", [])
        if rel and rel[-1]["version"] == ver and rel[-1]["build"] == build:
            b.append("Version %s (%s) was already uploaded on %s: raise the build number%s."
                     % (ver, build, rel[-1]["date"], "" if testflight else " (and the version, for a new App Store release)"))
        elif rel and rel[-1]["version"] == ver and not testflight:
            notes.append("Same version %s as the last upload, new build %s: fine for a resubmission; a new App Store release needs a higher version." % (ver, build))
        notes.append("This build: version %s (%s)." % (ver, build))
    notes.append("Manual: you have run the app on a real iPhone (and iPad if supported) from this exact build.")
    if not testflight and os.path.exists(os.path.join(ROOT, "SHIP-CHECK.md")):
        notes.append("Manual: SHIP-CHECK.md is in this project: run it before uploading.")
    return b, notes


def cmd_ship_check(a):
    p = load()
    b, notes = ship_problems(p, a.testflight)
    if b:
        print("NOT READY TO SHIP%s. Fix these first:" % (" (TestFlight)" if a.testflight else ""))
        for i, x in enumerate(b, 1):
            print("  %d. %s" % (i, x))
    else:
        print("READY TO SHIP%s (automatic checks passed)." % (" to TestFlight internal testers" if a.testflight else ""))
    for x in notes:
        print("  - " + x)
    sys.exit(2 if b else 0)


def cmd_shipped(a):
    p = load()
    b, _ = ship_problems(p, a.testflight)
    if b:
        die("Not recorded: ship-check is NOT READY:\n  - " + "\n  - ".join(b))
    if not a.device_tested:
        die("Not recorded: confirm the real-device test first (--device-tested).")
    ver, build = app_version()
    if a.version:
        ver = a.version
    if a.build:
        build = a.build
    if not ver or not build:
        die("Give --version and --build (could not read them from the project).")
    rel = {"version": ver, "build": build, "date": today(), "where": "TestFlight" if a.testflight else "App Store",
           "commit": (git("rev-parse", "--short", "HEAD") or "").strip()}
    p.setdefault("releases", []).append(rel)
    log_event(p, "shipped", "%s (%s) to %s" % (ver, build, rel["where"]))
    save(p)
    print("RECORDED: %s (%s) uploaded for %s on %s." % (ver, build, rel["where"], rel["date"]))


def cmd_gate(a):
    ok, msg = check_gate(load(), a.step)
    print(msg)
    sys.exit(0 if ok else 2)


def cmd_start(a):
    p = load()
    ok, msg = check_gate(p, a.step)
    print(msg)
    if not ok:
        sys.exit(2)
    if a.step in KEYS and status_of(p, a.step) not in ("done", "in-progress"):
        p["steps"][a.step] = {"status": "in-progress", "date": today()}
        log_event(p, "start", a.step)
        save(p)
    for w in warnings_list(p):
        print("WARNING: " + w)


def cmd_done(a):
    p = load()
    ok, msg = check_gate(p, a.step)
    if not ok:
        die(msg)
    problems = validate(a.step)
    if problems:
        die("NOT DONE: %s cannot be marked done:\n  - %s" % (a.step, "\n  - ".join(problems)))
    p["steps"][a.step] = {"status": "done", "date": today()}
    log_event(p, "done", a.step)
    if a.step == "review-checks":
        save_snapshot("review-checks")
    save(p)
    i = KEYS.index(a.step)
    print("DONE: %s" % LABEL[a.step])
    if i + 1 < len(KEYS):
        print("Next: %s  (%s)" % (SKILL[KEYS[i + 1]], LABEL[KEYS[i + 1]]))
    else:
        print("All 17 steps are done.")


def cmd_skip(a):
    if a.step not in SKIPPABLE:
        die("%s cannot be skipped. Only %s can, and only for a free app." % (a.step, ", ".join(sorted(SKIPPABLE))))
    brief = os.path.join(ROOT, "appdev", "brief.md")
    if not os.path.exists(brief) or not re.search(r"Business model:\**\s*free\s*$", read("appdev/brief.md"), re.I | re.M):
        die("Only a free app with no purchases may skip %s ('Business model: free' in brief.md)." % a.step)
    if not a.reason:
        die("Give --reason.")
    p = load()
    ok, msg = check_gate(p, a.step)
    if not ok:
        die(msg)
    p["steps"][a.step] = {"status": "skipped", "date": today(), "reason": a.reason}
    log_event(p, "skip", "%s: %s" % (a.step, a.reason))
    save(p)
    print("SKIPPED: %s (%s)" % (LABEL[a.step], a.reason))


def cmd_reopen(a):
    p = load()
    if a.step not in KEYS:
        die("Unknown step")
    p["steps"][a.step] = {"status": "in-progress", "date": today()}
    stale = []
    for k in KEYS[KEYS.index(a.step) + 1:]:
        if status_of(p, k) == "done":
            p["steps"][k]["status"] = "stale"
            stale.append(LABEL[k])
    log_event(p, "reopen", a.step)
    save(p)
    print("REOPENED: %s" % LABEL[a.step])
    if stale:
        print("Marked stale (re-check after this step):\n  " + "\n  ".join(stale))


def cmd_check_metadata(a):
    with open(a.file, encoding="utf-8") as f:
        t = f.read()
    probs, n = metadata_problems(t, a.file)
    if n == 0:
        die("No ```metadata block in %s" % a.file)
    if probs:
        die("PROBLEMS:\n  - " + "\n  - ".join(probs))
    print("OK: metadata within App Store limits")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init").set_defaults(f=cmd_init)
    sub.add_parser("status").set_defaults(f=cmd_status)
    sub.add_parser("next").set_defaults(f=cmd_next)
    sub.add_parser("brief").set_defaults(f=cmd_brief)
    sub.add_parser("history").set_defaults(f=cmd_history)
    sub.add_parser("changes").set_defaults(f=cmd_changes)
    s = sub.add_parser("log")
    s.add_argument("text")
    s.set_defaults(f=cmd_log)
    s = sub.add_parser("checked")
    s.add_argument("name")
    s.set_defaults(f=cmd_checked)
    s = sub.add_parser("ship-check")
    s.add_argument("--testflight", action="store_true")
    s.set_defaults(f=cmd_ship_check)
    s = sub.add_parser("shipped")
    s.add_argument("--testflight", action="store_true")
    s.add_argument("--device-tested", action="store_true")
    s.add_argument("--version")
    s.add_argument("--build")
    s.set_defaults(f=cmd_shipped)
    for name, f in (("gate", cmd_gate), ("start", cmd_start), ("done", cmd_done), ("reopen", cmd_reopen)):
        s = sub.add_parser(name)
        s.add_argument("step")
        s.set_defaults(f=f)
    s = sub.add_parser("skip")
    s.add_argument("step")
    s.add_argument("--reason", default="")
    s.set_defaults(f=cmd_skip)
    s = sub.add_parser("check-metadata")
    s.add_argument("file")
    s.set_defaults(f=cmd_check_metadata)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
