/// Everything needed to draw one moment of a city scene. Pure Dart: given the
/// same inputs it always produces the same frame, which makes it trivial to
/// test and to reuse in the background widget renderer.
library;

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
