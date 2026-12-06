# Start here (session handoff)

Read this first in every new work session, then `docs/phases.md` for the
task queue. Last updated: 4 Dec 2026, after the drag-through-time, fonts and
70-landmarks work.

## 1. What HourScape is, in one paragraph

An Android world clock. Each saved place is a full-screen isometric diorama of
its landmark, lit by that place's real sun, moon and weather, with one big
time line at the top and a placard at the bottom. You swipe between places,
drag the sun along the day bar to move from yesterday to three days ahead
(weather follows), and keep a home-screen widget. Product goals: `docs/PRD.md`.
Design rules: `docs/design.md` (§10 wins over any skill). Code map:
`docs/architecture.md`.

## 2. Where things stand

| Area | State |
|---|---|
| App code | Phase 0 and Phase 1 features written (clock, places, search, details, settings, onboarding, time travel, ruler, widgets, Scene Lab, tablet two-pane). Phase 2 (4 Dec 2026): per-widget place, 4×4 widget, good time to call. **Never run on a real phone by an AI session**; the user tests release APKs. |
| Tests | ~70 tests in CI (`flutter test --exclude-tags golden`); goldens are renderer-only and local. |
| Scenes | 259 landmark scenes (210 of them stand in for their whole country) + 6 generic archetypes (every place gets one). Only 10 landmarks + the archetypes ship in the APK; the rest download on demand (§5b). Rights flags in `tools/blender/PROVENANCE.md`. |
| Fonts | Gabarito (clock Regular, names, titles; chosen 5 Dec 2026) + Manrope (text), static weights in `assets/fonts/` (OFL); the widget uses the same via `platform/android/res/font/`. Chosen 4 Dec 2026 after the user rejected Newsreader (wanted sans). |
| Build | CI builds a **release** APK (arm64) on every push; signed with the runner's throwaway debug key, so each build needs an uninstall first (fix: Phase 1 task P1-02). |
| Catalogue | 31,788 places (GeoNames 15k+, compact v2 JSON, 2 MB). Rebuild: `python tools/data/fetch_geonames.py` then `python tools/data/build_cities.py --min-pop 15000 --merge assets/catalog/cities.json --out assets/catalog/cities.json`. |
| Git | Public repo `ornobaadi/HourScape`, branch `main`. Tags: `phase-1`, `cities-33`, `cities-58`. Commit per finished task; tag at phase ends. |

## 3. How to work here (hard rules)

1. **Nothing heavy on this PC** (8 GB RAM): no `flutter run`, `flutter build`,
   Gradle, Blender, emulators, or any `flutter test` (not even one file). Push and let
   GitHub Actions do it. Small Python scripts and `python tools/blender/dryrun.py`
   are fine. Don't ask the user to run builds either: give them the APK link.
2. **The repo is public.** Never commit secrets, keystores, `.env`, `key.properties`,
   or the user's email. `.agents/` and `.claude/` stay ignored.
3. **Art is code.** Never hand-edit WebP layers: change `tools/blender/cities/<id>.py`,
   render in the cloud, review, register.
4. **Keep Dart and Blender in sync** (`LOOK_KEYS`, `MIN_LIGHT_ELEV`, `ASSET_KEYS`, solar maths).
5. **Pure Dart stays pure** (`lib/core/**`, `lib/data/models/**`, `engine/scene_look.dart`,
   `scene_frame.dart`, `scene_catalog.dart`).
6. Before calling a task done: CI green on `main` (check with `gh`), docs updated,
   one commit with a clear message. Ask before anything outward-facing that
   isn't a push to this repo (Play Console, paid services, posting).
7. Taste decisions (fonts, colours, layout): mock them up in context and show
   the user before committing to one.

## 4. The three cloud loops

```bash
# 1. App: every push runs ci.yml (analyze → tests → release APK artifact)
gh run list --workflow ci.yml --limit 3
gh run view <id> --log-failed | grep -E "error •|Expected:|Actual:|The following"
gh run download <id> -n hourscape-release-apk -D <dir>        # APK for the user

# 2. Scenes: dry-run locally, render in the cloud, review, register
python tools/blender/dryrun.py <city>
gh workflow run render.yml --ref main -f cities=<city>[,<city>…]
gh run download <id> -D <scratch>/r                           # scene-<city>/ 4 webp + _sheet.png
python tools/blender/check_assets.py <scratch>/r/scene-<city>
python tools/blender/register_scene.py --all --src-root <scratch>/r

# 3. UI screenshots (real fonts + real scenes, phone size) to review polish
gh workflow run screens.yml --ref main                        # test/screenshots/app_screens_test.dart
gh run download <id> -D <scratch>/screens                     # app-screens/*.png
```

Review renders as full-resolution crops and as day and night mosaics, not
only thumbnails. Known render traps: coplanar faces render black (lift water
to z=0.07); unparented `beam`/`box` calls with local coordinates land at the
origin; ground-level floodlights make hot spots (use `_common.wash`).

Reference photos for landmarks: Wikipedia `pageimages` thumbnails fetched with
curl into the scratchpad and viewed as a contact sheet. Record in the city
file's docstring what was checked (shape/colour vs dimensions).

## 5. Where to change what

| Want to change | Look in |
|---|---|
| Clock screen, placard, day-bar scrubber, Back to now | `lib/features/clock/city_clock_view.dart` |
| Paging, parallax, two-pane | `lib/features/clock/clock_page.dart` |
| Multi-place ruler | `lib/features/clock/time_ruler.dart` |
| Time-travel range and snapping, all providers | `lib/providers.dart` (`TimeTravelNotifier`) |
| Weather fetch / interpolation | `lib/data/weather/open_meteo_client.dart`, `lib/data/models/weather.dart` (`WeatherNow.at`) |
| Scene drawing, animation | `lib/engine/scene_renderer.dart`, `scene_view.dart` |
| Image decode and cache | `lib/engine/scene_assets.dart` |
| Theme tokens, fonts | `lib/theme/app_theme.dart`, `pubspec.yaml` `fonts:` |
| Widget (Android) | `platform/android/` then `python scripts/install_widget.py`; Dart side `lib/widgets_sync/` |
| A city's scene | `tools/blender/cities/<id>.py`, shared helpers `cities/_common.py`, kit `iso_kit.py` |
| Place list | `assets/catalog/cities.json` (v2; always rebuild with `--merge` so ids stay stable) |
| Screenshot scenarios | `test/screenshots/app_screens_test.dart` |

## 5b. Scenes that download (P1-08)

Only 10 landmarks + the 6 archetypes ship in the APK; the other landmarks are
marked `"bundled": false` in `scenes.json` and download from `remoteRoots`
(raw.githubusercontent.com, then jsDelivr), pinned to a git tag. Their row
thumbnails are always bundled. Offline, the matching archetype stands in
(`SceneCatalog.resolveArchetype`), and the download retries every 10 minutes;
adding a place prefetches its layers.

New landmark: `register_scene.py` makes it remote by default (`--bundle` to
ship it). Then commit, tag and push, and point `remoteRoots` at the new tag:
`git tag scenes-v2 && git push origin scenes-v2`. Never move or delete an old
`scenes-vN` tag: installed apps download from it.

## 6. Known issues and loose ends

- **Fixed 4 Dec 2026 (first device report):** grey boxes for Amsterdam, Stockholm,
  Reykjavik and Kuala Lumpur (trimmed tz database; now `latest_all` + `locationFor`
  fallback + `test/catalog_test.dart`); 4×2 widget cut off the landmark (now fitted
  by the outline `bounds` in scenes.json, checked by `test/widget_layout_test.dart`
  and the `14_widgets.png` sheet from `screens.yml`). Rows show landmark thumbnails
  (`thumb_day/night.webp`, from `tools/blender/make_thumbs.py`).

- **Developer options ship in release APKs for now** (6 Dec 2026): Settings ›
  Developer options (`lib/features/dev/dev_options_page.dart`): add every
  landmark place, Scene lab, sky showcase (`ambientShowcase` in
  `scene_frame.dart`), download/delete scenes, replay onboarding. **Before the
  Play release:** set `kDevTools = false` (or delete the folder, the Settings
  row and `ambientShowcase`).
- **Generic archetypes are stand-ins only** (6 Dec 2026): every country has a
  national scene, so `SceneCatalog.resolve` never returns an archetype; they
  show only while a remote landmark downloads or the phone is offline.
- **Each APK has a new signature** until a real upload key exists. (P1-02)
- **Widget background render is unproven on real phones** (WorkManager isolate,
  OEM battery savers). Needs the user's device report. (P0-2)
- **Screenshot test**: the fling in "new landmark scenes" sometimes skips a page
  (Colombo didn't appear). Cosmetic; use `PageController.jumpToPage` via a tap on the dots or Places instead.
- **São Paulo night**: slight floodlight pools on the road. Cosmetic.
- **Scenes from Wikipedia photos only** (Sylhet, Chattogram and the other 10 added last,
  plus the Rijksmuseum): shapes checked, dimensions not. Better references from
  the user are welcome, especially for Sylhet and Chattogram.
- **Rights**: many modern landmarks are marked Review in `PROVENANCE.md`.
  Resolve before the public launch (P2-09), not before closed testing.
- Open-Meteo's free tier is non-commercial: switch before charging money (P2-01).

## 7. What the user must do (an AI session can't)

| When | What |
|---|---|
| Now (Phase 0) | Install the latest `hourscape-release-apk`, go through the device checklist in `phases.md` P0-1..P0-3, report bugs with screenshots. |
| P1-02 | Create an upload keystore on their own machine (command given in that task) and add it as GitHub secrets. Never paste it into chat or commit it. |
| P1-09 | Google Play developer account, app listing, testers for closed testing. |
| P2-01 / P2-02 | Weather provider commercial plan; RevenueCat + Play products. Paid decisions are theirs. |
| P2-09 | Rights checks for scenes marked Review (owner/lawyer). |

## 8. Session checklist

1. `git pull`, `git status`, `gh run list --limit 5` (is `main` green?).
2. Read `docs/phases.md`, take the **first unchecked task** in the current phase
   (or what the user asks for). Its "Done when" is the acceptance test.
3. Plan → implement → add/adjust tests → push → watch CI → screenshots for UI
   work → update docs (`phases.md` checkbox, plus any doc the task names).
4. Tell the user what changed, what was verified (CI, screenshots, renders) and
   what wasn't (anything that needs a real phone), plus the APK download command.
