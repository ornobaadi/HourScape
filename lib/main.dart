import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:timezone/data/latest_10y.dart' as tzdata;

import 'app.dart';
import 'data/settings/settings_repository.dart';
import 'providers.dart';
import 'widgets_sync/widget_sync.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  // Draw behind the status and navigation bars; each screen keeps its text
  // and buttons inside the safe area (design.md §10, Android).
  SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge);
  tzdata.initializeTimeZones();
  final settings = await SettingsRepository().load();
  await WidgetSync.init();
  runApp(
    ProviderScope(
      overrides: [initialSettingsProvider.overrideWithValue(settings)],
      child: const HourScapeApp(),
    ),
  );
}
