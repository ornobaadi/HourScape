import 'package:timezone/timezone.dart' as tz;

import '../../data/models/city.dart';

/// The wall-clock time in [city] at the instant [utc].
/// Requires `initializeTimeZones()` (done in main and in the widget task).
tz.TZDateTime cityTime(City city, DateTime utc) =>
    tz.TZDateTime.from(utc, tz.getLocation(city.timezone));

/// UTC instant of local midnight for the day containing [utc] in [city].
DateTime cityMidnightUtc(City city, DateTime utc) {
  final local = cityTime(city, utc);
  return tz.TZDateTime(local.location, local.year, local.month, local.day).toUtc();
}
