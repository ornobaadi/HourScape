"""Installs the hand-maintained Android widget files from platform/android/
into the generated android/ project. Run after editing anything in
platform/android/ (CLAUDE.md: edit the sources, not the copies).

    python scripts/install_widget.py [package]   # default com.ornobaadi.hourscape
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = sys.argv[1] if len(sys.argv) > 1 else "com.ornobaadi.hourscape"
SRC = os.path.join(ROOT, "platform", "android")
MAIN = os.path.join(ROOT, "android", "app", "src", "main")

kdir = os.path.join(MAIN, "kotlin", *PKG.split("."))
os.makedirs(kdir, exist_ok=True)
for name in sorted(os.listdir(os.path.join(SRC, "kotlin"))):
    if not name.endswith(".kt"):
        continue
    text = open(os.path.join(SRC, "kotlin", name), encoding="utf-8").read()
    with open(os.path.join(kdir, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text.replace("PACKAGE_NAME", PKG))
    print("kotlin", name)

res_src = os.path.join(SRC, "res")
for dirpath, _, files in os.walk(res_src):
    rel = os.path.relpath(dirpath, res_src)
    out = os.path.join(MAIN, "res", rel)
    os.makedirs(out, exist_ok=True)
    for name in files:
        if name.endswith(".xml"):  # e.g. android:configure names the package
            text = open(os.path.join(dirpath, name), encoding="utf-8").read()
            with open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as f:
                f.write(text.replace("PACKAGE_NAME", PKG))
        else:
            shutil.copyfile(os.path.join(dirpath, name), os.path.join(out, name))
        print("res", os.path.join(rel, name))

subprocess.check_call([sys.executable, os.path.join(ROOT, "scripts", "patch_manifest.py"),
                       os.path.join(MAIN, "AndroidManifest.xml")])
