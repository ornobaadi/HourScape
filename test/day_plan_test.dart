import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/core/time/day_plan.dart';
import 'package:hourscape/data/models/city.dart';
import 'package:timezone/data/latest_all.dart' as tzdata;

const london = City(id: 'london-gb', name: 'London', country: 'United Kingdom', countryCode: 'GB', lat: 51.5, lon: -0.1, timezone: 'Europe/London');
const tokyo = City(id: 'tokyo-jp', name: 'Tokyo', country: 'Japan', countryCode: 'JP', lat: 35.7, lon: 139.7, timezone: 'Asia/Tokyo');

void main() {
  setUpAll(tzdata.initializeTimeZones);

  test('24 hours from Dhaka, with London six hours behind', () {
    final p = planDay(DateTime(2026, 12, 4), london, hereZone: 'Asia/Dhaka');
    expect(p.length, 24);
    expect(p.first.here.hour, 0);
    expect(p.first.there.hour, 18);
    expect(p.first.dayShift, -1); // midnight in Dhaka is yesterday evening in London
    expect(p[6].there.hour, 0);
    expect(p[6].dayShift, 0);
  });

  test('Tokyo runs into tomorrow', () {
    final p = planDay(DateTime(2026, 12, 4), tokyo, hereZone: 'Asia/Dhaka');
    expect(p[21].there.hour, 0);
    expect(p[21].dayShift, 1);
    expect(p[20].dayShift, 0);
  });

  test('both awake only where both clocks are between 08:00 and 22:00', () {
    final p = planDay(DateTime(2026, 12, 4), london, hereZone: 'Asia/Dhaka');
    final awake = [for (final h in p) if (h.bothAwake) h.here.hour];
    expect(awake, [14, 15, 16, 17, 18, 19, 20, 21]);
  });

  test('a spring-forward day has 23 hours', () {
    expect(planDay(DateTime(2027, 3, 28), tokyo, hereZone: 'Europe/London').length, 23);
    expect(planDay(DateTime(2026, 10, 25), tokyo, hereZone: 'Europe/London').length, 25);
  });
}
