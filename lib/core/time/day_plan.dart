import 'package:timezone/timezone.dart' as tz;

import '../../data/models/city.dart';
import 'call_window.dart';
import 'city_time.dart';

/// One hour of the day planner (P3-04): your hour and the same moment in
/// the other place.
class PlanHour {
  const PlanHour({required this.utc, required this.here, required this.there, required this.dayShift});

  /// Start of the hour.
  final DateTime utc;

  /// Wall-clock time here and in the other place.
  final DateTime here;
  final DateTime there;

  /// The other place's date relative to yours: -1, 0 or +1.
  final int dayShift;

  bool get bothAwake => isAwake(here) && isAwake(there);
}

int _dayNumber(DateTime d) => DateTime.utc(d.year, d.month, d.day).millisecondsSinceEpoch ~/ Duration.millisecondsPerDay;

/// The hours of [day] (its year, month and day) in your time zone, each with
/// the time in [there]. [hereZone] is an IANA zone for tests; null uses the
/// device's zone. A daylight-saving day has 23 or 25 hours.
List<PlanHour> planDay(DateTime day, City there, {String? hereZone}) {
  final loc = hereZone == null ? null : locationFor(hereZone);
  DateTime startOf(int y, int m, int d) =>
      loc == null ? DateTime(y, m, d) : tz.TZDateTime(loc, y, m, d);
  DateTime toHere(DateTime utc) => loc == null ? utc.toLocal() : tz.TZDateTime.from(utc, loc);

  final start = startOf(day.year, day.month, day.day).toUtc();
  final end = startOf(day.year, day.month, day.day + 1).toUtc();
  final out = <PlanHour>[];
  for (var t = start; t.isBefore(end); t = t.add(const Duration(hours: 1))) {
    final utc = DateTime.fromMillisecondsSinceEpoch(t.millisecondsSinceEpoch, isUtc: true);
    final here = toHere(utc);
    final there = cityTime(there, utc);
    out.add(PlanHour(utc: utc, here: here, there: there, dayShift: _dayNumber(there) - _dayNumber(here)));
  }
  return out;
}
