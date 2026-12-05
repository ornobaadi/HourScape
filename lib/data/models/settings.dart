/// User preferences. Pure Dart; stored as JSON by SettingsRepository.
library;

enum ClockFormat { system, h12, h24 }

enum TempUnit { celsius, fahrenheit }

class AppSettings {
  final ClockFormat clockFormat;
  final TempUnit tempUnit;

  /// Turns off ambient animation even when the phone's own
  /// "Remove animations" setting is off (design.md §8).
  final bool reduceMotion;

  /// False until the first-run flow has been finished or skipped.
  final bool onboarded;

  /// True once the user has dragged through time (hides the hint).
  final bool scrubHintSeen;

  const AppSettings({
    this.clockFormat = ClockFormat.system,
    this.tempUnit = TempUnit.celsius,
    this.reduceMotion = false,
    this.onboarded = false,
    this.scrubHintSeen = false,
  });

  AppSettings copyWith({
    ClockFormat? clockFormat,
    TempUnit? tempUnit,
    bool? reduceMotion,
    bool? onboarded,
    bool? scrubHintSeen,
  }) =>
      AppSettings(
        clockFormat: clockFormat ?? this.clockFormat,
        tempUnit: tempUnit ?? this.tempUnit,
        reduceMotion: reduceMotion ?? this.reduceMotion,
        onboarded: onboarded ?? this.onboarded,
        scrubHintSeen: scrubHintSeen ?? this.scrubHintSeen,
      );

  Map<String, dynamic> toJson() => {
        'clock': clockFormat.name,
        'temp': tempUnit.name,
        'motion': reduceMotion,
        'onboarded': onboarded,
        'scrubHint': scrubHintSeen,
      };

  /// Unknown or missing values fall back to defaults, so old or partial
  /// JSON never breaks startup.
  factory AppSettings.fromJson(Map<String, dynamic> j) {
    T pick<T extends Enum>(List<T> values, Object? name, T fallback) =>
        values.where((v) => v.name == name).firstOrNull ?? fallback;
    return AppSettings(
      clockFormat: pick(ClockFormat.values, j['clock'], ClockFormat.system),
      tempUnit: pick(TempUnit.values, j['temp'], TempUnit.celsius),
      reduceMotion: j['motion'] == true,
      onboarded: j['onboarded'] == true,
      scrubHintSeen: j['scrubHint'] == true,
    );
  }

  @override
  bool operator ==(Object other) =>
      other is AppSettings &&
      other.clockFormat == clockFormat &&
      other.tempUnit == tempUnit &&
      other.reduceMotion == reduceMotion &&
      other.onboarded == onboarded &&
      other.scrubHintSeen == scrubHintSeen;

  @override
  int get hashCode => Object.hash(clockFormat, tempUnit, reduceMotion, onboarded, scrubHintSeen);
}

/// "19°" in the chosen unit (rounded).
String formatTemp(double celsius, TempUnit unit) {
  final v = unit == TempUnit.celsius ? celsius : celsius * 9 / 5 + 32;
  return '${v.round()}°';
}

/// Spoken form: "19 degrees".
String spokenTemp(double celsius, TempUnit unit) {
  final v = unit == TempUnit.celsius ? celsius : celsius * 9 / 5 + 32;
  return '${v.round()} degrees';
}

/// Wind in the unit that goes with the temperature: "12 km/h", or "7 mph"
/// with °F.
String formatWind(double kph, TempUnit unit) =>
    unit == TempUnit.fahrenheit ? '${(kph / 1.609344).round()} mph' : '${kph.round()} km/h';

/// Rain or snow in the last hour: "None", "0.4 mm", or "0.02 in" with °F.
String formatPrecip(double mm, TempUnit unit) {
  if (mm < 0.05) return 'None';
  return unit == TempUnit.fahrenheit ? '${(mm / 25.4).toStringAsFixed(2)} in' : '${mm.toStringAsFixed(1)} mm';
}
