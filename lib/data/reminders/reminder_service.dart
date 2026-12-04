import 'dart:convert';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:timezone/timezone.dart' as tz;

import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../models/reminder.dart';

/// Stores reminders (SharedPreferences) and schedules them as notifications
/// in each place's own time zone (P3-06). Notifications are Android only;
/// elsewhere (tests) scheduling is a no-op.
///
/// Exact timing needs Android's "Alarms & reminders" access; without it the
/// notification is inexact and can arrive a few minutes late. We never send
/// the user to that settings screen unasked (Play's exact-alarm policy).
class ReminderService {
  ReminderService._();
  static final instance = ReminderService._();

  static const _key = 'reminders_v1';
  final _plugin = FlutterLocalNotificationsPlugin();
  bool _ready = false;

  bool get _supported => !kIsWeb && Platform.isAndroid;

  AndroidFlutterLocalNotificationsPlugin? get _android =>
      _plugin.resolvePlatformSpecificImplementation<AndroidFlutterLocalNotificationsPlugin>();

  Future<void> init() async {
    if (!_supported || _ready) return;
    try {
      await _plugin.initialize(
        settings: const InitializationSettings(android: AndroidInitializationSettings('ic_stat_hourscape')),
      );
      _ready = true;
    } catch (e) {
      debugPrint('Reminders: init failed: $e');
    }
  }

  Future<List<Reminder>> load() async {
    final prefs = await SharedPreferences.getInstance();
    final raw = prefs.getString(_key);
    if (raw == null) return const [];
    try {
      return [for (final j in jsonDecode(raw) as List) Reminder.fromJson(j as Map<String, dynamic>)];
    } catch (_) {
      return const [];
    }
  }

  Future<void> save(List<Reminder> list) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(_key, jsonEncode([for (final r in list) r.toJson()]));
  }

  /// Asks for the notification permission (Android 13+). Call from a tap.
  Future<bool> requestPermission() async {
    if (!_supported) return true;
    await init();
    return await _android?.requestNotificationsPermission() ?? true;
  }

  /// False when Android will deliver reminders inexactly.
  Future<bool> canBeExact() async {
    if (!_supported) return true;
    await init();
    return await _android?.canScheduleExactNotifications() ?? false;
  }

  /// (Re)schedules [r], or cancels it when disabled or past.
  Future<void> schedule(Reminder r) async {
    if (!_supported) return;
    await init();
    if (!_ready) return;
    await _plugin.cancel(id: r.id);
    final now = DateTime.now().toUtc();
    if (!r.enabled || r.isPast(now)) return;
    final loc = locationFor(r.timezone);
    final utc = r.daily ? nextWallTime(r.timezone, r.hour, r.minute, now) : r.onceUtc!;
    final when = tz.TZDateTime.from(utc, loc);
    final hm = clockLabel(r.hour, r.minute, use24h: true);
    try {
      await _plugin.zonedSchedule(
        id: r.id,
        scheduledDate: when,
        title: '$hm in ${r.cityName}',
        body: r.label.isEmpty ? 'Your HourScape reminder' : r.label,
        notificationDetails: const NotificationDetails(
          android: AndroidNotificationDetails(
            'reminders',
            'Reminders',
            channelDescription: 'Reminders you set in a place\'s time',
            importance: Importance.high,
            priority: Priority.high,
            category: AndroidNotificationCategory.reminder,
          ),
        ),
        androidScheduleMode: await canBeExact()
            ? AndroidScheduleMode.exactAllowWhileIdle
            : AndroidScheduleMode.inexactAllowWhileIdle,
        // Daily: repeat at this wall-clock time in the place's own zone.
        matchDateTimeComponents: r.daily ? DateTimeComponents.time : null,
      );
    } catch (e) {
      debugPrint('Reminders: could not schedule ${r.id}: $e');
    }
  }

  Future<void> cancel(int id) async {
    if (!_supported) return;
    await init();
    if (_ready) await _plugin.cancel(id: id);
  }
}
