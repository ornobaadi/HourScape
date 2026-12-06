/// Everything needed to draw one moment of a city scene. Pure Dart: given the
/// same inputs it always produces the same frame, which makes it trivial to
/// test and to reuse in the background widget renderer.
library;

import 'dart:math' as math;

import '../core/calendar/festivals.dart';
import '../core/solar/moon.dart';
import '../core/solar/solar.dart';
import '../data/models/weather.dart';
import 'scene_look.dart';

/// The four pre-rendered lighting states of a landmark asset.
enum LightKey { night, dawn, day, dusk }

class SceneFrame {
  final DateTime utc;
  final SunPosition sun;
  final MoonPhase moon;
  final SceneLook look;
  final WeatherFx fx;

  /// Blend weights for the landmark layers; non-zero entries sum to 1.
  final Map<LightKey, double> weights;

  /// Holiday decorations to draw (P3-03), or null.
  final Festival? festival;

  /// Fireworks are up: a fireworks festival after dark.
  bool get fireworks => (festival?.fireworks ?? false) && look.night > 0.6;

  const SceneFrame({
    this.festival,
    required this.utc,
    required this.sun,
    required this.moon,
    required this.look,
    required this.fx,
    required this.weights,
  });

  /// Lightning flash brightness 0..1 for a given animation time (seconds).
  /// A double flicker about every 7 s (2 flashes in 0.24 s, under the
  /// 3-per-second limit). Static renders (t <= 0: widget images, reduce
  /// motion) never flash.
  double flashAt(double t) {
    if (!fx.thunder || t <= 0) return 0;
    final p = t % 7.3;
    if (p < 0.08) return 1;
    if (p > 0.18 && p < 0.24) return 0.6;
    return 0;
  }
}

SceneFrame computeFrame({
  required DateTime utc,
  required double lat,
  required double lon,
  WeatherFx fx = WeatherFx.none,
  Festival? festival,
}) {
  final sun = solarPosition(utc, lat, lon);
  return SceneFrame(
    festival: festival,
    utc: utc,
    sun: sun,
    moon: moonPhase(utc),
    look: lookFor(sun.elevation, isMorning: sun.isMorning, overcast: fx.overcast),
    fx: fx,
    weights: lightWeights(sun.elevation, isMorning: sun.isMorning),
  );
}

/// el ≥ 15°: day · 4–15°: golden→day · -6–4°: night→golden · < -6°: night.
/// "Golden" is the dawn render in the morning and the dusk render at evening.
Map<LightKey, double> lightWeights(double el, {required bool isMorning}) {
  final golden = isMorning ? LightKey.dawn : LightKey.dusk;
  if (el >= 15) return {LightKey.day: 1};
  if (el >= 4) {
    final t = (el - 4) / 11;
    return {golden: 1 - t, LightKey.day: t};
  }
  if (el >= -6) {
    final t = (el + 6) / 10;
    return {LightKey.night: 1 - t, golden: t};
  }
  return {LightKey.night: 1};
}

// ------------------------------------------------------------- ambient life
// Small things that make a still sky feel alive: twinkling stars, a
// shooting star now and then, birds at dawn and dusk, a plane's lights at
// night and light shafts at golden hour. What is on depends only on the
// frame; when each passes depends only on the animation time and a per-place
// seed, so the live view, tests and the wallpaper (SceneWallpaperService.kt
// uses the same hash) agree. Static renders (t <= 0) show none of the moving
// ones.

/// Developer option (Settings › Developer): every ambient effect on, whatever
/// the sky, and passing far more often, so they can be checked in minutes.
/// Off in normal use; remove with the developer options before release.
bool ambientShowcase = false;

/// A stable 0..1 number for cycle [k] and [salt] (the classic shader hash).
/// SceneWallpaperService.kt has the same function.
double ambientHash(int k, int salt) {
  final v = math.sin(k * 12.9898 + salt * 78.233) * 43758.5453;
  return v - v.floorToDouble();
}

/// A stable seed for a place id.
int ambientSeed(String key) => key.codeUnits.fold(7, (a, c) => (a * 31 + c) & 0xFFFF);

/// One pass of something across the sky: progress [p] 0..1, start point in
/// canvas fractions, and direction.
typedef SkyPass = ({double p, double x, double y, bool leftToRight});

/// A shooting star: one per 30 s cycle, at a random moment in it (so 8 to
/// 52 s apart), lasting 0.9 s.
SkyPass? shootingStarAt(double t, int seed) {
  if (t <= 0) return null;
  final period = ambientShowcase ? 6.0 : 30.0;
  const length = 0.9;
  final k = (t / period).floor();
  final start = k * period + (ambientShowcase ? 1 + ambientHash(k, seed) * 3 : 4 + ambientHash(k, seed) * 22);
  final p = (t - start) / length;
  if (p < 0 || p > 1) return null;
  return (
    p: p,
    x: 0.15 + 0.6 * ambientHash(k, seed + 1),
    y: 0.05 + 0.22 * ambientHash(k, seed + 2),
    leftToRight: ambientHash(k, seed + 3) > 0.5,
  );
}

/// A small flock crossing the sky: once per 50 s cycle, 18 s to cross.
SkyPass? birdsAt(double t, int seed) {
  if (t <= 0) return null;
  final period = ambientShowcase ? 20.0 : 50.0;
  const length = 18.0;
  final k = (t / period).floor();
  final start = k * period + (ambientShowcase ? 1 : 2 + ambientHash(k, seed + 11) * 28);
  final p = (t - start) / length;
  if (p < 0 || p > 1) return null;
  return (p: p, x: 0, y: 0.12 + 0.2 * ambientHash(k, seed + 12), leftToRight: ambientHash(k, seed + 13) > 0.5);
}

/// A plane's lights: once per 4 min cycle, 60 s to cross.
SkyPass? aircraftAt(double t, int seed) {
  if (t <= 0) return null;
  final period = ambientShowcase ? 62.0 : 240.0;
  const length = 60.0;
  final k = (t / period).floor();
  final start = k * period + (ambientShowcase ? 1 : ambientHash(k, seed + 21) * 175);
  final p = (t - start) / length;
  if (p < 0 || p > 1) return null;
  return (p: p, x: 0, y: 0.08 + 0.18 * ambientHash(k, seed + 22), leftToRight: ambientHash(k, seed + 23) > 0.5);
}

extension SceneAmbient on SceneFrame {
  bool get _dry => fx.rain <= 0.01 && fx.snow <= 0.01 && !fx.thunder;

  /// Stars are out and twinkle.
  bool get hasTwinkle => ambientShowcase || look.night > 0.5 && fx.cloud < 0.6;

  /// Clear, dark nights only.
  bool get hasShootingStars => ambientShowcase || look.night > 0.7 && fx.cloud < 0.3 && _dry;

  /// Dawn and dusk (sun between -4° and 10°), no rain or snow.
  bool get hasBirds => ambientShowcase || sun.elevation >= -4 && sun.elevation <= 10 && _dry && fx.cloud < 0.7;

  bool get hasAircraft => ambientShowcase || look.night > 0.6 && fx.cloud < 0.5;

  /// Anything that moves without weather.
  bool get hasAmbient => hasTwinkle || hasShootingStars || hasBirds || hasAircraft;

  /// Golden-hour light shafts, 0..1: the sun between 0° and 8°, strongest
  /// at 4°, gone under cloud or rain.
  double get shafts {
    final el = sun.elevation;
    if (el <= 0 || el >= 8 || !_dry) return 0;
    return math.sin(math.pi * el / 8) * (1 - fx.cloud).clamp(0.0, 1.0);
  }
}
