/// A reminder at a wall-clock time in a place (P3-06): "9:00 in London",
/// once or every day. The time follows that place's clock, including its
/// daylight-saving changes.
class Reminder {
  const Reminder({
    required this.id,
    required this.cityId,
    required this.cityName,
    required this.timezone,
    required this.hour,
    required this.minute,
    this.label = '',
    this.daily = false,
    this.enabled = true,
    this.onceUtc,
  });

  /// Also the notification id, so it fits in 31 bits.
  final int id;
  final String cityId;
  final String cityName;

  /// IANA zone of the place, e.g. "Europe/London".
  final String timezone;
  final int hour;
  final int minute;
  final String label;
  final bool daily;
  final bool enabled;

  /// When a one-off reminder fires (UTC); null for daily ones.
  final DateTime? onceUtc;

  Reminder copyWith({int? hour, int? minute, String? label, bool? daily, bool? enabled, DateTime? onceUtc}) => Reminder(
    id: id,
    cityId: cityId,
    cityName: cityName,
    timezone: timezone,
    hour: hour ?? this.hour,
    minute: minute ?? this.minute,
    label: label ?? this.label,
    daily: daily ?? this.daily,
    enabled: enabled ?? this.enabled,
    onceUtc: daily ?? this.daily ? null : (onceUtc ?? this.onceUtc),
  );

  /// A one-off reminder whose time has passed.
  bool isPast(DateTime nowUtc) => !daily && onceUtc != null && !onceUtc!.isAfter(nowUtc);

  Map<String, dynamic> toJson() => {
    'id': id,
    'city': cityId,
    'name': cityName,
    'tz': timezone,
    'h': hour,
    'm': minute,
    if (label.isNotEmpty) 'label': label,
    'daily': daily,
    'on': enabled,
    if (onceUtc != null) 'once': onceUtc!.toIso8601String(),
  };

  factory Reminder.fromJson(Map<String, dynamic> j) => Reminder(
    id: j['id'] as int,
    cityId: j['city'] as String,
    cityName: j['name'] as String,
    timezone: j['tz'] as String,
    hour: j['h'] as int,
    minute: j['m'] as int,
    label: j['label'] as String? ?? '',
    daily: j['daily'] as bool? ?? false,
    enabled: j['on'] as bool? ?? true,
    onceUtc: j['once'] == null ? null : DateTime.parse(j['once'] as String).toUtc(),
  );

  /// A fresh 31-bit id from the clock.
  static int newId(DateTime now) => (now.microsecondsSinceEpoch ~/ 1000) % 0x7fffffff;
}
