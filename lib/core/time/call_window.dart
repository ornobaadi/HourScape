import '../../data/models/city.dart';
import 'city_time.dart';
import 'time_format.dart';

/// "Good time to call" (PRD F6, P2-07): the hours when every place is awake.
///
/// Awake is 08:00 to 22:00 local time: late enough that nobody is woken,
/// early enough that nobody is in bed. Checked on a 15-minute grid in each
/// place's own time zone, so DST changes and half-hour offsets just work.
const awakeFrom = 8;
const awakeUntil = 22;
const _step = Duration(minutes: 15);

typedef Span = ({DateTime start, DateTime end});

bool isAwake(DateTime local) => local.hour >= awakeFrom && local.hour < awakeUntil;

/// Spans of [from, to) (UTC) when every place in [places] is awake.
List<Span> sharedAwake(List<City> places, DateTime from, DateTime to) {
  if (places.isEmpty) return const [];
  // Start on the grid so span edges land on :00/:15/:30/:45.
  final ms = _step.inMilliseconds;
  var t = DateTime.fromMillisecondsSinceEpoch((from.millisecondsSinceEpoch ~/ ms) * ms, isUtc: true);
  final out = <Span>[];
  DateTime? open;
  for (; t.isBefore(to); t = t.add(_step)) {
    final ok = places.every((c) => isAwake(cityTime(c, t)));
    if (ok && open == null) open = t.isBefore(from) ? from : t;
    if (!ok && open != null) {
      out.add((start: open, end: t));
      open = null;
    }
  }
  if (open != null) out.add((start: open, end: to));
  return out;
}

/// "2h 15m", "45m", "3h".
String hoursMinutes(Duration d) {
  final m = (d.inSeconds / 60).ceil();
  final h = m ~/ 60, r = m % 60;
  if (h == 0) return '${r}m';
  return r == 0 ? '${h}h' : '${h}h ${r}m';
}

/// "London", "London and Tokyo", "London, Tokyo and Lima", "London, Tokyo and 3 more".
String nameList(List<String> names) {
  if (names.length <= 1) return names.join();
  if (names.length <= 3) return '${names.sublist(0, names.length - 1).join(', ')} and ${names.last}';
  return '${names.take(2).join(', ')} and ${names.length - 2} more';
}

/// One line for the ruler at time [at] (UTC), seen from [focus]. Null with
/// fewer than two places.
String? callSuggestion({
  required City focus,
  required List<City> places,
  required List<Span> spans,
  required DateTime at,
  required bool use24h,
}) {
  final others = [for (final c in places) if (c != focus) c.name];
  if (others.isEmpty) return null;
  final who = nameList(others);
  for (final s in spans) {
    if (!at.isBefore(s.start) && at.isBefore(s.end)) {
      return 'Good time to call $who · ${hoursMinutes(s.end.difference(at))} left';
    }
    if (s.start.isAfter(at)) {
      final local = cityTime(focus, s.start);
      final hm = clockLabel(local.hour, local.minute, use24h: use24h);
      final time = use24h ? hm : '$hm ${amPm(local.hour)}';
      return 'Good time to call $who in ${hoursMinutes(s.start.difference(at))} ($time in ${focus.name})';
    }
  }
  return 'No hours when everyone is awake in the next few days';
}
