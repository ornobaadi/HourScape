import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/cities/home_guess.dart';
import 'package:hourscape/data/models/city.dart';

City _c(String id, String tz, int pop) =>
    City(id: id, name: id, country: '', countryCode: '', lat: 0, lon: 0, timezone: tz, population: pop);

void main() {
  final places = [
    _c('chittagong-bd', 'Asia/Dhaka', 3900000),
    _c('dhaka-bd', 'Asia/Dhaka', 10300000),
    _c('kolkata-in', 'Asia/Kolkata', 4600000),
    _c('mumbai-in', 'Asia/Kolkata', 12400000),
    _c('london-gb', 'Europe/London', 8900000),
    _c('lisbon-pt', 'Europe/Lisbon', 500000),
  ];

  test('most populous place in the phone time zone', () {
    expect(guessHome(places, timeZone: 'Asia/Dhaka')?.id, 'dhaka-bd');
    expect(guessHome(places, timeZone: 'Asia/Kolkata')?.id, 'mumbai-in');
  });

  test('old zone names are mapped', () {
    expect(guessHome(places, timeZone: 'Asia/Dacca')?.id, 'dhaka-bd');
    expect(guessHome(places, timeZone: 'Asia/Calcutta')?.id, 'mumbai-in');
  });

  test('unknown zone falls back to the UTC offset, else nothing', () {
    Duration offsetOf(City c) => switch (c.timezone) {
      'Asia/Dhaka' => const Duration(hours: 6),
      'Asia/Kolkata' => const Duration(hours: 5, minutes: 30),
      _ => Duration.zero,
    };
    expect(
      guessHome(places, timeZone: 'Etc/Unknown', offset: Duration.zero, offsetOf: offsetOf)?.id,
      'london-gb',
    );
    expect(guessHome(places, offset: const Duration(hours: 6), offsetOf: offsetOf)?.id, 'dhaka-bd');
    expect(guessHome(places, timeZone: 'Etc/Unknown'), isNull);
    expect(guessHome(places), isNull);
  });
}
