"""Lagos: the National Arts Theatre at Iganmu, the "military cap": an oval
hall ringed by white concrete fins that sweep up and out to a dark green
roof. Yellow danfo buses with black stripes, okadas and a keke.

Checked against the Wikipedia photo this session (shape and colour only):
a long oval on a white podium; tall white fins curve outward from the
podium edge to the roof rim; between them, dark glazing; the roof is a
low dark green cap. Built 1976 (Technoexportstroy, after the Palace of
Culture in Varna). Dimensions from the photo's proportions, not measured.
Rights: see PROVENANCE.md."""
import math

from cities._common import lamps, three_wheeler, wash

CITY = {
    "id": "lagos",
    "national_of": "NG",
    "title": "National Arts Theatre",
    "places": ["lagos-ng"],
    "lat": 6.4752,
    "lon": 3.3685,
    "tz_hours": 1,
    "north_deg": 0.0,
    "ortho_scale": 94,
    "target": (2.5, 0, 14),
}


def build(kit):
    M, rnd = kit.M, kit.rnd
    white = kit.mat("theatre_white", "#ECE9E1", 0.7)
    green = kit.mat("theatre_green", "#2F5B4C", 0.55)
    kit.set_walls(["#E9DCC4", "#D8E0D4", "#E6CFC3", "#CDD3DB", "#F0E2B8"])

    kit.diorama(52)
    kit.road(-22.5, 6.0, 52)
    kit.box("footpath", (0, -18.8, 0), (52, 1.4, 0.18), M.stone, base=True)
    kit.box("forecourt", (0, -8.5, 0), (46, 14, 0.06), M.plaza, base=True)
    kit.box("drive", (0, -12.5, 0.06), (8, 9, 0.03), M.road, base=True)

    theatre(kit, 1.0, 4.0, white, green)
    wash(kit, (1.0, 4.0, 0.0), 12.0, 17.0, energy=0.9)

    for x, y in [(-22, -14), (-14, -14), (13, -14), (22, -14), (-23, -3), (23, -3), (-22, 18), (22, 19)]:
        kit.tree(x, y, rnd.uniform(1.0, 1.3))
    for x in (-8, 8):
        kit.palm(x, -15.2, 0.85)
    lamps(kit, ((-16, -16.5), (0, -16.5), (16, -16.5), (-6, -5), (8, -5)))
    # danfo: yellow minibuses with black side stripes
    for x, lane in [(-16, 0), (-4, 1), (9, 0)]:
        v = kit.vehicle(x, -21.2 if lane == 0 else -23.8, 0 if lane == 0 else math.pi, "#F2B81E", "van")
        for z in (0.7, 1.02):
            kit.box("danfo_stripe", (0, 0, z), (4.85, 2.04, 0.12), M.dark, v, base=True)
    three_wheeler(kit, 19, -23.8, math.pi, "#E9C335")
    kit.vehicle(22, -21.2, 0, "#1E1F22", "car")


def theatre(kit, x, y, white, green):
    e = kit.empty("NationalTheatre", (x, y, 0))
    RX, RY = 17.5, 12.0          # podium semi-axes
    kit.lathe("podium", [(1.0, 0), (1.0, 3.0), (0.985, 3.25)], white, 48, (0, 0, 0), e, sx=RX, sy=RY)
    kit.lathe("podium_band", [(1.003, 1.2), (1.003, 2.1)], kit.M.window_glow, 48, (0, 0, 0), e, sx=RX, sy=RY,
              caps=False)
    # recessed glazed drum between the fins
    kit.lathe("drum", [(0.86, 3.25), (0.9, 6.2), (0.95, 8.4)], kit.M.window_glow, 48, (0, 0, 0), e, sx=RX, sy=RY)
    # the cap: flared rim, low dark green crown
    kit.lathe("cap", [(1.02, 8.3), (1.1, 9.0), (1.07, 9.5), (0.82, 10.4), (0.45, 11.0), (0, 11.2)], green, 48,
              (0, 0, 0), e, sx=RX, sy=RY)
    kit.lathe("cap_rim", [(1.105, 8.9), (1.105, 9.2)], white, 48, (0, 0, 0), e, sx=RX, sy=RY, caps=False)
    # white fins sweeping up and out from the podium edge to the rim
    n = 36
    for k in range(n):
        a = 2 * math.pi * k / n
        c, s = math.cos(a), math.sin(a)
        pts = [(0.97, 3.25), (0.99, 5.0), (1.03, 6.8), (1.08, 8.4), (1.1, 9.1)]
        P = [(c * r * RX, s * r * RY, z) for r, z in pts]
        for p0, p1 in zip(P, P[1:]):
            kit.beam("fin", p0, p1, 0.5, white, e, d=0.9)
    # entrance canopy on the front
    kit.box("canopy", (0, -RY - 1.6, 3.0), (10, 3.6, 0.35), white, e, base=True)
    for sx in (-4.5, -1.5, 1.5, 4.5):
        kit.cyl("canopy_col", (sx, -RY - 3.0, 1.5), 0.2, 3.0, white, 10, e)
