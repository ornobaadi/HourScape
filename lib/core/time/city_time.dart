import 'package:timezone/timezone.dart' as tz;

import '../../data/models/city.dart';
import '../calendar/festivals.dart';

/// Zones that newer tzdata turned into aliases; some trimmed databases drop
/// them. Map to the zone that keeps the same clock.
const _aliases = {
  'Europe/Amsterdam': 'Europe/Brussels',
  'Europe/Stockholm': 'Europe/Berlin',
  'Europe/Copenhagen': 'Europe/Berlin',
  'Europe/Oslo': 'Europe/Berlin',
  'Europe/Luxembourg': 'Europe/Brussels',
  'Europe/Monaco': 'Europe/Paris',
  'Atlantic/Reykjavik': 'Africa/Abidjan',
  'Asia/Kuala_Lumpur': 'Asia/Singapore',
};

/// The tz location for [name], never throwing: falls back to an alias, then
/// to UTC (a wrong clock is better than a screen that fails to draw).
tz.Location locationFor(String name) {
  try {
    return tz.getLocation(name);
  } catch (_) {
    final alias = _aliases[name];
    if (alias != null) {
      try {
        return tz.getLocation(alias);
      } catch (_) {}
    }
    return tz.UTC;
  }
}

/// The wall-clock time in [city] at the instant [utc].
/// Requires `initializeTimeZones()` (done in main and in the widget task).
tz.TZDateTime cityTime(City city, DateTime utc) => tz.TZDateTime.from(utc, locationFor(city.timezone));

/// UTC instant of local midnight for the day containing [utc] in [city].
DateTime cityMidnightUtc(City city, DateTime utc) {
  final local = cityTime(city, utc);
  return tz.TZDateTime(local.location, local.year, local.month, local.day).toUtc();
}

/// The holiday [city] is celebrating at [utc] in its own local time (P3-03).
Festival? festivalFor(City city, DateTime utc) =>
    festivalAt(cityTime(city, utc), city.countryCode, admin: city.admin);
