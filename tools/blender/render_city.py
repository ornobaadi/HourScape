"""
Render a city scene.

App layers (transparent, fixed lighting keys -> drop straight into the app):
    blender -b -P tools/blender/render_city.py -- --city dhaka --asset-keys \
        --out assets/scenes/dhaka --res 1440x1800

Preview with sky at real sun positions for a date (dawn/noon/sunset/night):
    blender -b -P tools/blender/render_city.py -- --city dhaka --date 2026-12-03 --out tools/blender/out

Custom moments (local time):
    ... -- --city dhaka --times morning=07:30,evening=18:05

Add --save-blend to also write <out>/<city>.blend for hand-editing.
"""
import argparse
import importlib
import os
import sys
from datetime import date as date_cls, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import iso_kit  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
ap = argparse.ArgumentParser()
ap.add_argument("--city", required=True)
ap.add_argument("--out", default=os.path.join(HERE, "out"))
ap.add_argument("--asset-keys", action="store_true")
ap.add_argument("--date")
ap.add_argument("--times")
ap.add_argument("--res", default="960x1200")
ap.add_argument("--samples", type=int, default=32)
ap.add_argument("--transparent", action="store_true")
ap.add_argument("--format", default="WEBP", help="for --asset-keys: WEBP or PNG")
ap.add_argument("--save-blend", action="store_true")
args = ap.parse_args(argv)

city = importlib.import_module(f"cities.{args.city}")
cfg = city.CITY
res = tuple(int(v) for v in args.res.lower().split("x"))
out = os.path.abspath(args.out)
os.makedirs(out, exist_ok=True)

kit = iso_kit.Kit()
city.build(kit)
transparent = args.transparent or args.asset_keys
kit.setup(cfg["ortho_scale"], cfg["target"], res=res, samples=args.samples, transparent=transparent)
if args.save_blend:
    import bpy
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, f"{cfg['id']}.blend"))

if args.asset_keys:
    fmt = kit.set_format(args.format.upper(), True)
    ext = "webp" if fmt == "WEBP" else "png"
    for name, (el, az) in iso_kit.ASSET_KEYS.items():
        kit.apply_sun(el, az, cfg.get("north_deg", 0.0))
        path = os.path.join(out, f"{name}.{ext}")
        print(f"[render] {cfg['id']} {name:6s} sun {el:5.1f}° az {az:5.1f}° -> {path}")
        kit.render(path)
else:
    tz = timezone(timedelta(hours=cfg["tz_hours"]))
    day = date_cls.fromisoformat(args.date) if args.date else datetime.now(tz).date()
    if args.times:
        moments = []
        for part in args.times.split(","):
            label, hm = part.split("=")
            hh, mm = (int(v) for v in hm.split(":"))
            moments.append((label.strip(), datetime(day.year, day.month, day.day, hh, mm, tzinfo=tz)))
    else:
        rise, noon, sset = iso_kit.sun_events(day, cfg["lat"], cfg["lon"], cfg["tz_hours"])
        moments = [("dawn", rise + timedelta(minutes=20)), ("noon", noon),
                   ("sunset", sset - timedelta(minutes=20)),
                   ("night", datetime(day.year, day.month, day.day, 20, 30, tzinfo=tz))]
    for label, dt in moments:
        el, az = iso_kit.solar_position(dt.astimezone(timezone.utc), cfg["lat"], cfg["lon"])
        kit.apply_sun(el, az, cfg.get("north_deg", 0.0))
        path = os.path.join(out, f"{cfg['id']}_{label}.png")
        print(f"[render] {cfg['id']} {label:7s} {dt:%Y-%m-%d %H:%M} sun {el:5.1f}° az {az:5.1f}° -> {path}")
        kit.render(path)
print("[render] done")
