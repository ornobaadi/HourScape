# HourScape — Phases and task queue

How to use this file: start each session with `docs/HANDOFF.md`, then take
the first unchecked task of the current phase. Every task has **Done when**
(the acceptance test) and, where useful, **Verify** (how an AI session proves
it without a phone). Tick the box, commit, and keep going. Tag the repo at the
end of each phase (`git tag phase-N`).

**Current phase: 3.** Phases 0–2 are closed for app code; everything that
needs the user's phone, accounts or decisions is collected in "Manual and
launch work" near the end.

Legend: 👤 needs the user (device, account, payment or decision) · 🤖 an AI
session can do it end to end · ☁️ runs on GitHub Actions.

---

## Done so far (summary)

- **Engine**: sun, moon, sky look, layer weights, catalog resolution, procedural
  skyline fallback, clouds/rain/snow/fog/lightning; four-layer `SceneView`.
- **Art pipeline**: procedural Blender kit, cloud rendering (`render.yml`),
  review sheets, `register_scene.py`; **70 landmark scenes** (every catalogue
  place) at 1440×1800, decoded at screen width.
- **Screens**: clock (time line, placard, day-bar scrubber, Back to now), Places
  (reorder, swipe-remove with undo, sky-tinted rows), search (popular places,
  ranked accent-insensitive index), place details (sun, moon, wind, 12 h
  forecast), settings (12/24 h, °C/°F, reduce motion, widget help, About),
  onboarding (home, others, pin widget), Scene Lab, tablet two-pane.
- **Time travel**: drag the sun from 24 h back to 72 h ahead with past and
  forecast weather interpolated hourly; fling, tap-to-glide, hour haptics; the
  ruler compares all places.
- **Polish**: Outfit + Manrope, landmark thumbnails in Places/search, colour cross-fades at dawn/dusk, landmark
  fade-in, parallax swipe, weather at display rate, ruler/placard cross-fade,
  page haptic.
- **Widgets**: 4×2 and 2×2 (Kotlin RemoteViews + TextClock, Dart-rendered scene
  PNG via WorkManager).
- **CI**: analyze, ~70 tests, release APK artifact; cloud screenshots (`screens.yml`).

---

## Phase 0 — Prove it on a real phone (open)

**Goal:** the art, the motion and the widget work on the user's phone.
**Exit:** P0-1..P0-3 pass; bugs found are fixed in P1-01.

- [ ] **P0-1 👤 First run of the release APK.** Uninstall any old build; install the latest `hourscape-release-apk`.
  Check: onboarding, swiping between places, dragging the sun (scene, clock and weather follow; Back to now glides home), the ruler, the details sheet, Places (reorder, remove, undo), search, settings.
  **Done when** the user reports it runs without crashes, or their bug list is captured in P1-01.
- [ ] **P0-2 👤 Widget spike.** Add the 4×2 and 2×2 widgets; leave the phone 1–2 h; open the app once.
  **Done when** the widget shows the right scene and time, and the scene refreshes after opening the app. If the image never appears, the WorkManager-isolate render failed: do P1-05.
- [ ] **P0-3 👤 Device checklist.** TalkBack (one sentence per place; every button named), font size at max (nothing cut off), "Remove animations" (no particles), airplane mode (cached weather), rotation and split-screen (no overflow), a 24 h scrub on 3 places in the Scene Lab (text readable on every sky).
  **Done when** each item is OK or logged in P1-01.
- [ ] **P0-4 👤 Five-person test.** Show 5 target users. Do they get "it's night in Dhaka" without explanation? Do they find the drag-the-sun gesture (hint under the bar)?

---

## Phase 1 — MVP to closed testing

**Goal:** a complete free app in a Play closed test.
**Exit:** crash-free ≥ 99.5 % in closed testing; ≥ 35 % of testers place a widget; no P0 bugs. Tag `phase-1-done`.

- [ ] **P1-01 🤖 Device bug-fix pass.** Fix everything reported from P0-1..P0-4.
  **Done when** each report has a commit or a written "won't fix" reason. **Verify:** CI green; `screens.yml` images for UI fixes.

- [ ] **P1-02 👤🤖 Stable release signing (in-place updates).** 🤖 part done 4 Dec 2026 (`ci.yml` "Upload key" step, `build.gradle.kts` reads `key.properties`, build number = run number, signer SHA-256 printed). **Waiting on the user's keystore secrets.**
  User, on their own machine (JDK `keytool`):
  `keytool -genkey -v -keystore hourscape-upload.jks -keyalg RSA -keysize 2048 -validity 10000 -alias upload`,
  then GitHub → Settings → Secrets → Actions: `UPLOAD_KEYSTORE_BASE64` (base64 of the file), `UPLOAD_KEYSTORE_PASSWORD`, `UPLOAD_KEY_ALIAS` (`upload`), `UPLOAD_KEY_PASSWORD`. Keep an offline backup: losing the key blocks updates.
  AI: in `ci.yml`, when the secrets exist, decode the keystore into the runner's temp dir and write `android/key.properties` (already git-ignored, as is `*.jks`); in `android/app/build.gradle.kts` use `key.properties` for a `release` signing config, falling back to debug signing when it's absent (forks, PRs). Set `versionCode` from `github.run_number`.
  **Done when** two consecutive CI APKs install over each other on the phone. **Verify:** `apksigner verify --print-certs` in CI prints the same SHA-256 for two runs.

- [ ] **P1-03 🤖 Release hardening.** Done 4 Dec 2026 except the device re-check: CI uploads `hourscape-release-aab` too, `android/app/proguard-rules.pro`, version in Settings → About via `--dart-define=APP_VERSION`. Build an AAB in CI as well (`flutter build appbundle --release`, artifact). Confirm R8 keeps the WorkManager callback and `home_widget` receivers (add `proguard-rules.pro` keeps if needed). Show the app version in Settings → About.
  **Done when** CI uploads both APK and AAB, and the release build's widget still updates (user re-checks P0-2).

- [x] **P1-04 🤖☁️ Full place catalogue (~25k).** Done 4 Dec 2026: 31,788 places (GeoNames 15k+), compact v2 format 2.05 MB (`lib/data/cities/catalog_format.dart`), old ids and names kept by `build_cities.py --merge`; tests in `catalog_test.dart`. Built locally (small Python), not in Actions. Add a workflow step that downloads GeoNames `cities15000` in Actions and runs `tools/data/build_cities.py --min-pop 15000`, then **merges** the 20 hand-added places and keeps the existing 70 ids stable (scenes are keyed by id). Check the ids scenes claim still exist. Commit the generated `cities.json` (budget ≤ 3 MB).
  **Done when** search finds small towns, all 70 scenes still resolve, and search stays < 100 ms (the index already parses off the UI thread). **Verify:** a unit test that every `scenes.json` city id exists in the catalogue, plus a size check.

- [ ] **P1-05 🤖 Widget render fallback (only if P0-2 fails).** If `renderScenePng` can't run in the background isolate on the user's phone, compose the widget image from the blended pre-rendered layer plus a flat sky colour (architecture.md §7).
  **Done when** the widget shows a scene on the user's phone after 1 h.

- [x] **P1-06 🤖 Accessibility gaps.** (Done 4 Dec 2026: placard uses `explicitChildNodes`; test in `screens_test.dart`.) Make the day-bar scrubber reachable by TalkBack: move it out of the placard's `excludeSemantics` while keeping the placard's one-sentence label.
  **Done when** a widget test finds a slider semantics node with increase/decrease actions on the clock screen.

- [x] **P1-07 🤖☁️ Six archetype scenes** Done 4 Dec 2026: `tools/blender/cities/arch_*.py`, rules in `CITY['match']` (supports `anyOf`), test `archetype_test.dart` (20 places; every catalogue place gets a scene). Old-town fountain fix waits for the next render. for places without a landmark once the catalogue grows: tropical megacity, temperate old town, desert city, coastal city, mountain town, Nordic town. Model with the kit, render, review, register under `archetypes` in `scenes.json` with `match` rules (climate, country, population). None may imitate a real city.
  **Done when** `SceneCatalog.resolve` picks a sensible archetype for 20 sample places (unit test) and the procedural skyline only appears when nothing matches.

- [x] **P1-08 👤🤖 App size decision.** Decided 4 Dec 2026: bundle 10 landmarks (Dhaka, Sylhet, Chattogram, Kolkata, London, New York, Paris, Dubai, Tokyo, Toronto) + the 6 archetypes; the other 60 download on demand from `raw.githubusercontent.com` (jsDelivr mirror), pinned to a `scenes-vN` tag (now `scenes-v2`). Offline: the matching archetype stands in. 70 bundled scenes ≈ 30 MB; the PRD wants an AAB under 25 MB. Options: (a) bundle ~10 popular scenes and fetch the rest (pulls P2-06 forward), (b) a Play Asset Delivery install-time pack, (c) accept the size for closed testing. Present measured AAB sizes from CI; the user decides.
  **Done when** the decision is written in architecture.md §5 and implemented or scheduled.

- [ ] **P1-09 👤🤖 App icon, splash, store assets.** Round 2 of concepts shown 4 Dec 2026 (review artifact); the user narrowed to Diorama, Lit window, Many skies and will pick the final later. **Icon in use (4 Dec 2026):** "Skybridge H": a small whole building (two towers joined by a skybridge) on its plaza, the sun in the sky at the top right, on a real clear-day sky (replaced the Clock island the same day), drawn by `tools/icon/make_icon.py` (adaptive + monochrome + legacy + `docs/store/icon-512.png`); splash on Android 12+ and earlier uses it. Listing drafts in `docs/store/listing.md`; store screenshots (1080x1920) from `screens.yml` as `store_*.png`. Left: the user's final icon decision and seeing it in the launcher. Adaptive icon (foreground + background) derived from a scene; store screenshots from `screens.yml` (add store-sized scenarios); short and full description drafts in `docs/store/`.
  **Done when** the icon shows in the launcher on the user's phone and the listing assets exist.

- [x] **P1-12 🤖☁️ Bangladesh landmarks.** Done 4 Dec 2026: Sixty Dome Mosque (Khulna/Bagerhat), Barishal launch terminal, Cox's Bazar beach, Srimangal tea gardens, Tajhat Palace (Rangpur), Shashi Lodge (Mymensingh), Shalban Vihara (Cumilla), Varendra Research Museum courtyard (Rajshahi; facade unverified). Remote, `scenes-v2`. Khulna, Rajshahi, Cox's Bazar, Srimangal, Barishal, Rangpur, Mymensingh, Cumilla. Real landmark per place (reference photos first; see City production cadence). Register remote (default) and push a new `scenes-vN` tag.
- [x] **P1-13 🤖☁️ Popular cities still generic.** Done 4 Dec 2026 with ten iconic ones: Canton Tower, Notre-Dame Saigon, Charminar, Taipei 101, One Pillar Pagoda, Cathedral of Lima, Azadi Tower, Xi'an Bell Tower, Yellow Crane Tower, Citadel of Qaitbay. Next candidates: Chongqing, Chengdu, Shenzhen, Kinshasa, Bogotá, Baghdad. Ho Chi Minh City, Chennai, Guangzhou, Houston, Lima, Kinshasa, Jeddah, Hyderabad, Ahmedabad, Philadelphia (pick by population among places without a landmark).

- [ ] **P1-10 👤 Play Console closed testing.** Developer account, app entry, data-safety form ("No data collected"), content rating, internal → closed test (check the current tester-count and days rule for new personal accounts), upload the AAB from P1-03.
  **Done when** testers can install from Play.

- [ ] **P1-11 🤖 Performance check.** 🤖 part done 4 Dec 2026: `gh workflow run ci.yml -f profile=true` uploads `hourscape-profile-apk`; waiting on the user's smoothness report. A `profile` APK on demand (workflow_dispatch input to `ci.yml`) so the user can capture a DevTools trace if anything stutters. Budget: < 4 ms raster per frame on the clock page while raining; 60 fps while dragging through time.
  **Done when** the user confirms smooth dragging and swiping, or a trace leads to a fix.

---

## Phase 2 — Pro and public launch

**Goal:** live on Play with Pro. **Closed 4 Dec 2026** for app code: the items below are done; everything that needs the user's accounts, payments or decisions moved to "Manual and launch work" at the end of this file.
**Exit:** live on Play; Pro conversion measured; rating ≥ 4.5 from the first 100 reviews. Tag `phase-2`.

- [x] **P2-04 🤖 Per-widget city.** Done 4 Dec 2026 (free for now; Pro gate comes with P2-03): `WidgetPlacePage` via home_widget's configure flow, `widget_plan.dart` + `test/widget_plan_test.dart`. Not yet run on a device: 👤 add a 4×2 (11 and older: picker opens; 12+: long-press → Reconfigure). Configuration activity per `appWidgetId`; a PNG per widget; `WidgetSync` renders each.
- [x] **P2-05 🤖 Large multi-city widget** Done 4 Dec 2026: `CityWidgetLargeProvider`, the first four places as bands (`SceneLayout.band`, checked in `test/widget_layout_test.dart`). Not yet run on a device. (4×4): 3–4 places with mini scenes and TextClocks.
- [x] **P2-07 🤖 Good time to call (PRD F6).** Done 4 Dec 2026: `core/time/call_window.dart` (everyone awake 08:00–22:00 local) + `test/call_window_test.dart`; mint spans on the ruler and a call line under it. Overlapping waking/working hours on the ruler and a one-line suggestion; pure-Dart overlap maths with unit tests.

---

## Phase 3 — Growth

- [ ] **P3-01 City drops**: 2–4 cities a month via the CDN, an in-app "new city" note, users vote for the next. Left (4 Dec 2026): the in-app "new scenes" note on Places (plan: `seen_scenes` in prefs, a banner listing new landmarks with Add buttons); voting needs a server, so it moves to manual work.
- [x] **P3-02 Live wallpaper**: Kotlin `WallpaperService` with the pre-rendered layers and a code-drawn sky. Done 4 Dec 2026: `SceneWallpaperService.kt` draws a portrait PNG that WidgetSync renders with the same SceneRenderer (lock-clock and dock room reserved) every ~30 min while it is the wallpaper; Settings → Live wallpaper picks the place and opens Android's preview. Not yet run on a device.
- [x] **P3-03 Holiday decorations** per city (Pohela Boishakh, Eid, Diwali, Christmas, Lunar New Year). Done 4 Dec 2026: `core/calendar/festivals.dart` (dates tabled to 2032) + `test/festivals_test.dart`; `engine/festival_painter.dart` draws a string of lights, flags or lanterns across the app scene and fireworks after dark (also on widgets); greeting on the placard; Scene Lab preview chips. New Year added.
- [x] **P3-04 Calendar view** with two time zones (read-only device calendar). Done 4 Dec 2026 as the day planner (place details → Plan a day): your hours next to the place's, both-awake hours in mint, calendar events read through `hourscape/calendar` in `MainActivity.kt` (READ_CALENDAR asked on a tap). `core/time/day_plan.dart` + `test/day_plan_test.dart`. Not yet run on a device.
- [x] **P3-06 Alarms in a place's time** (check Play's exact-alarm policy). Done 4 Dec 2026 as reminders (notifications, not ringing alarms): `data/reminders/reminder_service.dart` (flutter_local_notifications, zoned to the place, daily repeats follow its DST), `nextWallTime` + `test/reminder_test.dart`, Settings → Reminders and "Remind me" in place details. Exact only when the user has allowed Alarms & reminders (SCHEDULE_EXACT_ALARM, never requested unasked), else inexact. Not yet run on a device.

## Phase 4 — Later

- [ ] **P4-01 iOS**: WidgetKit extension reading the same PNG from an App Group; BGTaskScheduler instead of WorkManager.
- [ ] **P4-02 3D mode (Pro)**: live rendering of the same meshes (glTF export from the kit).
- [ ] **P4-03 "Your hometown"**: a user-customised archetype.

---

## Manual and launch work (moved here 4 Dec 2026)

The user asked to finish the app first and do the hands-on work after. Open
items from Phases 0 and 1 stay in their sections above (device tests P0-1..4,
P1-01 bug pass, P1-02 signing keys, P1-03/P1-05 device re-checks, P1-09 final
icon, P1-10 Play Console, P1-11 smoothness report). Moved from Phase 2:

- [ ] **P2-01 👤🤖 Weather licence.** Open-Meteo commercial plan (key in `OpenMeteoClient`) or another provider behind `WeatherRepository`; must keep hourly past and forecast for time travel.
- [ ] **P2-02 👤🤖 Pro with RevenueCat.** `purchases_flutter`; yearly ($7.99) and lifetime ($14.99) with localised BDT prices; entitlement `pro`; restore. The user creates the Play products and the RevenueCat project and supplies the public SDK key (never commit secret keys).
- [ ] **P2-03 🤖 Free limits and paywall.** Free: 4 saved places (PRD open question: 4 or 6, 👤 decides). Paywall per design.md §6. Gates: 5th place, per-widget city, large widget, full forecast.
- [ ] **P2-06 🤖☁️ CDN scene delivery.** Cloudflare R2 (👤 account) or Firebase Storage; upload layers from a workflow; remote `scenes.json` with ETag; `SceneAssets._remoteBytes` is already stubbed; versioned paths (`dhaka@2`); keep 5–10 scenes bundled.
- [ ] **P2-08 🤖 Crash reporting + minimal analytics.** Sentry or Crashlytics with PII scrubbing; events: widget added, place added, paywall viewed/converted. 👤 updates the data-safety form.
- [ ] **P2-09 👤 Rights review** of every scene marked Review in `tools/blender/PROVENANCE.md`; replace any that fail with an archetype.
- [ ] **P2-10 🤖 Bangla localisation** (if 👤 confirms): `flutter_localizations`, ARB files, Bangla digits option.
- [ ] **P2-11 👤🤖 Launch.** Production release, listing, a short day-to-night scrub video, posts in BD tech groups and r/androidapps.
- [ ] **P3-05 👤🤖 Wear OS** tile and complication (moved from Phase 3: needs a watch to verify).

---

## City production cadence

| Step | Task |
|---|---|
| 1 | Reference photo(s) → contact sheet; note in the docstring what was checked |
| 2 | Write `cities/<id>.py`, `dryrun.py`, render in the cloud |
| 3 | Review day/night mosaics and full-size crops; fix; re-render |
| 4 | `register_scene.py`, a PROVENANCE row, push, CI green |

Earlier versions of this plan are in `git log -p docs/phases.md`. Key decisions
so far: Riverpod without codegen; pre-rendered 4-key layers + code-drawn sky;
TextClock in widgets; scenes rendered at 1440×1800 on GitHub Actions; fonts
chosen from mock-ups over real scenes.
