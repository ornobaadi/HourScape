import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/models/settings.dart';
import 'package:hourscape/data/models/weather.dart';

void main() {
  test('wind follows the temperature unit', () {
    expect(formatWind(16.09344, TempUnit.celsius), '16 km/h');
    expect(formatWind(16.09344, TempUnit.fahrenheit), '10 mph');
  });

  test('rain in the last hour', () {
    expect(formatPrecip(0, TempUnit.celsius), 'None');
    expect(formatPrecip(0.42, TempUnit.celsius), '0.4 mm');
    expect(formatPrecip(2.54, TempUnit.fahrenheit), '0.10 in');
  });

  test('day range covers only the local day', () {
    final midnight = DateTime.utc(2026, 12, 4, 18); // Dhaka midnight
    HourlyWeather h(int hoursAfter, double t) => HourlyWeather(
      timeUtc: midnight.add(Duration(hours: hoursAfter)),
      temperatureC: t,
      wmoCode: 0,
    );
    final r = dayRange([h(-1, 40), h(0, 14), h(8, 27), h(23, 16), h(24, -5)], midnight)!;
    expect(r.low, 14);
    expect(r.high, 27);
    expect(dayRange([h(30, 10)], midnight), isNull);
  });
}
