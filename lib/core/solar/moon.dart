import 'dart:math' as math;

import 'solar.dart' show julianDay;

/// Mean synodic month in days.
const double synodicMonth = 29.530588853;

class MoonPhase {
  /// Days since the last new moon (0 ≤ age < 29.53).
  final double age;

  const MoonPhase(this.age);

  /// 0 = new, 1 = full.
  double get illumination => (1 - math.cos(2 * math.pi * age / synodicMonth)) / 2;

  bool get isWaxing => age < synodicMonth / 2;

  String get name {
    final p = age / synodicMonth;
    if (p < 0.0339 || p >= 0.9661) return 'New moon';
    if (p < 0.2161) return 'Waxing crescent';
    if (p < 0.2839) return 'First quarter';
    if (p < 0.4661) return 'Waxing gibbous';
    if (p < 0.5339) return 'Full moon';
    if (p < 0.7161) return 'Waning gibbous';
    if (p < 0.7839) return 'Last quarter';
    return 'Waning crescent';
  }
}

/// Simple mean-phase model (±~0.5 day). Reference new moon: 2000-01-06 18:14 UTC.
MoonPhase moonPhase(DateTime time) {
  const refNewMoonJd = 2451550.25972;
  final days = julianDay(time) - refNewMoonJd;
  final age = days % synodicMonth;
  return MoonPhase(age < 0 ? age + synodicMonth : age);
}
