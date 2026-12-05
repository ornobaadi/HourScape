"""Sydney: the Opera House on Bennelong Point with the Harbour Bridge
behind, green-and-cream ferries.

Proportions (Sydney Opera House / Arup): 183 m long, 120 m wide, 65 m high.
The roof "shells" are spherical triangles cut from one sphere of 75.2 m
radius, nested in two rows over the two main halls plus a small pair over
the restaurant, all on a granite-faced podium.
Scale: 1 unit = 5 m. The bridge is stylised (shorter span) as backdrop."""
import math

CITY = {
    "id": "sydney",
    "national_of": "AU",
    "title": "Sydney Opera House",
    "places": ["sydney-au"],
    "lat": -33.8568,
    "lon": 151.2153,
    "tz_hours": 10,
    "north_deg": 0.0,
    "ortho_scale": 96,
    "target": (2.5, 0, 18),
}

S = 1 / 5
R = 75.2 * S


def build(kit):
    M, rnd = kit.M, kit.rnd
    tile = kit.mat("soh_tile", "#F4F2EB", 0.45)
    granite = kit.mat("soh_podium", "#D5BFA0", 0.85)
    glass = kit.mat("soh_glass", "#3E4C5E", 0.2, "#FFC878", 3.0, night=True)
    steel = kit.mat("bridge_steel", "#7E868E", 0.5)
    kit.set_walls(["#E2D6C2", "#CFC3B0", "#E9E1D2", "#BFC9D2"])

    kit.diorama(52)
    kit.water(0, 0, 52, 52)
    # Bennelong Point and the forecourt / Botanic Garden edge on the left
    kit.box("land", (-21.0, -3, 0), (10, 46, 0.6), M.plaza, base=True)
    kit.box("garden", (-23.5, 6, 0.6), (5, 26, 0.1), M.grass, base=True)
    kit.box("podium", (-1.5, -4.0, 0), (36, 22, 3.0), granite, base=True)
    for i in range(6):  # monumental steps at the landward end
        kit.box("step", (-19.5 - i * 0.35, -4.0, 0), (0.6, 14 - i * 0.2, 3.0 - i * 0.5), granite, base=True)

    z = 3.0
    # two halls: rows of nested shells opening towards +X, tallest at the front
    for yc, scale in [(-8.5, 1.0), (1.5, 0.88)]:
        shells = [(-15.0, 5.5, 7.0), (-11.5, 6.8, 9.6), (-7.0, 8.2, 12.6)]
        for x0, L, H in shells:
            vault(kit, x0, yc, z, L * scale, 7.6 * scale, H * scale, tile, glass, opens=1)
        # the small shells at the back face the other way
        vault(kit, -15.2, yc, z, 4.2 * scale, 6.4 * scale, 5.6 * scale, tile, glass, opens=-1)
    # restaurant: a small pair near the steps
    vault(kit, 8.0, -4.0, z, 3.6, 5.0, 5.0, tile, glass, opens=1)
    vault(kit, 10.2, -4.0, z, 3.0, 4.4, 3.8, tile, glass, opens=-1)

    harbour_bridge(kit, steel, granite)

    for x, yy in [(-23, -18), (-24, -12), (-22.5, 14), (-24, 19)]:
        kit.tree(x, yy, rnd.uniform(0.85, 1.1))
    for p in [(-18, -16), (-18, 8), (14, -14.5), (14, 6.5)]:
        kit.lamp(*p)
    for sx in (-1, 1):
        kit.floodlight((-1.5 + sx * 12, -18, 0.6), (-4, -4, 9), energy=13000, cone_deg=55)
    for x, yy, yaw in [(12, -20, 0.2), (17, -8, 1.4), (6, 14, -0.3)]:
        kit.boat(x, yy, yaw, 7.5, "#2F7A45")
    kit.boat(18, 12, 2.2, 4.5, "#F4F1E6", cabin=False)


def vault(kit, x0, yc, z, L, w, H, tile, glass, opens=1):
    """One roof shell: two spherical triangles meeting along a ridge that rises
    from the back point to the apex over the open, glazed mouth."""
    d = opens
    back = (x0, yc, z)
    fl = (x0 + d * L, yc - w / 2, z)
    fr = (x0 + d * L, yc + w / 2, z)
    apex = (x0 + d * L * 1.08, yc, z + H)
    if d > 0:
        kit.sphere_patch("shell_l", back, fl, apex, R, tile, n=8, thickness=0.22)
        kit.sphere_patch("shell_r", back, apex, fr, R, tile, n=8, thickness=0.22)
    else:
        kit.sphere_patch("shell_l", back, apex, fl, R, tile, n=8, thickness=0.22)
        kit.sphere_patch("shell_r", back, fr, apex, R, tile, n=8, thickness=0.22)
    inset = 0.25 * d
    kit.mesh("mouth", [(fl[0] - inset, fl[1] + 0.2, z), (fr[0] - inset, fr[1] - 0.2, z),
                       (apex[0] - inset * 3, yc, z + H * 0.92)], [[0, 1, 2]], glass)


def harbour_bridge(kit, steel, granite):
    """Steel through-arch bridge with granite pylons, across the back."""
    y0, y1 = 19.5, 23.0
    deck_z = 6.0
    span = 20.0
    top = 17.0
    def arch_z(x, peak):
        return deck_z + (peak - deck_z) * (1 - (x / span) ** 2) if abs(x) <= span else deck_z
    xs = [span * (i / 10 - 1) for i in range(21)]
    for yy in (y0, y1):
        for a, b in zip(xs, xs[1:]):
            kit.beam("upper_chord", (a, yy, arch_z(a, top)), (b, yy, arch_z(b, top)), 0.5, steel)
            kit.beam("lower_chord", (a, yy, arch_z(a, top - 3.2) - 1.0), (b, yy, arch_z(b, top - 3.2) - 1.0), 0.55, steel)
        for x in xs[1:-1]:
            kit.beam("post", (x, yy, arch_z(x, top - 3.2) - 1.0), (x, yy, arch_z(x, top)), 0.2, steel)
            if abs(x) > 4:
                kit.beam("hanger", (x, yy, deck_z), (x, yy, arch_z(x, top - 3.2) - 1.0), 0.12, steel)
    for x in xs[2:-2:2]:
        kit.beam("top_brace", (x, y0, arch_z(x, top)), (x, y1, arch_z(x, top)), 0.25, steel)
    kit.box("deck", (0, (y0 + y1) / 2, deck_z - 0.6), (52, y1 - y0 + 1.0, 0.6), steel, base=True)
    for sx in (-1, 1):
        kit.box("pylon", (sx * (span + 2.2), (y0 + y1) / 2, 0), (3.4, 5.2, 13.5), granite, base=True)
        kit.box("pylon_top", (sx * (span + 2.2), (y0 + y1) / 2, 13.5), (3.0, 4.6, 1.2), granite, base=True)
        for px in (0, sx * 3.5):
            pass
