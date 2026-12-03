/// Pure formatting helpers (no Flutter, no packages) so they're easy to test.
library;

String twoDigits(int n) => n.toString().padLeft(2, '0');

/// "5h 30m ahead", "2h behind", "Same time".
String offsetLabel(Duration cityOffset, Duration localOffset) {
  final diff = cityOffset - localOffset;
  if (diff == Duration.zero) return 'Same time';
  final mins = diff.inMinutes.abs();
  final h = mins ~/ 60, m = mins % 60;
  final amount = m == 0 ? '${h}h' : (h == 0 ? '${m}m' : '${h}h ${m}m');
  return '$amount ${diff.isNegative ? 'behind' : 'ahead'}';
}

/// "UTC+6", "UTC-3:30", "UTC".
String utcLabel(Duration offset) {
  if (offset == Duration.zero) return 'UTC';
  final mins = offset.inMinutes.abs();
  final sign = offset.isNegative ? '-' : '+';
  final h = mins ~/ 60, m = mins % 60;
  return m == 0 ? 'UTC$sign$h' : 'UTC$sign$h:${twoDigits(m)}';
}

/// "-7:36" style countdown shown next to the clock (time until/since an event).
String signedHm(Duration d) {
  final mins = d.inMinutes.abs();
  final s = d.isNegative ? '-' : '+';
  return '$s${mins ~/ 60}:${twoDigits(mins % 60)}';
}

const weekdayNames = [
  'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday',
];
const monthNames = [
  'January', 'February', 'March', 'April', 'May', 'June', 'July',
  'August', 'September', 'October', 'November', 'December',
];

/// "20:30" or "8:30" (12-hour, no leading zero). The AM/PM marker is separate
/// so the UI can set it smaller; see [amPm].
String clockLabel(int hour, int minute, {required bool use24h}) {
  if (use24h) return '${twoDigits(hour)}:${twoDigits(minute)}';
  final h = hour % 12 == 0 ? 12 : hour % 12;
  return '$h:${twoDigits(minute)}';
}

String amPm(int hour) => hour < 12 ? 'AM' : 'PM';

/// Spoken form of the offset: "same time as you", "6 hours behind you",
/// "5 hours 45 minutes ahead of you", "15 minutes behind you".
String offsetPhrase(Duration cityOffset, Duration localOffset) {
  final diff = cityOffset - localOffset;
  if (diff == Duration.zero) return 'same time as you';
  final mins = diff.inMinutes.abs();
  final h = mins ~/ 60, m = mins % 60;
  String unit(int n, String one) => '$n $one${n == 1 ? '' : 's'}';
  final parts = [if (h > 0) unit(h, 'hour'), if (m > 0) unit(m, 'minute')];
  return diff.isNegative ? '${parts.join(' ')} behind you' : '${parts.join(' ')} ahead of you';
}

/// The one sentence TalkBack reads for a place page (design.md §9), e.g.
/// "Dhaka, Thursday 3 December, 8:30 PM, same time as you, waning crescent,
/// 19 degrees, clear."
String placeSentence({
  required String name,
  required int weekday, // DateTime.monday..sunday
  required int day,
  required int month,
  required int hour,
  required int minute,
  required bool use24h,
  required String offset, // from offsetPhrase
  String? moon,
  String? temperature, // already spoken, e.g. "19 degrees"
  String? condition,
  String? travel, // time-ruler offset, e.g. "3 h ago"
}) {
  final time = use24h
      ? clockLabel(hour, minute, use24h: true)
      : '${clockLabel(hour, minute, use24h: false)} ${amPm(hour)}';
  final parts = <String>[
    if (travel != null) 'Time travel, $travel',
    name,
    '${weekdayNames[weekday - 1]} $day ${monthNames[month - 1]}',
    time,
    offset,
    if (moon != null) moon.toLowerCase(),
    ?temperature,
    if (condition != null) condition.toLowerCase(),
  ];
  return '${parts.join(', ')}.';
}

/// Position of [t] within the local day that starts at [midnightUtc], 0..1.
double dayFraction(DateTime midnightUtc, DateTime t) =>
    (t.difference(midnightUtc).inSeconds / Duration.secondsPerDay).clamp(0.0, 1.0);

/// Time-ruler offset for people: "Now", "3 h 15 min ago", "In 45 min".
String travelLabel(Duration d) {
  if (d == Duration.zero) return 'Now';
  final mins = d.inMinutes.abs();
  final h = mins ~/ 60, m = mins % 60;
  final amount = [if (h > 0) '$h h', if (m > 0) '$m min'].join(' ');
  return d.isNegative ? '$amount ago' : 'In $amount';
}
