import 'time_format.dart';

/// The words on a shared sky card: the place, where it is, and one line for
/// the moment ("4:18 AM · Light rain · 19°"). Pure, so it is tested alone.
typedef ShareCardText = ({String place, String region, String line, String caption});

ShareCardText shareCardText({
  required String name,
  required String country,
  String? admin,
  required int hour,
  required int minute,
  required bool use24h,
  String? condition,
  String? temperature,
}) {
  final hm = clockLabel(hour, minute, use24h: use24h);
  final time = use24h ? hm : '$hm ${amPm(hour)}';
  final region = [?admin, country].where((s) => s.isNotEmpty).join(', ');
  return (
    place: name,
    region: region,
    line: [time, ?condition, ?temperature].join(' · '),
    caption: 'The sky over $name right now, $time.',
  );
}
