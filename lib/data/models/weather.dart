/// One hour of observed (past) or forecast (future) weather.
class HourlyWeather {
  final DateTime timeUtc;
  final double temperatureC;
  final int wmoCode;

  /// 0..1; null in caches written before it was stored.
  final double? cloudCover;

  const HourlyWeather({required this.timeUtc, required this.temperatureC, required this.wmoCode, this.cloudCover});

  WeatherCondition get condition => WeatherCondition.fromWmo(wmoCode);

  WeatherFx get fx => WeatherFx.fromCondition(condition, cloudCover: cloudCover);

  factory HourlyWeather.fromJson(Map<String, dynamic> j) => HourlyWeather(
        timeUtc: DateTime.parse(j['at'] as String),
        temperatureC: (j['t'] as num).toDouble(),
        wmoCode: (j['code'] as num).toInt(),
        cloudCover: (j['cc'] as num?)?.toDouble(),
      );

  Map<String, dynamic> toJson() => {
        'at': timeUtc.toIso8601String(),
        't': temperatureC,
        'code': wmoCode,
        if (cloudCover != null) 'cc': cloudCover,
      };
}

/// The weather at one moment, interpolated between hourly values so the
/// scene changes smoothly while the user drags through time.
class WeatherMoment {
  final double temperatureC;
  final WeatherCondition condition;
  final WeatherFx fx;

  const WeatherMoment({required this.temperatureC, required this.condition, required this.fx});
}

/// Current conditions for one city (provider-agnostic), plus the next hours.
class WeatherNow {
  final double temperatureC;
  final int wmoCode; // WMO weather interpretation code
  final double cloudCover; // 0..1
  final double precipitationMm; // last hour
  final double windKph;
  final DateTime fetchedAt;

  /// Hourly values from about a day ago to about three days ahead, oldest
  /// first. Empty if unknown.
  final List<HourlyWeather> hourly;

  const WeatherNow({
    required this.temperatureC,
    required this.wmoCode,
    required this.cloudCover,
    required this.precipitationMm,
    required this.windKph,
    required this.fetchedAt,
    this.hourly = const [],
  });

  WeatherCondition get condition => WeatherCondition.fromWmo(wmoCode);

  /// Visual effect strengths the scene engine understands.
  WeatherFx get fx => WeatherFx.fromCondition(condition, cloudCover: cloudCover);

  bool isStale(DateTime now, {Duration maxAge = const Duration(minutes: 30)}) =>
      now.difference(fetchedAt) > maxAge;

  /// Weather at [utc]: the live conditions within 30 minutes of when they
  /// were fetched, otherwise interpolated from the hourly values. Null when
  /// [utc] is outside the hourly range by more than an hour.
  WeatherMoment? at(DateTime utc) {
    final live = WeatherMoment(temperatureC: temperatureC, condition: condition, fx: fx);
    if (utc.difference(fetchedAt).abs() <= const Duration(minutes: 30) || hourly.isEmpty) {
      return utc.difference(fetchedAt).abs() <= const Duration(hours: 1) ? live : null;
    }
    final first = hourly.first.timeUtc, last = hourly.last.timeUtc;
    if (utc.isBefore(first.subtract(const Duration(hours: 1))) || utc.isAfter(last.add(const Duration(hours: 1)))) {
      return null;
    }
    var i = 0;
    while (i < hourly.length - 1 && !hourly[i + 1].timeUtc.isAfter(utc)) {
      i++;
    }
    final a = hourly[i];
    final b = i + 1 < hourly.length ? hourly[i + 1] : a;
    final span = b.timeUtc.difference(a.timeUtc).inSeconds;
    final t = span <= 0 ? 0.0 : (utc.difference(a.timeUtc).inSeconds / span).clamp(0.0, 1.0);
    return WeatherMoment(
      temperatureC: a.temperatureC + (b.temperatureC - a.temperatureC) * t,
      condition: t < 0.5 ? a.condition : b.condition,
      fx: WeatherFx.lerp(a.fx, b.fx, t),
    );
  }

  factory WeatherNow.fromJson(Map<String, dynamic> j) => WeatherNow(
        temperatureC: (j['t'] as num).toDouble(),
        wmoCode: (j['code'] as num).toInt(),
        cloudCover: (j['cloud'] as num).toDouble(),
        precipitationMm: (j['precip'] as num).toDouble(),
        windKph: (j['wind'] as num).toDouble(),
        fetchedAt: DateTime.parse(j['at'] as String),
        hourly: [
          for (final h in (j['h'] as List?) ?? const [])
            HourlyWeather.fromJson((h as Map).cast<String, dynamic>()),
        ],
      );

  Map<String, dynamic> toJson() => {
        't': temperatureC,
        'code': wmoCode,
        'cloud': cloudCover,
        'precip': precipitationMm,
        'wind': windKph,
        'at': fetchedAt.toIso8601String(),
        if (hourly.isNotEmpty) 'h': [for (final h in hourly) h.toJson()],
      };
}

enum WeatherCondition {
  clear('Clear'),
  partlyCloudy('Partly cloudy'),
  cloudy('Cloudy'),
  fog('Fog'),
  drizzle('Drizzle'),
  rain('Rain'),
  heavyRain('Heavy rain'),
  snow('Snow'),
  thunder('Thunderstorm');

  final String label;
  const WeatherCondition(this.label);

  /// https://open-meteo.com/en/docs (WMO code table)
  static WeatherCondition fromWmo(int c) {
    if (c == 0) return clear;
    if (c == 1 || c == 2) return partlyCloudy;
    if (c == 3) return cloudy;
    if (c == 45 || c == 48) return fog;
    if (c >= 51 && c <= 57) return drizzle;
    if (c == 61 || c == 63 || c == 66 || c == 80 || c == 81) return rain;
    if (c == 65 || c == 67 || c == 82) return heavyRain;
    if ((c >= 71 && c <= 77) || c == 85 || c == 86) return snow;
    if (c >= 95) return thunder;
    return cloudy;
  }
}

/// Effect strengths, all 0..1. Kept separate from WeatherCondition so the
/// Scene Lab can dial effects directly.
class WeatherFx {
  final double cloud;
  final double rain;
  final double snow;
  final double fog;
  final bool thunder;

  const WeatherFx({
    this.cloud = 0,
    this.rain = 0,
    this.snow = 0,
    this.fog = 0,
    this.thunder = false,
  });

  static const none = WeatherFx();

  /// Blends two effect sets (thunder switches at the midpoint).
  static WeatherFx lerp(WeatherFx a, WeatherFx b, double t) {
    double l(double x, double y) => x + (y - x) * t;
    return WeatherFx(
      cloud: l(a.cloud, b.cloud),
      rain: l(a.rain, b.rain),
      snow: l(a.snow, b.snow),
      fog: l(a.fog, b.fog),
      thunder: t < 0.5 ? a.thunder : b.thunder,
    );
  }

  @override
  bool operator ==(Object other) =>
      other is WeatherFx &&
      other.cloud == cloud &&
      other.rain == rain &&
      other.snow == snow &&
      other.fog == fog &&
      other.thunder == thunder;

  @override
  int get hashCode => Object.hash(cloud, rain, snow, fog, thunder);

  /// How much to grey/flatten the scene.
  double get overcast => (cloud * 0.6 + rain * 0.3 + fog * 0.3).clamp(0.0, 1.0);

  factory WeatherFx.fromCondition(WeatherCondition c, {double? cloudCover}) {
    final cc = cloudCover;
    switch (c) {
      case WeatherCondition.clear:
        return WeatherFx(cloud: (cc ?? 0.05).clamp(0.0, 0.2));
      case WeatherCondition.partlyCloudy:
        return WeatherFx(cloud: cc ?? 0.4);
      case WeatherCondition.cloudy:
        return WeatherFx(cloud: cc ?? 0.9);
      case WeatherCondition.fog:
        return const WeatherFx(cloud: 0.7, fog: 0.9);
      case WeatherCondition.drizzle:
        return const WeatherFx(cloud: 0.85, rain: 0.3);
      case WeatherCondition.rain:
        return const WeatherFx(cloud: 0.95, rain: 0.65);
      case WeatherCondition.heavyRain:
        return const WeatherFx(cloud: 1, rain: 1, fog: 0.2);
      case WeatherCondition.snow:
        return const WeatherFx(cloud: 0.9, snow: 0.8);
      case WeatherCondition.thunder:
        return const WeatherFx(cloud: 1, rain: 0.9, thunder: true);
    }
  }
}

/// The lowest and highest hourly temperature in the 24 hours from
/// [midnightUtc] (a place's local midnight), or null if no hours fall in it.
({double low, double high})? dayRange(List<HourlyWeather> hourly, DateTime midnightUtc) {
  final end = midnightUtc.add(const Duration(hours: 24));
  double? low, high;
  for (final h in hourly) {
    if (h.timeUtc.isBefore(midnightUtc) || !h.timeUtc.isBefore(end)) continue;
    low = low == null || h.temperatureC < low ? h.temperatureC : low;
    high = high == null || h.temperatureC > high ? h.temperatureC : high;
  }
  return low == null ? null : (low: low, high: high!);
}
