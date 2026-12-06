# HourScape — Architecture

## 1. Overview

```mermaid
flowchart LR
  subgraph Pipeline["Art pipeline (offline)"]
    B[Blender + iso_kit.py<br/>cities/*.py] -->|4 WebP layers| A[assets/scenes/&lt;id&gt;/]
    A --> CDN[(CDN: R2 / Firebase Storage)]
  end
  subgraph App["Flutter app"]
    CAT[SceneCatalog<br/>scenes.json] --> RES{resolve city}
    RES -->|own / national landmark| IMG[SceneAssets<br/>decode + cache]
    RES -->|none| PROC[Procedural skyline]
    SOL[solar.dart + moon.dart] --> FR[computeFrame]
    WX[WeatherRepository<br/>Open-Meteo] --> FR
    FR --> RND[SceneRenderer<br/>dart:ui Canvas]
    IMG --> RND
    PROC --> RND
    RND --> VIEW[SceneView<br/>CustomPainter]
    RND --> PNG[renderScenePng]
  end
  CDN -.download.-> IMG
  subgraph Android["Android widget"]
    WM[WorkManager<br/>every 30 min] --> PNG
    PNG --> HW[home_widget prefs]
    HW --> KT[CityWidgetProvider.kt<br/>RemoteViews + TextClock]
  end
```

**Main idea:** one pure function, `computeFrame(time, place, weather) → SceneFrame`, and one painter, `SceneRenderer.paint(canvas, frame)`. Both are used in three places: the live app view, the off-screen widget render, and tests. The Blender pipeline uses the **same** sun maths and sky colours, so the baked art and the code-drawn sky always match.

## 2. Tech stack

| Concern | Choice | Why |
|---|---|---|
| UI | Flutter (Dart ≥ 3.8), Material 3 | Custom-drawn UI; your existing skills; iOS later |
| State | Riverpod (no codegen) | Simple providers; easy to override in tests |
| Time zones | `timezone` (IANA DB, `latest_10y`) | Correct DST for any city, offline |
| Sun and moon | Own code (`lib/core/solar`) | No API needed; identical to the Blender pipeline |
| Weather | Open-Meteo through `WeatherRepository` | Free to prototype; swappable behind one interface |
| Storage | `shared_preferences` now → Drift (SQLite) when needed | Saved cities and weather cache are tiny |
| Scene art | Blender 4.2+ (Cycles) + Python kit | Consistent, scriptable, scales to hundreds of cities |
| Widgets | `home_widget` + RemoteViews (Kotlin) + TextClock | Time ticks natively; image rendered in Dart |
| Background | `workmanager` (periodic, 30 min) | Uses Android's own job scheduling; respects Doze |
| Payments | RevenueCat (`purchases_flutter`), Phase 2 | Handles Play Billing, receipts and paywall testing |
| Crash reporting | Firebase Crashlytics or Sentry, Phase 2 | |
| CDN | Cloudflare R2 (no egress fees) or Firebase Storage | Static WebP + JSON |

**Why not native Kotlin?** The parts that must be native (the widget provider, the live wallpaper service) are small and are native in either case. Everything else is custom drawing, where Flutter is strongest.

## 3. Repository layout

```
lib/
  main.dart                    init timezones, WorkManager, ProviderScope
  app.dart                     MaterialApp
  providers.dart               all Riverpod providers
  core/
    solar/solar.dart           sun position + sunrise/noon/sunset      (pure Dart)
    solar/moon.dart            moon phase                              (pure Dart)
    time/time_format.dart      "5h ahead", "UTC+5:45"                  (pure Dart)
    time/city_time.dart        TZDateTime helpers
  theme/app_theme.dart         design tokens (colours, spacing, radius, fonts) + ThemeData
  data/
    models/city.dart, weather.dart                                     (pure Dart)
    cities/city_repository.dart   catalogue + saved list
    weather/open_meteo_client.dart, weather_repository.dart
  engine/
    scene_look.dart            sky colours by sun elevation             (pure Dart)
    scene_frame.dart           SceneFrame + layer weights               (pure Dart)
    scene_catalog.dart         scenes.json, city → scene resolution     (pure Dart)
    scene_renderer.dart        dart:ui painter + off-screen PNG
    scene_assets.dart          load and decode layers (bundle or CDN)
    scene_view.dart            animated CustomPaint widget
  features/
    clock/  cities/  lab/
  widgets_sync/widget_sync.dart   background task → widget image + data
assets/
  catalog/cities.json, scenes.json
  scenes/<id>/{dawn,day,dusk,night}.webp
platform/android/              widget provider + layouts (installed by bootstrap)
tools/
  blender/                     art pipeline (iso_kit.py, render_city.py, cities/)
  data/build_cities.py         GeoNames → cities.json
test/engine_test.dart          pure engine (solar, moon, look, weights, catalog)
test/ui_logic_test.dart        clock text, TalkBack sentence, contrast sweep, lightning limits
test/screens_test.dart         widget tests: clock, places, search, two-pane (helpers.dart: fakes)
```

**Rule:** files marked *pure Dart* must not import Flutter. That keeps them fast to test and lets them run in a background isolate or on a server (for example, to pre-render share images).

## 4. Scene engine

### 4.1 Frame computation (`scene_frame.dart`)
```
inputs:  utc instant, lat, lon, WeatherFx
  sun   = solarPosition(utc, lat, lon)        // elevation, azimuth
  moon  = moonPhase(utc)
  look  = lookFor(sun.el, isMorning, overcast) // sky colours, night factor
  weights = lightWeights(sun.el, isMorning)    // {night, dawn|dusk, day} → sums to 1
```
`sceneFrameProvider` recomputes once a minute per city (or when the Scene Lab changes), so `SceneView` repaints only on the minute or while animating.

### 4.2 Layers (`scene_renderer.dart`), back to front
1. Sky gradient (top colour → bottom colour at 72% height)
2. Stars (seeded, twinkling; visible when night > 0.5, hidden by cloud)
3. Moon with phase shadow
4. Clouds (count and opacity from cloud cover; drift with time)
5. **Landmark:** the strongest-weighted layer drawn opaque, the next on top at its weight, all through an overcast colour filter. **If no art exists**, a procedural 2.5D skyline seeded by city ID is drawn instead.
6. Fog gradient
7. Rain streaks and snowflakes. Positions are a function of `(index, t)`, so there's no simulation state and the same code renders static widget images.
8. Lightning flash

Two layouts: `portrait` (art fitted to width, bottom-aligned, capped by `heightFraction`) and `widget` (art fitted to height, right-aligned).

### 4.3 Performance budget
- Clock page: under 4 ms per frame on a mid-range device (4 WebP draws + ≤ 360 particles).
- Ticker at the display rate, and only while weather moves (rain, snow, clouds, thunder); a still scene costs no frames.
- Layers are 1440×1800 WebP, decoded at screen width (`SceneAssets`, `decodeImage(maxWidth:)`, about 7 MB RGBA per layer on a 1080 px phone). Normally only the 1–2 layers the frame blends are decoded; while time-travelling all four are kept so dragging through dawn and dusk never waits. The LRU cache holds 10 layers.
- **Layer split (done):** `SceneView` paints four layers, each behind its own `RepaintBoundary`: back (sky, stars, moon) and front (landmark, fog) repaint once a minute; clouds and weather repaint on the ticker. `SceneRenderer.paint` still draws all four in order for widget images and tests. Drawing is clipped to the scene's bounds.

## 5. Asset pipeline and delivery

1. **Author** `tools/blender/cities/<id>.py` (landmark only; the kit supplies everything else).
2. **Render** in the cloud (`render.yml`) `--asset-keys` → `dawn|day|dusk|night.webp` (transparent, 1440×1800, ≤ 450 KB each).
3. **Register** in `scenes.json`:
```json
{
  "version": 3,
  "root": "https://cdn.example.com/scenes",
  "landmarks": [
    {"id": "dhaka", "title": "Central Shaheed Minar", "path": "dhaka",
     "cities": ["dhaka-bd"], "heightFraction": 0.7,
     "files": {"night": "night.webp", "dawn": "dawn.webp", "day": "day.webp", "dusk": "dusk.webp"}}
  ],
  "archetypes": [
    {"id": "tropical_megacity", "path": "_archetypes/tropical_megacity",
     "match": {"climate": ["tropical", "subtropical"], "minPopulation": 3000000},
     "files": {"night": "night.webp", "dawn": "dawn.webp", "day": "day.webp", "dusk": "dusk.webp"}}
  ]
}
```
4. **Deliver:** bundle 3–5 popular scenes in the app; put everything else on the CDN. On launch, fetch the remote `scenes.json` (ETag/If-None-Match). If its `version` is newer than the bundled one, use it. Layers download the first time a city is viewed and are cached in app support storage (`SceneAssets._remoteBytes`).
5. **Resolution order:** the place's own landmark → its country's national scene (`nationalOf`, usually the capital's monument) → procedural skyline. Every country has a national scene, so archetypes are never resolved: the highest-scoring one (climate +2, country +4, population +1) only stands in while a remote landmark downloads or the phone is offline.

**Versioning:** a changed scene gets a new path (`dhaka@2`), so caches never serve stale art.

## 6. Data

| Data | Source | Storage | Refresh |
|---|---|---|---|
| City catalogue | GeoNames `cities15000` → `build_cities.py` | bundled JSON (later SQLite + FTS) | each app release |
| Saved cities | user | SharedPreferences (`saved_city_ids`) | on change |
| Weather | Open-Meteo `/v1/forecast?current=…&hourly=…&past_days=1&forecast_days=4` | SharedPreferences `wx_<cityId>` | cache-first, 30 min; stale value shown offline |
| Time-zone rules | `timezone` package (IANA) | bundled | update the package when IANA ships rule changes |
| Sun and moon | computed | — | every minute |

**Weather licence:** Open-Meteo's free API is non-commercial. Before Pro launches, buy their commercial plan or swap `OpenMeteoClient` for another provider; nothing else changes. Show the provider credit in About.

## 7. Home-screen widget

```
App open / resume / places changed ─┐
WorkManager 30 min ─────────────────┴─► WidgetSync.updateAll()   (Dart; background isolate is OK)
   ├─ HomeWidget.getInstalledWidgets() + widget_choice_<id> → planWidgets()   (widget_plan.dart, pure)
   ├─ per place it needs: weather (cache-first), computeFrame(now)
   │     └─ renderScenePng: 4×2 widget 840×480 · 2×2 square 420×420 · 4×4 band 840×210
   ├─ saveWidgetData: w_<place>_{scene,scene_small,band,name,tz,subtitle,temp,spoken,light,band_light}
   │                  wc_<widgetId>, default_city, large_cities
   └─ updateWidget: CityWidgetProvider, CityWidgetSmallProvider, CityWidgetLargeProvider
*.kt ─► RemoteViews: ImageView(bitmap) + TextClock(setTimeZone(tz)) per place
```
- **TextClock** shows the time, so the minute is never wrong even if Android delays our job.
- **Known limits:** WorkManager's minimum interval is 15 min, and OEM battery savers may delay it further. The scene can lag but the time can't. `WidgetHelpPage` has OEM-specific battery settings.
- **Three sizes:** 4×2 (`SceneLayout.widget`) and 2×2 (`SceneLayout.square`) show one place each and share one Kotlin render function; the 4×4 `CityWidgetLargeProvider` (P2-05) shows the first four saved places as bands (`SceneLayout.band`). Sources live in `platform/android/`; `python scripts/install_widget.py` copies them into `android/` (replacing `PACKAGE_NAME` in Kotlin and XML) and patches the manifest.
- **Per-widget place (P2-04):** the 4×2 and 2×2 provider infos name `MainActivity` as their `configure` activity (optional and reconfigurable on Android 12+). home_widget reports the CONFIGURE launch; `main()` reads it and the app opens `WidgetPlacePage`, which saves `widget_choice_<id>`, runs `updateAll()` and calls `finishHomeWidgetConfigure()`. A choice that is no longer saved falls back to the first place.
- **Phase 1 spike:** confirm that `renderScenePng` works in the WorkManager isolate on Pixel, Samsung and Xiaomi. If it doesn't, fall back to copying the right pre-rendered layer and setting a background colour.

## 8. State (Riverpod)

| Provider | Type | Notes |
|---|---|---|
| `secondProvider` | Stream | clock digits |
| `minuteProvider` | Stream (distinct) | drives frames |
| `weatherTickProvider` | Stream (10 min) | drives weather refresh |
| `savedCitiesProvider` | AsyncNotifier | add / remove / reorder → prefs |
| `weatherProvider(city)` | FutureProvider.family | cache-first repo; current + hourly from 1 day back to 3 days ahead |
| `sceneImagesProvider(city)` | FutureProvider.family | catalog resolve + decode |
| `sceneFrameProvider(city)` | Provider.family | pure `computeFrame` |
| `sceneLabProvider` | Notifier | debug time offset + forced weather |
| `settingsProvider` | Notifier | clock format, °C/°F, reduce motion, onboarded; seeded by `initialSettingsProvider` in `main()` |
| `timeTravelProvider` | Notifier | ruler open/closed + offset, 24 h back to 72 h ahead (15-min steps from the ruler, minute steps from the day-bar drag) |
| `weatherMomentProvider(city)` | Provider.family | weather at the shown moment: live now, else interpolated from the hourly past/forecast (`WeatherNow.at`) |
| `timeOffsetProvider` | Provider | ruler + lab offset; every frame and clock adds it |
| `sunEventsProvider((city, midnight))` | Provider.family | sunrise/noon/sunset, once per place per day |
| `daylightBandsProvider(city)` | Provider.family | ruler bands over the −24 h…+72 h window |

## 9. Errors and offline behaviour

- Every network call has a cached or neutral fallback. The scene never waits on the network: it draws with `WeatherFx.none` and then updates.
- Missing art falls back to the procedural skyline. A failed CDN download is retried on the next view and doesn't crash.
- Background task failures are logged and ignored, because the next run retries.

## 10. Testing

| Level | What | Tool |
|---|---|---|
| Unit | solar, moon, look, weights, catalog resolution, formatting, weather interpolation, time travel | `flutter test` (~70 tests in all, run in CI) |
| Golden | renderer at fixed frames (Dhaka × 4 times × 3 weathers) | `matchesGoldenFile` |
| Widget | clock layout, 12/24 h, RTL, text scale | `flutter_test` |
| Screenshots | phone-sized images of the real app (real fonts and scene layers) | `screens.yml` → artifact `app-screens` (review, not compared) |
| Device | widget refresh on Pixel, Samsung, Xiaomi; Doze; low memory | manual checklist each release |
| Art | every scene scrubbed 24 h × all weathers in the Scene Lab | manual, per city |

**CI** (`.github/workflows/ci.yml`, GitHub Actions): `flutter analyze` → `flutter test --exclude-tags golden` → `flutter build apk --release --target-platform android-arm64` (uploaded as a downloadable artifact). Golden images are generated on Windows; run `flutter test --tags golden` locally. **Render** (`.github/workflows/render.yml`, manual): `gh workflow run render.yml -f cities=paris,london` renders each city's four layers with `bpy` 4.x (Cycles CPU, one parallel job per city) and uploads them with a review contact sheet; `tools/blender/register_scene.py` installs them (see `tools/blender/README.md`). Bundled art is ~430 KB per city at 1440×1800 (~30 MB for 70 cities), decoded at screen width; Phase 2's CDN delivery can move most of it out of the APK. Later: release `appbundle` with signing.

## 11. Privacy and security

No account, no PII, no location permission by default. Weather requests send only city coordinates. Crash reports have PII scrubbing turned on. Play data-safety form: "No data collected", or "Crash logs" once crash reporting is added.

## 12. iOS later

The engine, data and UI are shared. Needed: a WidgetKit extension in Swift (it can display the same PNG written to an App Group container), `HomeWidget.setAppGroupId`, and BGTaskScheduler in place of WorkManager.

## 13. Decision log

| # | Decision | Alternatives rejected |
|---|---|---|
| 1 | Pre-rendered 4-key layers + code-drawn sky | Real-time 3D in app (heavy, not usable in widgets); AI generation at runtime (cost, inconsistency) |
| 2 | Procedural Blender kit, one file per city | Hand-modelled .blend per city (drifts in style) |
| 3 | Same solar and look constants in Dart and Python | Baking the sky into art (can't follow weather) |
| 4 | TextClock in widget | Updating the widget every minute (battery, OEM throttling) |
| 5 | Riverpod without codegen | Bloc (more boilerplate); codegen (slower iteration early) |
