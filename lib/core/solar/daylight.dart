/// Daylight bands for the time ruler (design.md §6). Pure Dart.
library;

import 'solar.dart';

/// A stretch of daylight as fractions (0..1) of a time window.
class DaySegment {
  final double start;
  final double end;
  const DaySegment(this.start, this.end);

  @override
  bool operator ==(Object other) => other is DaySegment && other.start == start && other.end == end;

  @override
  int get hashCode => Object.hash(start, end);

  @override
  String toString() => 'DaySegment(${start.toStringAsFixed(3)}, ${end.toStringAsFixed(3)})';
}

/// Daylight within [windowStart, windowEnd) for a place, given the UTC
/// instants of its local midnights covering the window and the sun events of
/// each of those days ([days] pairs them up, in order).
///
/// Days without a sunrise or sunset (polar day/night) count as all-day light
/// when the sun is up at solar noon, otherwise no light.
List<DaySegment> daylightSegments({
  required List<({DateTime midnightUtc, SunEvents events})> days,
  required DateTime windowStart,
  required DateTime windowEnd,
  required double lat,
  required double lon,
}) {
  final span = windowEnd.difference(windowStart).inSeconds.toDouble();
  double frac(DateTime t) => (t.difference(windowStart).inSeconds / span).clamp(0.0, 1.0);

  final out = <DaySegment>[];
  for (final d in days) {
    final e = d.events;
    DateTime? a, b;
    if (e.sunrise != null && e.sunset != null && e.sunrise!.isBefore(e.sunset!)) {
      a = e.sunrise;
      b = e.sunset;
    } else if (e.sunrise == null && e.sunset == null) {
      if (solarPosition(e.solarNoon, lat, lon).elevation > 0) {
        a = d.midnightUtc;
        b = d.midnightUtc.add(const Duration(days: 1));
      }
    } else if (e.sunrise != null) {
      // Rises but doesn't set this day: light until the end of the day.
      a = e.sunrise;
      b = d.midnightUtc.add(const Duration(days: 1));
    } else {
      // Sets but didn't rise this day: light from the start of the day.
      a = d.midnightUtc;
      b = e.sunset;
    }
    if (a == null || b == null) continue;
    if (!b.isAfter(windowStart) || !a.isBefore(windowEnd)) continue;
    final s = DaySegment(frac(a), frac(b));
    if (s.end > s.start) out.add(s);
  }
  return _merge(out);
}

List<DaySegment> _merge(List<DaySegment> segs) {
  segs.sort((x, y) => x.start.compareTo(y.start));
  final out = <DaySegment>[];
  for (final s in segs) {
    if (out.isNotEmpty && s.start <= out.last.end + 1e-6) {
      final last = out.removeLast();
      out.add(DaySegment(last.start, s.end > last.end ? s.end : last.end));
    } else {
      out.add(s);
    }
  }
  return out;
}
