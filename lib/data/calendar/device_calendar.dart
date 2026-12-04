import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

/// An event from the phone's calendar (read-only, P3-04).
class CalendarEvent {
  const CalendarEvent({
    required this.title,
    required this.startUtc,
    required this.endUtc,
    this.allDay = false,
    this.color,
    this.calendar = '',
  });

  final String title;
  final DateTime startUtc;
  final DateTime endUtc;
  final bool allDay;

  /// ARGB from the calendar, if any.
  final int? color;
  final String calendar;

  bool overlaps(DateTime from, DateTime to) => startUtc.isBefore(to) && endUtc.isAfter(from);

  factory CalendarEvent.fromMap(Map<dynamic, dynamic> m) => CalendarEvent(
    title: (m['title'] as String?)?.trim().isNotEmpty == true ? (m['title'] as String).trim() : '(No title)',
    startUtc: DateTime.fromMillisecondsSinceEpoch((m['start'] as num).toInt(), isUtc: true),
    endUtc: DateTime.fromMillisecondsSinceEpoch((m['end'] as num).toInt(), isUtc: true),
    allDay: m['allDay'] as bool? ?? false,
    color: (m['color'] as num?)?.toInt(),
    calendar: m['calendar'] as String? ?? '',
  );
}

/// The `hourscape/calendar` channel in MainActivity.kt. Off Android it
/// reports no access and no events.
class DeviceCalendar {
  DeviceCalendar._();

  static const _channel = MethodChannel('hourscape/calendar');
  static bool get _supported => !kIsWeb && Platform.isAndroid;

  static Future<bool> hasAccess() async {
    if (!_supported) return false;
    try {
      return await _channel.invokeMethod<bool>('status') ?? false;
    } catch (_) {
      return false;
    }
  }

  /// Shows Android's permission prompt. Call from a tap.
  static Future<bool> requestAccess() async {
    if (!_supported) return false;
    try {
      return await _channel.invokeMethod<bool>('request') ?? false;
    } catch (_) {
      return false;
    }
  }

  static Future<List<CalendarEvent>> events(DateTime fromUtc, DateTime toUtc) async {
    if (!_supported) return const [];
    try {
      final raw = await _channel.invokeMethod<List<dynamic>>('events', {
        'start': fromUtc.millisecondsSinceEpoch,
        'end': toUtc.millisecondsSinceEpoch,
      });
      return [for (final m in raw ?? const []) CalendarEvent.fromMap(m as Map)];
    } catch (e) {
      debugPrint('Calendar: $e');
      return const [];
    }
  }
}
