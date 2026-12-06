import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:home_widget/home_widget.dart';
import 'package:timezone/data/latest_all.dart' as tzdata;

import 'app.dart';
import 'data/settings/settings_repository.dart';
import 'engine/scene_assets.dart';
import 'features/onboarding/onboarding_page.dart';
import 'providers.dart';
import 'widgets_sync/widget_sync.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  // Draw behind the status and navigation bars; each screen keeps its text
  // and buttons inside the safe area (design.md §10, Android).
  SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge);
  tzdata.initializeTimeZones();
  final settings = await SettingsRepository().load();
  // The welcome screen opens on Paris: decode its layers while the rest of
  // start-up runs, so the time-lapse is there on the first frame.
  if (!settings.onboarded) SceneAssets.preload(OnboardingPage.welcomeLandmark);
  await WidgetSync.init();
  // P2-04: opened by the launcher to choose a widget's place.
  int? configure;
  if (Platform.isAndroid) {
    try {
      configure = int.tryParse(await HomeWidget.initiallyLaunchedFromHomeWidgetConfigure() ?? '');
    } catch (_) {}
  }
  runApp(
    ProviderScope(
      overrides: [
        initialSettingsProvider.overrideWithValue(settings),
        widgetConfigureProvider.overrideWithValue(configure),
      ],
      child: const HourScapeApp(),
    ),
  );
}
