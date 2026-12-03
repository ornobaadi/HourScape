"""
Run city scripts without Blender: stub bpy/bmesh/mathutils modules catch
Python mistakes (typos, wrong arguments, zero-length beams, duplicate face
vertices) in seconds before spending a cloud render.

    python tools/blender/dryrun.py paris london
    python tools/blender/dryrun.py --all

It does not check how anything looks; render.yml does that.
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "dryrun_stubs"))
sys.path.insert(0, HERE)

import bmesh  # noqa: E402  (stub)
import bpy  # noqa: E402  (stub)
import iso_kit  # noqa: E402

ids = sys.argv[1:]
if ids == ["--all"]:
    ids = sorted(f[:-3] for f in os.listdir(os.path.join(HERE, "cities")) if f.endswith(".py") and not f.startswith("_"))
failed = 0
for city in ids:
    bpy.OBJECTS.clear()
    bmesh.STATS.update(verts=0, faces=0)
    try:
        mod = importlib.import_module(f"cities.{city}")
        kit = iso_kit.Kit()
        mod.build(kit)
        kit.setup(mod.CITY["ortho_scale"], mod.CITY["target"], res=(720, 900))
        for el, az in iso_kit.ASSET_KEYS.values():
            kit.apply_sun(el, az)
        for key in ("title", "places"):
            assert key in mod.CITY, f"CITY is missing '{key}'"
        print(f"{city:14s} ok  objects={len(bpy.OBJECTS):5d} verts~{bmesh.STATS['verts']}")
    except Exception as e:  # report and keep going
        failed += 1
        print(f"{city:14s} FAILED  {type(e).__name__}: {e}")
sys.exit(1 if failed else 0)
