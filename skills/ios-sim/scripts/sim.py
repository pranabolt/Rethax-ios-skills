#!/usr/bin/env python3
"""Build, run and screenshot an iOS app in the Simulator. Standard library only.

  sim.py devices
  sim.py build  --scheme S [--project X.xcodeproj | --workspace X.xcworkspace]
                [--device "iPhone 16 Pro"] [--config Debug|Release]
  sim.py shot   --scheme S [--project|--workspace ...] --screen NAME --out FILE.png
                [--device ...] [--appearance light|dark] [--text-size SIZE]
                [--clean-status-bar] [--wait 3] [--no-build]
  sim.py test   --scheme S [--project|--workspace ...] [--device ...] [--only Target[/Class[/test]]]...

`shot` launches the app with `-DebugScreen NAME`. The app reads it in DEBUG
builds only (see ios-build) and opens that screen directly. Use
--screen launch to show the normal first screen.

All logs go to appdev/build/logs/. Derived data goes to appdev/build/DerivedData
(add appdev/build/DerivedData to .gitignore).
"""
import argparse
import datetime
import glob
import json
import os
import plistlib
import re
import subprocess
import sys
import time


def root():
    try:
        r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True)
        return r.stdout.strip()
    except Exception:
        return os.getcwd()


ROOT = root()
BUILD = os.path.join(ROOT, "appdev", "build")
DERIVED = os.path.join(BUILD, "DerivedData")
LOGS = os.path.join(BUILD, "logs")
TEXT_SIZES = ["extra-small", "small", "medium", "large", "extra-large", "extra-extra-large",
              "extra-extra-extra-large", "accessibility-medium", "accessibility-large",
              "accessibility-extra-large", "accessibility-extra-extra-large",
              "accessibility-extra-extra-extra-large"]


def run(cmd, log=None, check=False):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if log:
        os.makedirs(os.path.dirname(log), exist_ok=True)
        with open(log, "w") as f:
            f.write("$ " + " ".join(cmd) + "\n\n" + r.stdout + "\n" + r.stderr)
    if check and r.returncode != 0:
        print(r.stdout[-3000:], r.stderr[-3000:])
        sys.exit(r.returncode)
    return r


def devices():
    r = run(["xcrun", "simctl", "list", "devices", "available", "-j"], check=True)
    out = []
    for runtime, devs in json.loads(r.stdout)["devices"].items():
        if "iOS" not in runtime:
            continue
        ver = runtime.split("iOS-")[-1].replace("-", ".")
        for d in devs:
            out.append({"name": d["name"], "udid": d["udid"], "state": d["state"], "ios": ver})
    return out


def find_device(name):
    devs = [d for d in devices() if d["name"] == name]
    if not devs:
        names = sorted({d["name"] for d in devices() if d["name"].startswith("iPhone")})
        sys.exit("No simulator named %r. iPhones available: %s" % (name, ", ".join(names)))
    devs.sort(key=lambda d: [int(x) for x in re.findall(r"\d+", d["ios"])], reverse=True)
    return devs[0]


def container_args(a):
    if a.workspace:
        return ["-workspace", a.workspace]
    if a.project:
        return ["-project", a.project]
    ws = [w for w in glob.glob(os.path.join(ROOT, "*.xcworkspace"))]
    pj = glob.glob(os.path.join(ROOT, "*.xcodeproj")) + glob.glob(os.path.join(ROOT, "*", "*.xcodeproj"))
    if ws:
        return ["-workspace", ws[0]]
    if len(pj) == 1:
        return ["-project", pj[0]]
    if not pj:
        sys.exit("No .xcodeproj found. Pass --project or --workspace.")
    sys.exit("Several projects found, pass --project: %s" % ", ".join(pj))


def build(a):
    dev = find_device(a.device)
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    log = os.path.join(LOGS, "build-%s.log" % ts)
    cmd = ["xcodebuild"] + container_args(a) + [
        "-scheme", a.scheme, "-configuration", a.config,
        "-destination", "platform=iOS Simulator,id=%s" % dev["udid"],
        "-derivedDataPath", DERIVED, "build"]
    print("Building %s for %s (iOS %s)..." % (a.scheme, dev["name"], dev["ios"]))
    r = run(cmd, log=log)
    text = r.stdout + r.stderr
    errors = [l for l in text.splitlines() if re.search(r"(error|warning):", l)]
    errs = [l for l in errors if "error:" in l]
    warns = [l for l in errors if "warning:" in l]
    if r.returncode == 0:
        print("BUILD SUCCEEDED  (%d warnings)  log: %s" % (len(set(warns)), log))
        for w in sorted(set(warns))[:30]:
            print("  " + w.strip())
    else:
        print("BUILD FAILED  log: %s" % log)
        for e in sorted(set(errs))[:40]:
            print("  " + e.strip())
        sys.exit(1)
    apps = glob.glob(os.path.join(DERIVED, "Build", "Products", "%s-iphonesimulator" % a.config, "*.app"))
    apps = [x for x in apps if not x.endswith("Tests.app")]
    if not apps:
        sys.exit("Build succeeded but no .app found in DerivedData")
    apps.sort(key=os.path.getmtime, reverse=True)
    return dev, apps[0]


def bundle_id(app):
    with open(os.path.join(app, "Info.plist"), "rb") as f:
        return plistlib.load(f)["CFBundleIdentifier"]


def boot(dev):
    if dev["state"] != "Booted":
        run(["xcrun", "simctl", "boot", dev["udid"]])
    run(["xcrun", "simctl", "bootstatus", dev["udid"], "-b"])


def shot(a):
    if a.no_build:
        dev = find_device(a.device)
        apps = glob.glob(os.path.join(DERIVED, "Build", "Products", "%s-iphonesimulator" % a.config, "*.app"))
        if not apps:
            sys.exit("No built app. Run without --no-build.")
        app = sorted(apps, key=os.path.getmtime)[-1]
    else:
        dev, app = build(a)
    bid = bundle_id(app)
    boot(dev)
    u = dev["udid"]
    run(["xcrun", "simctl", "ui", u, "appearance", a.appearance])
    if a.text_size:
        if a.text_size not in TEXT_SIZES:
            sys.exit("--text-size must be one of: " + ", ".join(TEXT_SIZES))
        run(["xcrun", "simctl", "ui", u, "content_size", a.text_size])
    if a.clean_status_bar:
        run(["xcrun", "simctl", "status_bar", u, "override", "--time", "9:41", "--dataNetwork", "wifi",
             "--wifiMode", "active", "--wifiBars", "3", "--cellularMode", "active", "--cellularBars", "4",
             "--batteryState", "charged", "--batteryLevel", "100"])
    run(["xcrun", "simctl", "install", u, app], check=True)
    run(["xcrun", "simctl", "terminate", u, bid])
    args = ["xcrun", "simctl", "launch", u, bid]
    if a.screen and a.screen != "launch":
        args += ["-DebugScreen", a.screen]
    run(args, check=True)
    time.sleep(a.wait)
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    run(["xcrun", "simctl", "io", u, "screenshot", "--type=png", out], check=True)
    if a.text_size:
        run(["xcrun", "simctl", "ui", u, "content_size", "large"])  # reset to default
    print("SCREENSHOT %s  (%s, %s, iOS %s, %s%s)" % (out, a.screen, dev["name"], dev["ios"], a.appearance,
                                                    ", text " + a.text_size if a.text_size else ""))


def test(a):
    dev = find_device(a.device)
    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    log = os.path.join(LOGS, "test-%s.log" % ts)
    bundle = os.path.join(LOGS, "test-%s.xcresult" % ts)
    cmd = ["xcodebuild"] + container_args(a) + ["-scheme", a.scheme, "-destination",
                                                "platform=iOS Simulator,id=%s" % dev["udid"],
                                                "-derivedDataPath", DERIVED, "-resultBundlePath", bundle]
    for only in a.only or []:
        cmd.append("-only-testing:%s" % only)
    cmd.append("test")
    print("Testing %s on %s (iOS %s)%s..." % (a.scheme, dev["name"], dev["ios"],
                                              " only " + ", ".join(a.only) if a.only else ""))
    r = run(cmd, log=log)
    text = r.stdout + r.stderr
    xc = [int(n) for n in re.findall(r"Executed (\d+) tests?, with \d+ failures?", text)]
    st = [int(n) for n in re.findall(r"Test run with (\d+) tests?", text)]
    count = (max(xc) if xc else 0) + (max(st) if st else 0)
    fails = []
    for l in text.splitlines():
        if re.search(r"Test Case .* failed|error: -\[|\u2718 Test .*(failed|recorded an issue)|: error: .*(XCTAssert|Expectation failed|#expect)", l):
            fails.append(l.strip())
    no_tests = "There are no test bundles available to test" in text or "isn't currently configured for the test action" in text
    if r.returncode == 0 and count > 0:
        print("TEST SUCCEEDED (%d tests)  log: %s" % (count, log))
    elif r.returncode == 0 and count == 0:
        print("TEST FAILED: no tests ran. Add test targets to the scheme's Test action.  log: %s" % log)
        sys.exit(1)
    else:
        if no_tests:
            print("TEST FAILED: the scheme has no test targets. Add them in Xcode (Edit Scheme > Test).")
        print("TEST FAILED (%d tests ran)  log: %s  results: %s" % (count, log, bundle))
        for l in list(dict.fromkeys(fails))[:40]:
            print("  " + l)
        if not fails:
            for l in [x for x in text.splitlines() if "error:" in x][:20]:
                print("  " + x.strip() if False else "  " + l.strip())
        sys.exit(r.returncode or 1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("devices")
    for name in ("build", "shot", "test"):
        s = sub.add_parser(name)
        s.add_argument("--scheme", required=True)
        s.add_argument("--project")
        s.add_argument("--workspace")
        s.add_argument("--device", default="iPhone 16 Pro")
        s.add_argument("--config", default="Debug")
        if name == "test":
            s.add_argument("--only", action="append",
                           help="Target, Target/Class or Target/Class/test (repeatable)")
        if name == "shot":
            s.add_argument("--screen", default="launch")
            s.add_argument("--out", required=True)
            s.add_argument("--appearance", default="light", choices=["light", "dark"])
            s.add_argument("--text-size")
            s.add_argument("--clean-status-bar", action="store_true")
            s.add_argument("--wait", type=float, default=3)
            s.add_argument("--no-build", action="store_true")
    a = ap.parse_args()
    if a.cmd == "devices":
        for d in devices():
            print("%-32s iOS %-6s %-9s %s" % (d["name"], d["ios"], d["state"], d["udid"]))
    elif a.cmd == "build":
        build(a)
    elif a.cmd == "shot":
        shot(a)
    else:
        test(a)


if __name__ == "__main__":
    main()
