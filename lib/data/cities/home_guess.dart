import '../models/city.dart';

/// Old IANA names some phones still report, mapped to the catalogue's.
const _aliases = {
  'Asia/Calcutta': 'Asia/Kolkata',
  'Asia/Dacca': 'Asia/Dhaka',
  'Asia/Katmandu': 'Asia/Kathmandu',
  'Asia/Saigon': 'Asia/Ho_Chi_Minh',
  'Asia/Rangoon': 'Asia/Yangon',
  'Europe/Kiev': 'Europe/Kyiv',
  'US/Eastern': 'America/New_York',
  'US/Central': 'America/Chicago',
  'US/Mountain': 'America/Denver',
  'US/Pacific': 'America/Los_Angeles',
  'Canada/Eastern': 'America/Toronto',
  'Australia/ACT': 'Australia/Sydney',
  'Australia/NSW': 'Australia/Sydney',
};

/// A first guess at where the user lives, with no location permission: the
/// most populous place in the phone's time zone ([timeZone], an IANA id).
/// When the zone is unknown or has no place in the catalogue, falls back to
/// the most populous place whose UTC offset ([offsetOf]) is [offset] now.
City? guessHome(
  Iterable<City> places, {
  String? timeZone,
  Duration? offset,
  Duration Function(City city)? offsetOf,
}) {
  City? best(bool Function(City c) match) {
    City? top;
    for (final c in places) {
      if (match(c) && (top == null || c.population > top.population)) top = c;
    }
    return top;
  }

  if (timeZone != null && timeZone.isNotEmpty) {
    final zone = _aliases[timeZone] ?? timeZone;
    final hit = best((c) => c.timezone == zone);
    if (hit != null) return hit;
  }
  if (offset != null && offsetOf != null) {
    return best((c) => offsetOf(c) == offset);
  }
  return null;
}
