/// One hour of forecast.
class HourlyWeather {
  final DateTime timeUtc;
  final double temperatureC;
  final int wmoCode;

  const HourlyWeather({required this.timeUtc, required this.temperatureC, required this.wmoCode});

  WeatherCondition get condition => WeatherCondition.fromWmo(wmoCode);

  factory HourlyWeather.fromJson(Map<String, dynamic> j) => HourlyWeather(
        timeUtc: DateTime.parse(j['at'] as String),
        temperatureC: (j['t'] as num).toDouble(),
        wmoCode: (j['code'] as num).toInt(),
      );

  Map<String, dynamic> toJson() => {'at': timeUtc.toIso8601String(), 't': temperatureC, 'code': wmoCode};
}

/// Current conditions for one city (provider-agnostic), plus the next hours.
class WeatherNow {
  final double temperatureC;
  final int wmoCode; // WMO weather interpretation code
  final double cloudCover; // 0..1
  final double precipitationMm; // last hour
  final double windKph;
  final DateTime fetchedAt;

  /// The coming hours (up to 12), oldest first. Empty if unknown.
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
