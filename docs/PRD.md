# HourScape — Product Requirements

> Name: HourScape (may still change before release). Package: `com.ornobaadi.hourscape`.
> Status: draft v0.2 · Dec 2026 · Owner: Nazmul. Progress and next steps: `docs/phases.md`; start a work session from `docs/HANDOFF.md`.

## 1. Summary

HourScape is an Android world clock. Each city appears as a small isometric diorama built around its landmark, lit by that city's **real** sun, moon and weather. You can tell the time in another city at a glance: if Dhaka's Shaheed Minar is floodlit under stars, it's night there.

It combines a useful time-zone tool (clock, time ruler, "good time to call") with something nice enough to leave on your home screen (widgets, later live wallpaper).

## 2. Problem and opportunity

- People who live across time zones (remote teams, families spread across countries, frequent travellers) keep doing mental time-zone maths. The stock clock apps show numbers but no sense of what it's like there right now.
- The best-known app with this idea, **Hourline**, only runs on Apple platforms. It shows a paying audience exists: Pro is $9.99 a year or $19.99 lifetime, and it covers 570+ places.
- AI-generated weather scenes (Atlantis, Isometric Weather) cover any city, but the art is inconsistent from city to city, landmarks are often wrong, and each image costs money to generate.
- **Our angle:** Android-first, consistent hand-built art made with a procedural pipeline, lighting from real solar data, and a fallback scene for every city on day one.

## 3. Target users

| Segment | Need | Example |
|---|---|---|
| Families spread across countries | "Is it a good time to call Ammu?" | Dhaka ↔ London / Riyadh / New York |
| Remote and distributed teams | Plan meetings across zones | Dhaka dev team, US client |
| Travellers | Home time vs. local time | Frequent flyers, students abroad |
| Home-screen customisers | A beautiful, living widget | r/androidthemes crowd |

Primary launch market: Bangladesh and the Bangladeshi diaspora, then global English.

## 4. Goals and non-goals

**Goals (v1)**
1. Glanceable time and "what it's like there" for every saved city.
2. A home-screen widget people keep. This drives retention.
3. Art quality that makes people screenshot and share it.
4. A sustainable pace of new cities (2–4 bespoke cities a month).

**Non-goals (v1)**
- A full weather app (no radar, no 10-day charts at launch).
- Alarms and timers in other time zones (Phase 3+).
- Accounts or cloud sync.
- Generating scenes with AI at runtime.

## 5. Success metrics (90 days after launch)

| Metric | Target |
|---|---|
| Users who add a home-screen widget | ≥ 35% of activated users |
| D7 / D30 retention | ≥ 30% / ≥ 15% |
| Free → Pro conversion | 2–4% |
| Crash-free users | ≥ 99.5% |
| User-perceived ANR rate | < 0.47% (Play "bad behaviour" threshold) |
| Play rating | ≥ 4.5 |

## 6. Features

Priorities: **P0** = MVP launch, **P1** = soon after launch, **P2** = later.

### F1. City scene clock (P0)
Full-screen scene per saved city, with large stacked HH/MM, date, seconds, city, country, offset from local time, moon phase and current weather. Swipe between cities.
- Lighting follows the real sun elevation for that city (dawn, day, dusk and night layers crossfade).
- Weather effects: clouds, rain, snow, fog and lightning, driven by live data.
- Text switches between light and dark to stay readable on any sky.
- **Acceptance:** for any city and any time, the scene matches reality (for example, it's night when the sun is more than 6° below the horizon). The time is correct to the second. The view renders in under 300 ms after the first install.

### F2. Cities: search, add, reorder, delete (P0)
- Search about 25k cities (GeoNames, population > 15k) by name or country, offline.
- Free tier: 4 saved cities. Pro: unlimited.
- The first city in the list feeds the default widget.
- **Acceptance:** search returns results in under 100 ms on a mid-range phone. The order persists across restarts.

### F3. Time ruler (P0)
Drag the day bar (or the multi-place ruler) from 24 h back to 72 h ahead; past and forecast weather follow. Every saved city's time and scene update live, and a strip shows each city's day/night band.
- **Acceptance:** 60 fps while dragging on a mid-range device. Snaps to 15 minutes.

### F4. Home-screen widgets (P0: medium · P1: small, large/multi-city)
- Medium (4×2): scene, live time, city, weather.
- The time uses a native TextClock, so it's always correct without draining the battery. The scene image refreshes every ≤ 30 min and whenever the app opens.
- P1: choose the city per widget (configuration screen), a small 2×2 widget, and a large multi-city list.
- **Acceptance:** the widget time is never stale. The scene is at most 30 min old (best effort under Doze).

### F5. Weather (P0)
Current conditions per city (temperature, condition), cached 30 min, still works offline. P1: hourly strip and sunrise/sunset times on the city screen.

### F6. Good time to call (P1)
For 2+ cities, highlight overlapping waking and working hours ("Good time to call London and New York now, 2h 15m left").

### F7. Bespoke cities and fallback archetypes (P0)
- Launch with bespoke landmarks for every catalogue place (**done: 70**, see `assets/catalog/scenes.json`).
- **6–8 archetype scenes** (tropical megacity, temperate old town, desert city, coastal city, mountain town, Nordic town…) chosen by climate, country and population.
- Any remaining city falls back to a skyline drawn by code, so nothing is ever blank.
- New cities arrive from the CDN without an app update.

### F8. Pro (P1)
Unlimited cities, all widget styles, per-widget city choice, full forecasts, live wallpaper (P2), holiday decorations (P2), and new city drops one week early.

### F9. Later (P2+)
Live wallpaper, Wear OS tile and complication, calendar with two time zones, alarms in a city's time, Bangla localisation, iOS version, and an optional 3D mode.

## 7. Monetisation

- Free with limits, plus Pro as yearly or lifetime purchases through Google Play Billing (via RevenueCat).
- Suggested launch prices: **$7.99/yr** and **$14.99 lifetime**, slightly below Hourline. Use Play's localised price templates (BDT pricing matters for the home market).
- No ads. They would undercut what the app is selling: calm and beauty.

## 8. Constraints

- **Offline-first:** clock, scenes and search work with no network.
- **Battery:** no background work more than every 30 min. In-app animation runs only while weather moves and stops when the scene is still.
- **Size:** AAB under 25 MB. Only a few scenes are bundled; the rest download on demand.
- **Privacy:** no account and no location permission by default. If location is ever used to suggest a home city, use coarse location only and make it optional.
- **Data licences:** GeoNames (CC BY 4.0, credit required). Open-Meteo's free tier is **non-commercial**, so a commercial plan or a different provider is needed before Pro launches.

## 9. Risks

| Risk | Mitigation |
|---|---|
| Art throughput too slow | Procedural kit + archetypes + code-drawn fallback. Budget 1–2 days per bespoke city. |
| OEM background limits (Xiaomi, Oppo, Samsung) stop widget refreshes | TextClock keeps the time right regardless. Refresh on app open. Show an OEM battery-settings help screen. |
| Landmark image rights (e.g. Eiffel Tower night lighting) | Stylised low-poly interpretations. Check each launch city before release. No logos or trademarks. |
| Weather API cost or licence | Provider behind one interface (`WeatherRepository`). Commercial plan budgeted before Pro. |
| Similarity to Hourline | Distinct art style (dioramas), Android-first features, Bangla market focus. Never copy assets or layouts one-to-one. |

## 10. Open questions

1. Final name and icon.
2. The first 12 cities: confirm with a quick poll among target users.
3. ~~Clock typeface~~ Decided: Outfit + Manrope (design.md §4; replaced Newsreader + Inter in Dec 2026).
4. Free city limit: 4 or 6?
5. Is Bangla localisation part of v1 for the home market?
