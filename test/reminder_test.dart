import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/core/time/city_time.dart';
import 'package:hourscape/data/models/reminder.dart';
import 'package:timezone/data/latest_all.dart' as tzdata;

void main() {
  setUpAll(tzdata.initializeTimeZones);

  group('nextWallTime', () {
    test('later today in that place', () {
      // 08:00 UTC = 08:00 in London (winter).
      expect(nextWallTime('Europe/London', 9, 0, DateTime.utc(2026, 12, 4, 8)), DateTime.utc(2026, 12, 4, 9));
    });

    test('already passed there today: tomorrow', () {
      expect(nextWallTime('Europe/London', 9, 0, DateTime.utc(2026, 12, 4, 9)), DateTime.utc(2026, 12, 5, 9));
    });

    test('uses the place\'s date, not UTC\'s', () {
      // 20:00 UTC is 02:00 next day in Dhaka; 09:00 Dhaka is 03:00 UTC that day.
      expect(nextWallTime('Asia/Dhaka', 9, 0, DateTime.utc(2026, 12, 4, 20)), DateTime.utc(2026, 12, 5, 3));
    });

    test('follows daylight saving: 09:00 in London is 08:00 UTC in summer', () {
      expect(nextWallTime('Europe/London', 9, 0, DateTime.utc(2027, 3, 28, 0)), DateTime.utc(2027, 3, 28, 8));
      expect(nextWallTime('Europe/London', 9, 0, DateTime.utc(2027, 3, 27, 0)), DateTime.utc(2027, 3, 27, 9));
    });

    test('half-hour zones', () {
      expect(nextWallTime('Asia/Kolkata', 9, 30, DateTime.utc(2026, 12, 4, 0)), DateTime.utc(2026, 12, 4, 4));
    });
  });

  group('Reminder', () {
    final once = Reminder(
      id: 42,
      cityId: 'london-gb',
      cityName: 'London',
      timezone: 'Europe/London',
      hour: 9,
      minute: 15,
      label: 'Call Ammu',
      onceUtc: DateTime.utc(2026, 12, 5, 9, 15),
    );

    test('JSON round trip', () {
      final back = Reminder.fromJson(once.toJson());
      expect(back.toJson(), once.toJson());
      expect(back.onceUtc, DateTime.utc(2026, 12, 5, 9, 15));
      expect(back.label, 'Call Ammu');
    });

    test('a one-off is past after it fires; a daily one never is', () {
      expect(once.isPast(DateTime.utc(2026, 12, 5, 9)), isFalse);
      expect(once.isPast(DateTime.utc(2026, 12, 5, 9, 15)), isTrue);
      final daily = once.copyWith(daily: true);
      expect(daily.onceUtc, isNull);
      expect(daily.isPast(DateTime.utc(2030)), isFalse);
    });

    test('ids fit in 31 bits', () {
      expect(Reminder.newId(DateTime.utc(2099)), lessThan(0x7fffffff));
    });
  });
}
