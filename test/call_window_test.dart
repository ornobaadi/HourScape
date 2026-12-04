import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/core/time/call_window.dart';
import 'package:hourscape/data/models/city.dart';
import 'package:timezone/data/latest_all.dart' as tzdata;

const dhaka = City(id: 'dhaka-bd', name: 'Dhaka', country: 'Bangladesh', countryCode: 'BD', lat: 23.8, lon: 90.4, timezone: 'Asia/Dhaka');
const london = City(id: 'london-gb', name: 'London', country: 'United Kingdom', countryCode: 'GB', lat: 51.5, lon: -0.1, timezone: 'Europe/London');
const newYork = City(id: 'new-york-us', name: 'New York', country: 'United States', countryCode: 'US', lat: 40.7, lon: -74, timezone: 'America/New_York');
const kolkata = City(id: 'kolkata-in', name: 'Kolkata', country: 'India', countryCode: 'IN', lat: 22.6, lon: 88.4, timezone: 'Asia/Kolkata');

DateTime utc(int day, int h, [int m = 0]) => DateTime.utc(2026, 12, day, h, m);

void main() {
  setUpAll(tzdata.initializeTimeZones);

  group('sharedAwake (08:00 to 22:00 local everywhere)', () {
    test('Dhaka and London overlap 08:00 to 16:00 UTC in December', () {
      expect(sharedAwake([dhaka, london], utc(4, 0), utc(5, 0)), [(start: utc(4, 8), end: utc(4, 16))]);
    });

    test('Dhaka, London and New York share three hours', () {
      expect(sharedAwake([dhaka, london, newYork], utc(4, 0), utc(5, 0)), [(start: utc(4, 13), end: utc(4, 16))]);
    });

    test('half-hour offsets land on the 15-minute grid', () {
      expect(sharedAwake([dhaka, kolkata], utc(4, 0), utc(5, 0)), [(start: utc(4, 2, 30), end: utc(4, 16))]);
    });

    test('a span open at the window edges is clipped to the window', () {
      expect(sharedAwake([london], utc(4, 10, 7), utc(4, 12)), [(start: utc(4, 10, 7), end: utc(4, 12))]);
    });

    test('one span per day across several days', () {
      expect(sharedAwake([dhaka, london], utc(4, 0), utc(7, 0)).length, 3);
    });

    test('no places, no spans', () {
      expect(sharedAwake(const [], utc(4, 0), utc(5, 0)), isEmpty);
    });
  });

  group('callSuggestion', () {
    final places = [dhaka, london, newYork];
    // Computed inside each test: the time-zone data loads in setUpAll.
    List<Span> spans() => sharedAwake(places, utc(4, 0), utc(5, 0));

    test('inside a shared span: who and how long is left', () {
      expect(
        callSuggestion(focus: dhaka, places: places, spans: spans(), at: utc(4, 13, 45), use24h: true),
        'Good time to call London and New York · 2h 15m left',
      );
    });

    test('before it: how long until, in the focused place\'s time', () {
      expect(
        callSuggestion(focus: dhaka, places: places, spans: spans(), at: utc(4, 10), use24h: true),
        'Good time to call London and New York in 3h (19:00 in Dhaka)',
      );
      expect(
        callSuggestion(focus: dhaka, places: places, spans: spans(), at: utc(4, 10), use24h: false),
        'Good time to call London and New York in 3h (7:00 PM in Dhaka)',
      );
    });

    test('nothing left in the window', () {
      expect(
        callSuggestion(focus: dhaka, places: places, spans: spans(), at: utc(4, 17), use24h: true),
        'No hours when everyone is awake in the next few days',
      );
    });

    test('a single place has nobody to call', () {
      expect(callSuggestion(focus: dhaka, places: const [dhaka], spans: spans(), at: utc(4, 14), use24h: true), isNull);
    });
  });

  test('hoursMinutes', () {
    expect(hoursMinutes(const Duration(minutes: 135)), '2h 15m');
    expect(hoursMinutes(const Duration(minutes: 45)), '45m');
    expect(hoursMinutes(const Duration(hours: 3)), '3h');
    expect(hoursMinutes(const Duration(minutes: 44, seconds: 10)), '45m');
  });

  test('nameList', () {
    expect(nameList(['London']), 'London');
    expect(nameList(['London', 'Tokyo']), 'London and Tokyo');
    expect(nameList(['London', 'Tokyo', 'Lima']), 'London, Tokyo and Lima');
    expect(nameList(['A', 'B', 'C', 'D', 'E']), 'A, B and 3 more');
  });
}
