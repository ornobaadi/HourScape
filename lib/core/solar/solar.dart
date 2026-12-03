import 'dart:math' as math;

/// Sun position in the sky as seen from a point on Earth.
class SunPosition {
  /// Degrees above the horizon (negative = below).
  final double elevation;

  /// Degrees from true north, clockwise (90 = east, 180 = south).
  final double azimuth;

  const SunPosition(this.elevation, this.azimuth);

  bool get isMorning => azimuth < 180;

  @override
  String toString() =>
      'SunPosition(el: ${elevation.toStringAsFixed(1)}°, az: ${azimuth.toStringAsFixed(1)}°)';
}

const double _rad = math.pi / 180;

double julianDay(DateTime t) =>
    t.toUtc().millisecondsSinceEpoch / 86400000.0 + 2440587.5;

/// NOAA-style approximation, accurate to roughly 0.1–0.2° — plenty for
/// lighting a scene. Mirrors `solar_position` in tools/blender/iso_kit.py so
/// the app and the art pipeline agree on where the sun is.
SunPosition solarPosition(DateTime time, double lat, double lon) {
  final n = julianDay(time) - 2451545.0;
  final l = (280.460 + 0.9856474 * n) % 360;
  final g = ((357.528 + 0.9856003 * n) % 360) * _rad;
  final lambda = (l + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)) * _rad;
  final eps = (23.439 - 0.0000004 * n) * _rad;
  final ra = math.atan2(math.cos(eps) * math.sin(lambda), math.cos(lambda));
  final dec = math.asin(math.sin(eps) * math.sin(lambda));
  final gmst = (18.697374558 + 24.06570982441908 * n) % 24;
  final ha = (gmst * 15 + lon) * _rad - ra;
  final la = lat * _rad;

  final el = math.asin(math.sin(la) * math.sin(dec) +
      math.cos(la) * math.cos(dec) * math.cos(ha));
  final az = math.atan2(
    -math.sin(ha) * math.cos(dec),
    math.sin(dec) * math.cos(la) - math.cos(dec) * math.sin(la) * math.cos(ha),
  );
  return SunPosition(el / _rad, (az / _rad) % 360);
}

/// Sunrise / solar noon / sunset for one local day.
class SunEvents {
  final DateTime? sunrise; // null during polar night / midnight sun
  final DateTime solarNoon;
  final DateTime? sunset;

  const SunEvents({this.sunrise, required this.solarNoon, this.sunset});

  Duration? get dayLength =>
      (sunrise != null && sunset != null) ? sunset!.difference(sunrise!) : null;
}

/// Computes events for the 24h that start at [localMidnight] (any DateTime
/// instant; pass the UTC instant of the city's local midnight, e.g. from a
/// `TZDateTime`). Scans in 2-minute steps, then refines crossings to ~1 s.
SunEvents sunEvents(DateTime localMidnight, double lat, double lon) {
  const horizon = -0.833; // refraction + solar radius
  const step = Duration(minutes: 2);
  final start = localMidnight.toUtc();

  DateTime? rise, set;
  var noon = start;
  var maxEl = -999.0;
  var prevT = start;
  var prevEl = solarPosition(start, lat, lon).elevation;

  for (var i = 1; i <= 720; i++) {
    final t = start.add(step * i);
    final el = solarPosition(t, lat, lon).elevation;
    if (el > maxEl) {
      maxEl = el;
      noon = t;
    }
    if (prevEl < horizon && el >= horizon) {
      rise ??= _refine(prevT, t, lat, lon, horizon);
    } else if (prevEl >= horizon && el < horizon) {
      set = _refine(prevT, t, lat, lon, horizon);
    }
    prevT = t;
    prevEl = el;
  }
  return SunEvents(sunrise: rise, solarNoon: noon, sunset: set);
}

DateTime _refine(DateTime a, DateTime b, double lat, double lon, double target) {
  var lo = a, hi = b;
  final rising = solarPosition(a, lat, lon).elevation < target;
  for (var i = 0; i < 12; i++) {
    final mid = lo.add(hi.difference(lo) ~/ 2);
    final above = solarPosition(mid, lat, lon).elevation >= target;
    if (above == rising) {
      hi = mid;
    } else {
      lo = mid;
    }
  }
  return hi;
}
