import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/engine/scene_frame.dart';

/// Start times of passes over [seconds] of animation, sampled every 50 ms.
List<double> _starts(SkyPass? Function(double t, int seed) at, double seconds, {int seed = 5}) {
  final starts = <double>[];
  var on = false;
  for (var t = 0.05; t < seconds; t += 0.05) {
    final now = at(t, seed) != null;
    if (now && !on) starts.add(t);
    on = now;
  }
  return starts;
}

void main() {
  // Dhaka, 3 Dec 2026. Sunrise is about 00:30 UTC (06:30 local).
  const lat = 23.81, lon = 90.41;
  SceneFrame at(int h, int m) => computeFrame(utc: DateTime.utc(2026, 12, 3, h, m), lat: lat, lon: lon);

  group('what is on', () {
    test('clear night: twinkle, shooting stars and planes; no birds or shafts', () {
      final f = at(18, 0); // midnight in Dhaka
      expect(f.hasTwinkle, isTrue);
      expect(f.hasShootingStars, isTrue);
      expect(f.hasAircraft, isTrue);
      expect(f.hasBirds, isFalse);
      expect(f.shafts, 0);
    });

    test('just after sunrise: birds and light shafts; no stars', () {
      final f = at(0, 55);
      expect(f.sun.elevation, inInclusiveRange(0, 8));
      expect(f.hasBirds, isTrue);
      expect(f.shafts, greaterThan(0));
      expect(f.hasShootingStars, isFalse);
    });

    test('midday: nothing ambient', () {
      final f = at(6, 0);
      expect(f.hasAmbient, isFalse);
      expect(f.shafts, 0);
    });
  });

  group('schedules', () {
    test('static renders never show a moving thing', () {
      expect(shootingStarAt(0, 1), isNull);
      expect(birdsAt(0, 1), isNull);
      expect(aircraftAt(0, 1), isNull);
    });

    test('one shooting star per 30 s, 8 to 52 s apart', () {
      final starts = _starts(shootingStarAt, 600);
      expect(starts.length, 20);
      for (var i = 1; i < starts.length; i++) {
        expect(starts[i] - starts[i - 1], inInclusiveRange(8, 52));
      }
    });

    test('birds cross once per 50 s, planes once per 4 min', () {
      expect(_starts(birdsAt, 500).length, 10);
      expect(_starts(aircraftAt, 2400).length, 10);
    });

    test('places get different timing; the same place the same', () {
      expect(
        _starts(shootingStarAt, 300, seed: ambientSeed('dhaka-bd')),
        _starts(shootingStarAt, 300, seed: ambientSeed('dhaka-bd')),
      );
      expect(
        _starts(shootingStarAt, 300, seed: ambientSeed('dhaka-bd')),
        isNot(_starts(shootingStarAt, 300, seed: ambientSeed('london-gb'))),
      );
    });

    test('progress runs 0 to 1 inside the sky', () {
      for (var t = 0.05; t < 300; t += 0.5) {
        final s = shootingStarAt(t, 3);
        if (s == null) continue;
        expect(s.p, inInclusiveRange(0, 1));
        expect(s.x, inInclusiveRange(0.15, 0.75));
        expect(s.y, inInclusiveRange(0.05, 0.27));
      }
    });
  });

  group('sky showcase (developer option)', () {
    tearDown(() => ambientShowcase = false);

    test('turns every effect on, even at midday', () {
      final f = at(6, 0);
      expect(f.hasAmbient, isFalse);
      ambientShowcase = true;
      expect(f.hasTwinkle && f.hasShootingStars && f.hasBirds && f.hasAircraft, isTrue);
    });

    test('passes come far more often', () {
      final normal = _starts(shootingStarAt, 120).length;
      ambientShowcase = true;
      expect(_starts(shootingStarAt, 120).length, greaterThanOrEqualTo(normal * 4));
      expect(_starts(birdsAt, 120).length, greaterThanOrEqualTo(5));
      expect(_starts(aircraftAt, 300).length, greaterThanOrEqualTo(4));
    });
  });
}
