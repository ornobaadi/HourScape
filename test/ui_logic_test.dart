import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/core/time/time_format.dart';
import 'package:hourscape/data/models/weather.dart';
import 'package:hourscape/engine/scene_frame.dart';
import 'package:hourscape/engine/scene_look.dart';

/// Pure logic behind the Phase 0 screens (design.md §5, §8, §9).
void main() {
  group('clock text', () {
    test('24-hour and 12-hour labels', () {
      expect(clockLabel(20, 5, use24h: true), '20:05');
      expect(clockLabel(8, 5, use24h: true), '08:05');
      expect(clockLabel(20, 5, use24h: false), '8:05');
      expect(clockLabel(0, 30, use24h: false), '12:30');
      expect(clockLabel(12, 0, use24h: false), '12:00');
      expect(amPm(0), 'AM');
      expect(amPm(12), 'PM');
    });

    test('spoken offsets', () {
      const h = Duration(hours: 1);
      expect(offsetPhrase(h * 6, h * 6), 'same time as you');
      expect(offsetPhrase(Duration.zero, h * 6), '6 hours behind you');
      expect(offsetPhrase(h * 1, Duration.zero), '1 hour ahead of you');
      expect(offsetPhrase(const Duration(hours: 5, minutes: 45), Duration.zero), '5 hours 45 minutes ahead of you');
      expect(offsetPhrase(const Duration(hours: 5, minutes: 45), h * 6), '15 minutes behind you');
    });

    test('TalkBack sentence matches design.md §9', () {
      final s = placeSentence(
        name: 'Dhaka',
        weekday: DateTime.thursday,
        day: 3,
        month: 12,
        hour: 20,
        minute: 30,
        use24h: false,
        offset: 'same time as you',
        moon: 'Waning crescent',
        temperature: '19 degrees',
        condition: 'Clear',
      );
      expect(s, 'Dhaka, Thursday 3 December, 8:30 PM, same time as you, waning crescent, 19 degrees, clear.');
    });

    test('TalkBack sentence without weather or moon', () {
      final s = placeSentence(
        name: 'London',
        weekday: DateTime.thursday,
        day: 3,
        month: 12,
        hour: 14,
        minute: 30,
        use24h: true,
        offset: '6 hours behind you',
      );
      expect(s, 'London, Thursday 3 December, 14:30, 6 hours behind you.');
    });

    test('day fraction', () {
      final midnight = DateTime.utc(2026, 12, 2, 18);
      expect(dayFraction(midnight, midnight), 0);
      expect(dayFraction(midnight, midnight.add(const Duration(hours: 12))), closeTo(0.5, 1e-9));
      expect(dayFraction(midnight, midnight.add(const Duration(hours: 30))), 1);
      expect(dayFraction(midnight, midnight.subtract(const Duration(hours: 1))), 0);
    });
  });

  group('contrast', () {
    test('WCAG ratios', () {
      expect(contrastRatio(whiteRgb, Rgb.hex('#000000')), closeTo(21, 0.01));
      expect(contrastRatio(whiteRgb, whiteRgb), closeTo(1, 1e-9));
      // Ink on white is a well-known ~16.9:1.
      expect(contrastRatio(inkRgb, whiteRgb), greaterThan(16));
    });

    test('night sky: white text, no scrim', () {
      final t = textOn(Rgb.hex('#0B1030'));
      expect(t.light, isTrue);
      expect(t.scrim, 0);
    });

    test('bright day sky: ink text, no scrim', () {
      final t = textOn(Rgb.hex('#CFE4F8'));
      expect(t.light, isFalse);
      expect(t.scrim, 0);
    });

    test('mid-tone sky gets a scrim that reaches 4.5:1', () {
      final bg = Rgb.hex('#7A7A7A'); // neither white (4.3:1) nor ink (3.9:1) is enough
      final t = textOn(bg);
      expect(t.scrim, greaterThan(0));
      final veiled = bg.lerp(t.light ? Rgb.hex('#000000') : whiteRgb, t.scrim);
      expect(contrastRatio(t.light ? whiteRgb : inkRgb, veiled), greaterThanOrEqualTo(4.5));
    });

    test('every sky in a full day reaches 4.5:1 with its scrim', () {
      for (var el = -30.0; el <= 60; el += 1) {
        for (final morning in [true, false]) {
          for (final overcast in [0.0, 0.5, 1.0]) {
            final look = lookFor(el, isMorning: morning, overcast: overcast);
            for (final y in [0.15, 0.5, 0.9]) {
              final bg = look.skyAt(y);
              final t = textOn(bg);
              final veiled = bg.lerp(t.light ? Rgb.hex('#000000') : whiteRgb, t.scrim);
              expect(
                contrastRatio(t.light ? whiteRgb : inkRgb, veiled),
                greaterThanOrEqualTo(4.5),
                reason: 'el $el, morning $morning, overcast $overcast, y $y',
              );
            }
          }
        }
      }
    });
  });

  group('lightning', () {
    final stormy = computeFrame(
      utc: DateTime.utc(2026, 12, 3, 6),
      lat: 23.8,
      lon: 90.4,
      fx: WeatherFx.fromCondition(WeatherCondition.thunder),
    ).flashAt;

    test('static renders never flash', () {
      expect(stormy(0), 0);
      expect(stormy(-1), 0);
    });

    test('never more than 3 flashes in any second', () {
      var flashes = 0, maxPerSecond = 0;
      final starts = <double>[];
      var wasOn = false;
      for (var t = 0.001; t < 30; t += 0.001) {
        final on = stormy(t) > 0;
        if (on && !wasOn) starts.add(t);
        wasOn = on;
      }
      for (final s in starts) {
        flashes = starts.where((x) => x >= s && x < s + 1).length;
        if (flashes > maxPerSecond) maxPerSecond = flashes;
      }
      expect(starts, isNotEmpty);
      expect(maxPerSecond, lessThanOrEqualTo(3));
    });
  });
}
