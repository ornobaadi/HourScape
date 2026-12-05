# HourScape — Design

![App mockup: Dhaka at dawn, noon, dusk, night](images/app_mockup.png)

*The real Dhaka layers from `assets/scenes/dhaka/`, composited over code-drawn skies the way the app does it.*

## 1. Principles

1. **The scene is the interface.** Time is the only large text. Everything else is quiet.
2. **Real light.** The sun, moon, stars and weather come from real data, never decoration. If the scene says night, it is night there.
3. **One glance.** Day or night, wet or dry, ahead or behind should all read in under a second.
4. **Calm motion.** Ambient movement only (drifting clouds, rain, twinkling stars). Nothing ever asks for attention.
5. **Consistent art.** Every city looks like part of the same set. Consistency matters more than detail.

## 2. Art style guide (landmark scenes)

Everything below is enforced in code by `tools/blender/iso_kit.py`.

| Rule | Value |
|---|---|
| Projection | Orthographic, camera direction `(0.62, -1, 0.78)` (about 32° yaw, 33° down) |
| Tile | 52 × 52 m diorama, 3 m soil edge, grass top |
| Hero landmark | Centred, facing the camera, roughly 1.2× taller than the tallest building around it, with 1.2–1.5× artistic scale-up allowed |
| Geometry | Low-poly, flat shading, no textures. Detail comes from shape (bars, steps, cornices). |
| Materials | Flat colours from the palette. Roughness 0.6–0.9. No reflections except water. |
| Windows | Procedural grid (1.7 m pitch, 3 m floors). About 40% light up at night. |
| Night | Floodlights on the landmark, 4 street lamps, warm window glow |
| Local details | 1–3 per city, for example Dhaka's rickshaws and rooftop water tanks, London's red buses and chimney pots |
| Output | 1440×1800 WebP with transparency (2x; the app decodes at screen width), 4 keys (dawn, day, dusk, night), ≤ 400 KB each |
| Forbidden | Logos, trademarks, readable brand signage, people's faces, flags as the main subject |

**Shared palette** (sRGB): marble `#F2EFE8` · stone `#E2DCD0` · plaza `#CFC3AE` · grass `#6FA857` · soil `#8A5A3C` · road `#4A4C55` · iron `#1E2024` · walls `#EFE9DE #E8D7B8 #EBC0B5 #A9D3CC #F1DFA0 #C9D3E0 #E5E1D6 #D9B79A` · leaves `#3F8A4A #4E9A50 #2F7A45 #5BA65A` · window glow `#FFC878`.

A city may add **one** signature colour, such as Dhaka's Minar red `#C4161C`.

**New-city checklist**
- [ ] 3+ reference photos from different angles; proportions checked
- [ ] Recognisable as a silhouette alone (test: fill it black)
- [ ] Readable at 120 px wide (widget size)
- [ ] All 4 keys rendered; night has floodlights and lit windows
- [ ] Scrubbed through 24 h and every weather in the Scene Lab
- [ ] Rights check on the landmark (see PRD risks)

## 3. Sky, light and weather

The sky is drawn by code (`lib/engine/scene_renderer.dart`), never baked into the art.

| Sun elevation | Sky top → bottom | Landmark layer | Stars and lights |
|---|---|---|---|
| ≤ -18° | `#0B1030` → `#1C2550` | night | full |
| -6° | `#1A2456` → `#6A5A86` | night | full |
| -1° | `#3F4E8C` → `#F0A27A` | night → golden | 60% |
| 4° | `#7090C8` → `#FFC290` | golden | fading |
| 14° | `#6FA0E0` → `#E8EEF2` | golden → day | off |
| ≥ 40° | `#5C9CEB` → `#CFE4F8` | day | off |

- "Golden" means the **dawn** layer in the morning (sun azimuth < 180°) and the **dusk** layer in the evening. Mornings are tinted cooler and pinker.
- **Overcast** greys the sky by up to 75% and dims the landmark through a colour filter.
- **Rain:** up to 200 slanted streaks. **Snow:** up to 160 flakes. **Fog:** a gradient over the bottom 65%. **Thunder:** a short white flash about every 7 s.
- **Moon:** drawn with its real phase at night.

## 4. Typography

- **Families (decided, Dec 2026):** **Gabarito** (geometric sans) for the clock, place names and screen titles; **Manrope** for everything else. Both Google Fonts, SIL OFL 1.1, static weights cut from the variable fonts and bundled in `assets/fonts/` (offline-first). Both have tabular figures. Replaced Newsreader + Inter (Dec 2026, the user wanted sans), then Outfit with Gabarito (5 Dec 2026, picked from a live pairing board). Gabarito has no Light: the clock is Regular. Never a third family; emphasis is weight within a family.
- Always turn on tabular figures (`FontFeature.tabularFigures()`) for anything that ticks or is compared (clock, offsets, ruler) so digits don't shift.
- **Scale** (phone):

| Use | Family / size / weight |
|---|---|
| Time (HH:MM, one line) | Gabarito, 29% of width (72–132), w400, line height 0.95, tracking −3% |
| Seconds | Gabarito 24 / w400, beside the time, top-aligned |
| Place name | Gabarito 40 / w500 |
| Date, details | Manrope 15–17 / w500 |
| Small labels | Manrope 13 / w500 (minimum 12) |

No all-caps labels.

## 5. Colour and contrast

- Text colour switches automatically: white when the sky's luminance at 35% height is below 0.55, otherwise ink `#1B1D22`.
- Text gets a soft shadow (black at 15% opacity, 12 px blur). If contrast still falls below 4.5:1, for example on a bright snowy day, add a top scrim at 20% opacity.
- Secondary text uses fixed measured colours (light: ink at 90%; dark: white at 85%), never weaker opacity steps, which fail over bright skies.
- **Chrome tokens** (one cool neutral family): night `#0E1220` · surface `#12162A` · raised `#1A2036` · line `#232A45` · muted text `#A4ADBD` · text `#E2E6EE` · on-light ink `#1B1D22` · off-white `#EEF1F6`.
- **One accent: lamplight `#FFC878`** (the window-glow colour from the art) for the primary action, active state and daylight bands. Nothing else is coloured. `#C4161C` stays a Dhaka art colour, not a UI colour.

## 6. Screens

Screens follow the HourScape Screens design canvas (Dec 2026). The old stacked HH/MM + date-column layout was dropped because it was too close to Hourline.

**Clock (home)** — top bar: Places button (left), page dots, Scene Lab button (right; debug builds, long-press in release). Under it one big time line with small seconds, then the date. The diorama fills the middle. At the bottom a placard: place name, country and offset, weather and moon, and a sunrise/sunset bar with a marker for now. The sky fills the screen edge to edge. Swipe sideways between places.

**Places** — reorderable list; each row is tinted with that place's current sky. Name, country and offset on the left, big local time and weather on the right. The first row is marked "Home · on widget". Swipe to remove, with Undo. "Add place" button opens search. Empty list shows a prompt that opens search.

**Search sheet** — autofocused field ("Cities, countries" while the catalogue is cities only; "Cities, hills, beaches, landmarks" once non-city places are added). Before typing it shows "Popular places". Each row: name, region and country, local time and offset.

**Tablet / unfolded (≥ 600 dp wide)** — scene pane on the left, Places pane on the right.

**Drag through time** — the sunrise/sunset bar is a scrubber: drag the sun (one bar width = one day, minute precision, a haptic tick per hour), fling to coast with friction, or tap a spot to glide to that quarter hour. Range: 24 h back to 72 h ahead, matching Open-Meteo's hourly data (`past_days=1`, `forecast_days=4`); the scene's weather and the placard's temperature follow, interpolated between hours. "Back to now" appears under the date and glides home. A one-time hint sits under the bar until the first drag.

**Time ruler** — the clock icon (top right) swaps the placard for the multi-place ruler: drag or tap the track to move from 24 h back to 72 h ahead in 15-minute steps (a light haptic tick on each step); "Now" returns; × closes. Tick labels are the current place's local hours. TalkBack treats it as a slider (swipe up/down for ±15 min).
```
 Dhaka      ███████████░░░░░░░░██████   20:30
 London     ░░░░░████████████████░░░░   14:30
 New York   ░░░░░░░░░░██████████████░   09:30
                      ▲ drag
```
Day/night bands come from each city's sunrise and sunset. The scene above updates live while dragging.

**Place details** — tap the placard: sunrise, sunset, daylight, solar noon, moon (with % lit), wind, and the next 12 hours of weather. Credits Open-Meteo.

**Settings** — from Places (gear icon): clock format (phone / 12-hour / 24-hour), °C/°F, reduce motion, "Widget picture not updating?" help, About and credits, licences. Choices are applied app-wide through MediaQuery.

**Onboarding** — three steps, Skip always visible: "Where's home?" (search), "Who else do you keep time with?" (suggestion chips + search), "Keep it on your home screen" (pin the widget, or Not now). Back steps back; finishing never returns.

**Scene Lab (debug tool)** — time offset slider (±24 h in 15-minute steps), weather chips, sun and layer readout, and a "refresh widget" button. Long-press a place name to open it; in debug builds also Settings → Developer.

**Paywall** — one screen: a living scene at the top, 4 benefits, yearly (preselected) and lifetime options, and a restore link. No dark patterns.

## 7. Widgets

| Size | Content |
|---|---|
| Medium 4×2 (P0) | Scene (landmark on the right), TextClock + city + weather on the left |
| Small 2×2 (P1, built) | Scene centred on the landmark, TextClock + place at the top left |
| Large 4×4 (P1) | 3–4 cities: mini scene thumbnail, name, TextClock, offset |
| Lab / Material You (P2) | Plain list styled with the system's dynamic colours |

Corner radius 24 dp (system radius on Android 12+). Text colour comes from the `light_text` flag the app writes.

## 8. Motion

- **Lighting:** recomputed every minute. Layer crossfades follow sun elevation, so a full dusk takes about 45–60 real minutes.
- **Page swipe:** scene and text move together. (P1: parallax with the sky at 0.5×.)
- **Ambient animation:** at the display rate, only while weather moves (rain, snow, clouds, thunder). Stars are static, so a clear night costs no frames.
- **Lightning:** a short, soft brightening (≤ 18% white, ~0.1 s) about every 7 s; never more than 3 flashes per second.
- **Reduce motion** ("Remove animations" system setting): no particles, cloud drift or lightning. The scene is drawn once.

## 9. Accessibility

- TalkBack reads each city page as one sentence: "Dhaka, Thursday 3 December, 8:30 PM, same time as you, waning crescent, 19 degrees, clear."
- Large font sizes: clock numerals scale with the screen, not the font size; all other text follows the system scale up to 200% without cutting off essential text.
- Weather and day/night are never conveyed by colour alone; the text line always states them.

## 10. Rules (from the project skills)

Distilled from `.claude/skills/` (mobile-app-design-standards, ui-taste, frontend-design, mobile-app-ui-design, flutter-*). Where skills disagreed, the resolution is stated here and wins.

**Architecture**
- Riverpod without codegen (no ChangeNotifier ViewModels, freezed or get_it). Layers: *services* wrap external APIs (`OpenMeteoClient`), *repositories* cache and map (`WeatherRepository`, `CityRepository`), one `Notifier` per feature acts as its ViewModel, views stay dumb (no fetching in widgets).

**Layout**
- Decide layouts from `LayoutBuilder` width; breakpoint 600 dp. Never branch on device type or orientation; never lock orientation.
- Spacing scale 4 / 8 / 16 / 24 / 32; margins 16 dp on phones, 24 dp on tablets. Gaps between groups ≈ 2× gaps inside a group.
- Radii: chips are pills, cards 20, sheets 28, widgets 24.
- Long lists use `ListView.builder`. Content never sits under the status bar or gesture bar; the sky and diorama may.

**Touch and text**
- Touch targets ≥ 48 dp, ≥ 8 dp apart. Body 16 sp, minimum 12 sp.
- Contrast measured against the real sky, not a token: 4.5:1 normal text, 3:1 for text ≥ 24 sp and icons.

**Visual craft**
- One accent (lamplight), one cool neutral family. No emoji, glow, confetti or decorative gradients; the sky is content, not decoration. The navigation dock is a solid surface pill (owner's pick, 5 Dec 2026, after glass was tried): the chosen tab opens into a lamplight chip with its name.
- At most one short dot-separated meta line per screen; no all-caps labels; no "→" on buttons.
- The diorama is where the boldness goes; everything around it stays quiet.

**Motion**
- Swipe, scroll and back use platform defaults. Press feedback < 150 ms; other motion 200–300 ms, ease-out; exits faster than entrances; never animate layout size, only transform and opacity.
- Respect "Remove animations" (see §8). No flashing more than 3× per second.

**Accessibility**
- One TalkBack sentence per place page (§9); the scene is excluded from TalkBack. The ticking clock is not announced every second.
- Every icon button has a label and tooltip. Swiping is never the only way: next/previous place are semantic actions and the Places list jumps to any place.

**States**
- Every screen designs loading, empty, error and offline. Cached data first, refresh in the background. No raw exception text in the UI. Removing a place is undoable.

**Android**
- Edge to edge; status-bar icons follow the sky (light icons on dark skies). Predictive back on. Launch background is night `#0E1220` (no white flash). Back closes a sheet before leaving the screen; back from Home exits.
- Decode images no larger than they are drawn.
