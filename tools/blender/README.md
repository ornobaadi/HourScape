# Art pipeline (Blender)

Every city scene is **built from code** with a shared toolkit, so every city has the same camera, light, palette and materials. You only write the landmark.

```
tools/blender/
  iso_kit.py        shared: materials, geometry helpers, sky, sun, camera, render
  render_city.py    CLI entry point
  cities/
    dhaka.py        one file per city: CITY config + build(kit)
```

Requires Blender 4.2+ (tested on 5.3). Or `pip install bpy` (wheels exist for Python 3.11 with bpy 4.x) and run with `python` instead of `blender -b -P`.

## Render in the cloud (no Blender needed locally)

GitHub Actions renders the scenes (`.github/workflows/render.yml`), one parallel job per city, in about 2 minutes:

```bash
python tools/blender/dryrun.py paris london   # seconds, no Blender: catches script errors first
gh workflow run render.yml --ref <branch> -f cities=paris,london
gh run download <run-id> -D out/          # scene-<id>/ with 4 .webp + _sheet.png
python tools/blender/check_assets.py out/scene-paris --sheet out/paris_sheet.png
python tools/blender/register_scene.py --all --src-root out/
```

`_sheet.png` is the review contact sheet. It shows the four lighting keys over the app's skies, the black silhouette and a 120 px widget-size thumbnail. Look at it before registering.

`register_scene.py` copies the layers into `assets/scenes/<id>/`, upserts `assets/catalog/scenes.json` from `CITY["title"]` and `CITY["places"]`, and adds the folder to `pubspec.yaml`. `test/scene_assets_test.dart` fails if any of those three steps is missing.

Rights notes for every landmark are in `PROVENANCE.md`.

## Render the app layers for a city

```bash
blender -b -P tools/blender/render_city.py -- --city dhaka --asset-keys \
    --out assets/scenes/dhaka --res 1440x1800
```

This writes `dawn.webp`, `day.webp`, `dusk.webp` and `night.webp` with transparent backgrounds, about 150-250 KB each. The app draws the sky behind them and crossfades between them by sun elevation (`lib/engine/scene_frame.dart → lightWeights`). Takes about 2 minutes on a laptop CPU.

## Preview at real times of day (with sky)

```bash
blender -b -P tools/blender/render_city.py -- --city dhaka --date 2026-12-21
blender -b -P tools/blender/render_city.py -- --city dhaka --times morning=07:30,evening=18:05
```

Add `--save-blend` to get a `.blend` you can open and adjust by hand.

## Add a new city

1. Copy `cities/dhaka.py` to `cities/<id>.py`. Set `CITY`: title, places (ids from `assets/catalog/cities.json`, plus the GeoNames slug if it differs), lat, lon, UTC offset, camera target. Tall landmarks need a larger `ortho_scale` (up to ~104) and a higher target. Keep the tile corners inside the frame.
2. In `build(kit)`:
   - `kit.diorama(52)` makes the base tile.
   - Model the landmark from boxes, cylinders and empties. Use reference photos and get the proportions right.
   - Add surroundings with `kit.building_row(...)`, `kit.tree(...)`, `kit.lamp(...)` and `kit.floodlight(...)`.
   - Landmark helpers: `lathe` (domes, towers, bowls), `dome`, `onion`, `beam` (lattice, cables), `prism` (tapered extrusions, star plans), `gable`, `arch` (round or pointed), `opening` (doorways and windows), `shell` and `sphere_patch` (vaults and sails), `roofed`/`roofed_row` (pitched, mansard and hip roofs), `vehicle` (car, taxi, bus, double-decker, tram, van), `boat`, `palm`, `conifer`, `stone_pine`, `water` and `set_walls`.
   - Add 1–3 local details (Dhaka has rickshaws and rooftop water tanks; London could have red buses and chimney pots).
3. Preview with `--times`, then render `--asset-keys` into `assets/scenes/<id>/`.
4. Add an entry to `assets/catalog/scenes.json` with `"cities": ["<city-id>"]`.
5. Check it in the app's Scene Lab: scrub the full 24 h and try every weather.

The checklist and style rules are in `docs/design.md` under "Art style guide".

For complex landmarks, you can generate a rough mesh with an image-to-3D tool (Meshy, Tripo, Hunyuan3D). Then import it, reduce the polygon count, use the kit's flat materials, and place it in `build()`. Lighting and the camera still come from the kit.

## Keep in sync with the app

If you change `LOOK_KEYS`, `MIN_LIGHT_ELEV`, `ASSET_KEYS` or the solar maths, mirror the change in `lib/engine/scene_look.dart`, `lib/engine/scene_frame.dart` and `lib/core/solar/solar.dart`.
