"""Victoria, Seychelles: the Clock Tower.

Drawn from general knowledge of published photos, shapes and colours
only: the small silver-painted cast-iron clock tower (1903, "Lorloz"),
modelled on the Little Ben of London, at the crossroads in the heart of
the capital: a stepped plinth, a slender fluted shaft, the square clock
stage with four faces, a little domed and pinnacled top; low colonial
shop houses with red roofs and verandas round it; the green granite
peaks of Morne Seychellois behind. Tower enlarged; 1 unit = 0.7 m."""
import math

from cities._common import lamps

CITY = {
    "id": "victoria_sc",
    "national_of": "SC",
    "title": "Victoria Clock Tower",
    "places": ["victoria-sc"],
    "lat": -4.6191, "lon": 55.4513, "tz_hours": 4,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 2, 9),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    silver = kit.mat("lorloz_silver", "#C7CCD1", 0.35)
    dark = kit.mat("lorloz_trim", "#4A5058", 0.5)
    face = kit.mat("lorloz_face", "#F4F1E8", 0.4)
    kit.diorama(52)
    # the crossroads
    kit.road(-2.0, 7.0, 52)
    kit.box("cross_road", (0, -6.0, 0), (7.0, 40.0, 0.06), M.road, base=True)
    for y in (-20, -13, 10, 17):
        kit.box("dash", (0, y, 0.06), (0.25, 2.2, 0.02), M.line, base=True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.box("kerb", (sx * 15.05, -2 + sy * 4.1, 0), (21.9, 1.2, 0.18), M.stone, base=True)
            y0, y1 = (2.1, 14.0) if sy > 0 else (-26.0, -6.1)
            kit.box("kerb", (sx * 4.1, (y0 + y1) / 2, 0), (1.2, y1 - y0, 0.18), M.stone, base=True)

    # the clock tower on its island in the middle of the junction
    cx, cy = 0.0, -2.0
    kit.cyl("island", (cx, cy, 0.15), 3.4, 0.3, M.stone, 20)
    e = kit.empty("lorloz", (cx, cy, 0.3), scale=1.7)
    cx, cy = 0.0, 0.0
    kit.box("plinth", (cx, cy, 0.0), (2.6, 2.6, 1.2), silver, base=True, parent=e)
    kit.box("plinth_cap", (cx, cy, 1.5), (2.2, 2.2, 0.4), dark, base=True, parent=e)
    kit.cyl("shaft", (cx, cy, 1.9 + 3.6), 0.55, 7.2, silver, 12, r2=0.45, parent=e)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        kit.cyl("shaft_rib", (cx + 0.55 * math.cos(a), cy + 0.55 * math.sin(a), 1.9 + 3.6), 0.12, 7.2, dark, 6,
                parent=e)
    z = 9.1
    kit.box("clock_stage", (cx, cy, z), (2.4, 2.4, 2.4), silver, base=True, parent=e)
    for k in range(4):
        a = k * math.pi / 2
        kit.cyl("clock_face", (cx + 1.22 * math.cos(a), cy + 1.22 * math.sin(a), z + 1.2), 0.9, 0.08, face, 20,
                rot=(math.pi / 2, 0, a + math.pi / 2), parent=e)
    for sx in (-1, 1):
        for sy in (-1, 1):
            kit.cyl("corner_pinnacle", (cx + sx * 1.2, cy + sy * 1.2, z + 2.4 + 0.5), 0.15, 1.0, dark, 6, r2=0.03,
                    parent=e)
    kit.box("stage_cap", (cx, cy, z + 2.4), (2.7, 2.7, 0.3), dark, base=True, parent=e)
    kit.dome("top_dome", (cx, cy, z + 2.7), 1.0, silver, h=1.4, segs=12, parent=e)
    kit.cyl("finial", (cx, cy, z + 4.1 + 0.6), 0.08, 1.2, dark, 6, parent=e)
    kit.box("clock_light", (cx, cy, z + 0.2), (2.3, 2.3, 2.0),
            kit.mat("clock_glow", "#F4F1E8", 0.4, "#FFE8B0", 2.5, night=True), base=True, parent=e)

    cx, cy = 0.0, -2.0

    # colonial shop houses round the corners
    red = kit.mat("victoria_roof", "#B5442E", 0.75)
    white = kit.mat("veranda_white", "#F2EFE8", 0.6)
    kit.set_walls(["#F3E7C6", "#E9D7B9", "#CFE3DC", "#F2C9C0", "#EFE9DE"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            y0 = -2 + sy * 11.0
            for k in range(2):
                x = sx * (8.5 + k * 8.0)
                kit.roofed(x, y0 + sy * 1.5, 7.0, 7.0, 4.6 if sy < 0 else 5.6, roof="hip", roof_h=1.4, roof_mat=red)
                fy = y0 + sy * 1.5 - sy * 3.5
                kit.box("veranda_roof", (x, fy - sy * 1.2, 2.9), (7.2, 2.4, 0.2), red, base=True)
                for p in (-3.2, 0, 3.2):
                    kit.box("veranda_post", (x + p, fy - sy * 2.2, 0.18), (0.15, 0.15, 2.72), white, base=True)
                kit.box("shopfront", (x, fy - sy * 0.03, 0.18), (5.0, 0.08, 2.2), M.window_glow, base=True)
    # Morne Seychellois: green granite peaks with bare rock faces
    green = kit.mat("morne_green", "#3F7A45", 0.95)
    granite = kit.mat("morne_granite", "#8A8C88", 0.95)
    for (x0, x1, h, ts) in ((-26.0, -4.0, 15.0, 0.25), (-12.0, 12.0, 20.0, 0.15), (6.0, 26.0, 16.0, 0.3)):
        kit.prism("morne", [(x0, 17.0), (x1, 17.0), (x1, 25.8), (x0, 25.8)], h, green, top_scale=ts)
    for (x, h) in ((-6.0, 9.0), (8.0, 7.0)):   # bare granite slabs on the slopes
        kit.prism("morne_rock", [(x - 2.2, 18.2), (x + 2.2, 18.6), (x + 1.2, 20.5), (x - 1.6, 20.2)], h, granite,
                  top_scale=0.4)
    for (x, y) in ((-21, 4.8), (21, 4.8), (-21, -8.6), (21, -8.6)):
        kit.tree(x, y, 0.75)
    lamps(kit, ((-5.5, 3.5), (5.5, -7.5)))
    for ang in (-130, -50):
        a = math.radians(ang)
        kit.floodlight((cx + math.cos(a) * 12, cy + math.sin(a) * 12, 2.0), (cx, cy, 13.0), energy=2200,
                       cone_deg=35)
    kit.vehicle(-14.0, -3.2, 0, "#F2F0EA")
    kit.vehicle(12.0, -0.8, math.pi, "#3E78B8", "bus")
    kit.vehicle(-1.2, 8.0, -math.pi / 2, "#C9302C")
