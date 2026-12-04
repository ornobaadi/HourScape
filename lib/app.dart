import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'data/models/settings.dart';
import 'features/clock/clock_page.dart';
import 'features/onboarding/onboarding_page.dart';
import 'features/settings/widget_place_page.dart';
import 'providers.dart';
import 'theme/app_theme.dart';
import 'theme/motion.dart';

class HourScapeApp extends ConsumerWidget {
  const HourScapeApp({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final settings = ref.watch(settingsProvider);
    final configure = ref.watch(widgetConfigureProvider);
    return MaterialApp(
      title: 'HourScape',
      debugShowCheckedModeBanner: false,
      scrollBehavior: const AppScrollBehavior(),
      theme: AppTheme.light(),
      darkTheme: AppTheme.dark(),
      // The user's clock-format and motion choices are applied once here, so
      // every screen reads them from MediaQuery like the system settings.
      builder: (context, child) => MediaQuery(
        data: applySettings(MediaQuery.of(context), settings),
        child: child!,
      ),
      // First run shows onboarding; finishing it flips `onboarded`, which
      // swaps this for the clock. Back from the clock never returns here.
      home: configure != null
          ? WidgetPlacePage(widgetId: configure)
          : settings.onboarded
          ? const ClockPage()
          : const OnboardingPage(),
    );
  }
}

/// Folds app settings into [mq]: an explicit 12/24-hour choice overrides the
/// system's, and "Reduce motion" adds to the system's "Remove animations".
MediaQueryData applySettings(MediaQueryData mq, AppSettings s) => mq.copyWith(
      alwaysUse24HourFormat: switch (s.clockFormat) {
        ClockFormat.system => mq.alwaysUse24HourFormat,
        ClockFormat.h12 => false,
        ClockFormat.h24 => true,
      },
      disableAnimations: mq.disableAnimations || s.reduceMotion,
    );
