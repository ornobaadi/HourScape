# HourScape — Phases

Estimates assume one developer working part-time-plus (~25 h/week). ✅ = already in this starter.

## Phase 0 — Foundation and art proof (weeks 1–2)

**Goal:** answer "does the art look great at every time of day and in every weather, on a real phone?"

- [x] ✅ Engine core: sun, moon, sky look, layer weights, catalog resolution (13 passing tests)
- [x] ✅ Scene renderer: sky, stars, moon, clouds, landmark crossfade, procedural fallback, rain, snow, fog, lightning
- [x] ✅ Blender kit + Dhaka scene + 4 rendered app layers
- [x] ✅ Clock page, cities list and search, Scene Lab, first widget (code written, not yet run on a device)
- [x] ✅ Flutter project generated as `com.ornobaadi.hourscape`; `flutter analyze` clean, tests pass
- [x] ✅ Design canvas for the main screens (new clock layout, places, search, widgets, tablet)
- [x] ✅ Project rules distilled from the installed skills (design.md §10)
- [ ] First run on a real phone (`flutter run`), fix whatever comes up
- [x] ✅ Fonts: Newsreader (clock, names, titles) + Inter (text), Google Fonts, bundled in `assets/fonts` (OFL)
- [x] ✅ Foundation: theme tokens, edge-to-edge + system bars, predictive back, night launch screen, reduce motion, softer lightning, decode only the blended layers (code done; check on device)
- [x] ✅ New clock screen (design.md §6), with TalkBack sentence, per-region text colour + scrim, 200% text support (code done; check on device)
- [x] ✅ Places and Search restyled, with empty state, undo and TalkBack actions (code done; check on device)
- [x] ✅ Tablet / unfolded two-pane layout (≥ 600 dp) (code done; check on device)
- [x] ✅ Widget tests for clock, places, search and two-pane; contrast sweep over every sky (35 tests)
- [ ] Widget spike: does `renderScenePng` run in the WorkManager isolate on your phone (then Samsung / Xiaomi)?
- [ ] Device checklist: TalkBack, max font size, remove animations, airplane mode, rotation, split-screen
- [ ] Show 5 target users the Scene Lab on your phone. Do they get "it's night in Dhaka" without explanation?
- Moved to Phase 1: model London and New York with the kit.

**Exit criteria:** Dhaka looks right across 24 h × 6 weathers on a real phone; widget shows the scene and the correct time; animation steady at 30 fps; the design.md §10 checklist passes.

## Phase 1 — MVP (weeks 3–7)

**Goal:** a complete free app in closed testing.

- [x] ✅ **Time ruler** (design.md §6): drag from 24 h back to 72 h ahead in 15-min steps with haptics, day/night bands for up to 5 places, live scene updates, TalkBack slider (code done; check on device)
- [x] ✅ Fast search: ranked, accent-insensitive in-memory index; large catalogue parsed off the UI thread
- [ ] Full catalogue: run `tools/data/fetch_geonames.py` then `build_cities.py --min-pop 15000 --out assets/catalog/cities.json` (needs a download; ~25k places)
- [x] ✅ Place details sheet: sunrise, sunset, daylight, solar noon, moon, wind, next 12 h weather (code done; check on device)
- [x] ✅ London and New York first (moved from Phase 0) to prove the style holds across very different architecture
- [x] ✅ **Bespoke cities** (PRD F7): 70 landmark scenes (every catalogue place) at 1440×1800, rendered in the cloud (`render.yml`), every day and night layer reviewed (contact sheets and mosaics); proportions checked against sources for 7, shapes and colours against photos for 17, the rest from memory; rights review pending for the scenes flagged in `tools/blender/PROVENANCE.md`
- [x] ✅ Sylhet (Ali Amjad's Clock, Keane Bridge) and Chattogram (Court Building, port) scenes, from Wikipedia photos; better references welcome
- [ ] **6 archetypes** (tropical megacity, temperate old town, desert, coastal, mountain, Nordic)
- [x] ✅ Widgets: small 2×2 + medium 4×2; refresh on app open; battery-settings help screen; TalkBack description (code done; check on device)
- [x] ✅ Settings: 12/24 h override, °C/°F, reduce motion, About (GeoNames, Open-Meteo, fonts, licences) (code done; check on device)
- [x] ✅ Onboarding: pick home + others, then offer the widget (`HomeWidget.requestPinWidget`) (code done; check on device)
- [x] ✅ Scene Lab: long-press a place name (all builds); also in Settings → Developer in debug builds
- [x] ✅ Performance: four-layer scene (static sky and landmark, animated clouds and weather), LRU layer cache, clipped drawing
- [x] ✅ Golden tests for the renderer (portrait × 4 times × 4 weathers; 4×2 and 2×2 widget layouts)
- [x] ✅ CI (GitHub Actions): analyze, test, and a downloadable release APK built in the cloud
- [ ] App icon, Play listing assets (use Scene Lab screenshots)
- [ ] Play Console: internal → closed testing (new personal developer accounts must run a closed test with a minimum number of testers before production — check the current rule)

**Exit criteria:** crash-free ≥ 99.5% in closed testing; ≥ 35% of testers place a widget; no P0 bugs.

## Phase 2 — Pro and public launch (weeks 8–11)

- [ ] Move to a commercial weather plan or another provider (licence!)
- [ ] RevenueCat + paywall; free limit of 4 cities; yearly and lifetime products
- [ ] Per-widget city configuration; large multi-city widget
- [ ] "Good time to call" (PRD F6)
- [ ] CDN delivery: remote `scenes.json` + on-demand layer download (already stubbed in `SceneAssets`)
- [ ] Crashlytics or Sentry, plus minimal privacy-friendly analytics (widget added, city added, paywall viewed/converted)
- [ ] Bangla localisation (if confirmed in the PRD open questions)
- [ ] Production launch: Play listing, short demo video of a day-to-night scrub, posts in BD tech groups and r/androidapps

**Exit criteria:** live on Play; Pro conversion measured; rating ≥ 4.5 from the first 100 reviews.

## Phase 3 — Growth (weeks 12–20)

- [ ] Monthly **city drops** (2–4 cities), announced in-app and on social media; users vote for the next cities
- [ ] Live wallpaper (Kotlin `WallpaperService` showing pre-rendered frames, or a Flutter engine if performance allows)
- [ ] Holiday decorations per city (Pohela Boishakh, Eid, Diwali, Christmas, Lunar New Year)
- [ ] Calendar view with two time zones (read-only device calendar)
- [ ] Wear OS tile and complication
- [ ] Alarms in a city's time zone (check Play's exact-alarm policy)

## Phase 4 — Later

- [ ] iOS (WidgetKit extension; same engine)
- [ ] 3D mode (Pro): live rendering of the same low-poly meshes
- [ ] Experiment: AI-assisted "your hometown" archetype customisation
- [ ] Tablet and foldable layouts

## City production cadence (from Phase 1)

| Day | Task |
|---|---|
| 1 | Reference photos, block out the landmark in `cities/<id>.py` |
| 2 | Details, local props, `--times` previews, render `--asset-keys` |
| 2 | Scene Lab check (24 h × weathers), register in `scenes.json`, upload to CDN |

Track the queue in a simple sheet: city, status, landmark, rights check, release.
