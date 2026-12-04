# HourScape — world clock with living places

> Working on the code? Start with [docs/HANDOFF.md](docs/HANDOFF.md), then [docs/phases.md](docs/phases.md).

Android world clock (Flutter) where every place is a small isometric diorama lit by its **real** sun, moon and weather. "HourScape" may still change before release. Package: `com.ornobaadi.hourscape`.

![mockup](docs/images/app_mockup.png)

## Docs

| File | What |
|---|---|
| [docs/PRD.md](docs/PRD.md) | Product: users, features, priorities, metrics, monetisation |
| [docs/design.md](docs/design.md) | Art style guide, sky and weather spec, typography, screens, widgets |
| [docs/architecture.md](docs/architecture.md) | Stack, scene engine, asset pipeline, widget, data, testing |
| [docs/phases.md](docs/phases.md) | Roadmap with checklists and exit criteria |
| [tools/blender/README.md](tools/blender/README.md) | How to build and render a city |

## Quick start

**Prerequisites:** Flutter (stable), Android Studio + SDK, Python 3. For art: Blender 4.2+.

The platform folders (`android/`, `ios/`) are already generated in this repo, so:

```bash
flutter pub get
flutter run
```

`scripts/bootstrap.sh` is only for regenerating the platform folders from scratch. The home-screen widgets' Android files live in `platform/android/`; after editing them run `python scripts/install_widget.py`, which copies them into `android/app/src/main/` and patches the manifest.

**No local build needed:** every push to GitHub runs CI (`.github/workflows/ci.yml`), which also builds a release APK (`hourscape-release-apk`, arm64). Download it from the run's *Artifacts* and install it on your phone. It is signed with a throwaway key per build, so uninstall the previous build first.

Launch background colours (`android/app/src/main/res/values*/styles.xml`, `drawable*/launch_background.xml`, `values/colors.xml`) and the `gradle.properties` memory limits are also hand-edited.

Then:
- First run walks you through picking home, other places and the widget.
- Swipe between places. The grid icon (top left) opens Places; the gear there opens Settings. The first place feeds the widgets.
- **Drag the sun** on the sunrise/sunset bar to move from yesterday to three days ahead: the scene, clock and weather (past and forecast) follow. The clock icon (top right) opens the ruler to compare all your places.
- Tap the place name for sunrise, sunset, moon and the next hours of weather. Long-press it for the **Scene Lab** (force any weather, scrub time).
- Long-press the home screen → Widgets → "City clock" (4×2) or "City clock (small)" (2×2).

### Full place catalogue

The repo ships a 50-place sample. For the full ~25k places (GeoNames, population ≥ 15k):

```
python tools/data/fetch_geonames.py
python tools/data/build_cities.py --min-pop 15000 --out assets/catalog/cities.json
```

> **Careful:** this overwrites `assets/catalog/cities.json`, including the 20 places added by hand for the landmark scenes (Agra, Athens, Venice, …). `test/scene_assets_test.dart` will flag any scene whose place ids are no longer in the catalogue; add the missing places back or adjust `CITY["places"]` before shipping.

### Fonts

The app uses **Newsreader** for the clock, place names and titles and **Inter** for everything else, both Google Fonts under the SIL Open Font License 1.1. Static Regular/Medium(/SemiBold) instances, cut from the variable fonts at fixed optical sizes (Newsreader 72 pt, Inter 14 pt) with fontTools, are bundled in `assets/fonts/` with their licences (`OFL-*.txt`), registered in `pubspec.yaml`, and named in `AppFonts` (`lib/theme/app_theme.dart`).

## What's tested and what isn't

- ✅ `flutter analyze` clean; `flutter test` runs 57 tests: the pure engine, clock text and TalkBack sentence, a contrast sweep over every sky, lightning limits, settings, time travel, daylight bands (incl. polar night and midnight sun), search ranking, hourly weather, and widget tests for the clock, places, search, two-pane, time travel, details, settings and onboarding. Two of them are golden images of the renderer (`test/golden/`, tag `golden`).
- ✅ The Blender pipeline was run: it produced `assets/scenes/dhaka/*.webp`.
- ⚠️ Not yet run on a real device. The Android build (Kotlin widget, plugins) and the WorkManager background render are unverified until the first `flutter run`.

## Project map

```
lib/core        sun/moon maths, time formatting, theme
lib/data        city + weather models and repositories
lib/engine      scene frame, renderer, assets, animated view   ← the heart
lib/features    clock, cities, scene lab
lib/widgets_sync  background widget refresh
assets/         city list, scene catalog, scene layers
platform/       Android widget files installed by bootstrap
tools/blender   art pipeline (one Python file per city)
tools/data      GeoNames → cities.json
```

## Make a new city

Scenes are modelled in code (`tools/blender/cities/<id>.py`) and rendered on GitHub Actions, so Blender isn't needed locally:

```bash
python tools/blender/dryrun.py london                    # checks the script in seconds
gh workflow run render.yml --ref <branch> -f cities=london
gh run download <run-id> -D out/                         # layers + _sheet.png to review
python tools/blender/register_scene.py --all --src-root out/
```

The bundled scenes cover all 70 catalogue places, rendered at 1440×1800 and decoded at screen width (about 430 KB per city, ~30 MB in total). See `tools/blender/README.md` for the details and `tools/blender/PROVENANCE.md` for rights notes. Check that file before release: several modern landmarks have trademarked images.

## Credits and licences

- City data: GeoNames (CC BY 4.0). Credit it in the app's About screen.
- Weather: Open-Meteo. The free tier is non-commercial, so switch to a commercial plan before charging money.
