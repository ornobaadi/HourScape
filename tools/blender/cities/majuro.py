"""Majuro: the Capitol Building on the atoll.

Drawn from general knowledge of published photos, shapes and colours
only: the Marshall Islands Capitol (Nitijela) in Delap, a modern
building with a big hipped roof rising in stepped tiers, crowned by a
pointed top, the roof edged in white over walls of pale grey and
cream; on a strip of atoll so thin the ocean surf and the calm lagoon
are both in sight: coconut palms, a single road down the island,
small houses with tin roofs, outrigger canoes. 1 unit = 1.5 m."""
import math

from cities._common import lamps, traffic

CITY = {
    "id": "majuro",
    "national_of": "MH",
    "title": "Nitijela, Majuro",
    "places": ["majuro-mh"],
    "lat": 7.0897, "lon": 171.3803, "tz_hours": 12,
    "north_deg": 0.0,
    "ortho_scale": 92,
    "target": (0.0, 2, 7),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    lagoon = kit.mat("majuro_lagoon", "#3CC2C9", 0.1)
    ocean = kit.mat("majuro_ocean", "#1F6FA8", 0.12)
    surf = kit.mat("surf", "#E9F4F4", 0.4)
    sand = kit.mat("majuro_sand", "#EFE6CE", 0.95)
    wall = kit.mat("nitijela_wall", "#D9D4C6", 0.8)
    roof = kit.mat("nitijela_roof", "#2F6E8E", 0.5)
    white = kit.mat("nitijela_white", "#F2F0EA", 0.6)
    kit.diorama(52)
    kit.box("lagoon", (0, -17.0, 0), (52, 18.0, 0.07), lagoon, base=True)
    kit.box("ocean", (0, 21.0, 0), (52, 10.0, 0.07), ocean, base=True)
    kit.box("reef_surf", (0, 16.5, 0), (52, 1.2, 0.1), surf, base=True)
    kit.box("lagoon_beach", (0, -7.0, 0), (52, 2.0, 0.12), sand, base=True)
    kit.box("ocean_beach", (0, 15.0, 0), (52, 2.0, 0.12), sand, base=True)
    kit.box("atoll", (0, 4.0, 0), (52, 20.0, 0.08), kit.mat("atoll_ground", "#B8B496", 0.95), base=True)
    kit.box("road", (0, 11.0, 0.08), (52, 3.6, 0.05), M.road, base=True)

    # the Capitol: a stepped, tiered hipped roof over a broad hall
    cx, cy = 0.0, 2.0
    kit.box("podium", (cx, cy, 0.08), (26.0, 14.0, 0.8), kit.mat("podium", "#BFB9AA", 0.85), base=True)
    kit.box("hall", (cx, cy, 0.88), (22.0, 11.0, 5.0), wall, base=True)
    kit.box("glass", (cx, cy - 5.55, 1.4), (18.0, 0.1, 3.4), M.window_glow, base=True)
    for k in range(10):
        kit.box("mullion", (cx - 9.0 + k * 2.0, cy - 5.62, 1.4), (0.2, 0.1, 3.4), white, base=True)
    z = 5.88
    for k, (w, d, h) in enumerate(((25.0, 14.0, 2.4), (18.0, 10.0, 2.4), (11.0, 6.5, 2.8))):
        kit.box("roof_edge", (cx, cy, z), (w + 0.4, d + 0.4, 0.35), white, base=True)
        kit.prism("roof_tier", [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], h, roof,
                  loc=(cx, cy, z + 0.35), top_scale=0.72)
        z += 0.35 + h
    kit.cyl("spire", (cx, cy, z + 1.6), 0.9, 3.2, white, 4, r2=0.0, rot=(0, 0, math.pi / 4))
    kit.cyl("flagpole", (cx - 12.0, cy - 8.5, 4.0), 0.08, 8.0, M.pole, 6)
    kit.box("mh_flag", (cx - 11.2, cy - 8.5, 6.8), (1.6, 0.05, 1.0), kit.mat("mh_blue", "#003893", 0.7), base=True)

    # houses and palms on the thin island
    kit.set_walls(["#F2C9A0", "#A9D3CC", "#F1DFA0", "#E9B8B2", "#F4EFE6"])
    for (x, y) in ((-21.0, -1.0), (-21.0, 6.0), (20.0, -1.0), (21.0, 6.0)):
        kit.roofed(x, y, 5.0, 4.5, 3.2, roof="gable", roof_h=1.2, roof_mat=M.roof)
    for k in range(16):
        x = -25 + k * 3.3 + rnd.uniform(-0.6, 0.6)
        y = rnd.choice([-5.5, 13.8]) + rnd.uniform(-0.5, 0.5)
        kit.palm(x, y, rnd.uniform(1.0, 1.25), lean=rnd.uniform(0.05, 0.2))
    for (x, y, c) in ((-12.0, -10.0, "#C9302C"), (-4.0, -9.5, "#3E78B8"), (10.0, -14.0, "#F2F0EA")):
        kit.boat(x, y, rnd.uniform(-0.3, 0.3), 4.5, c, cabin=False)
    lamps(kit, ((-12, 9.0), (0, 9.0), (12, 9.0)), height=4.5)
    kit.vehicle(-10.0, 10.2, 0, "#F2F0EA")
    kit.vehicle(10.0, 11.8, math.pi, "#2B2D33", "van")
