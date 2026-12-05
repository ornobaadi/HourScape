import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'motion.dart';

/// Design tokens. Source of truth: docs/design.md §4, §5 and §10.
///
/// One cool neutral family plus one accent (lamplight). The sky behind the
/// clock is content and is drawn by the scene engine, not themed here.
abstract final class AppColors {
  // Dark chrome (default).
  static const night = Color(0xFF0E1220);
  static const surface = Color(0xFF12162A);
  static const raised = Color(0xFF1A2036);
  static const line = Color(0xFF232A45);
  static const muted = Color(0xFFA4ADBD); // 8.6:1 on night
  static const text = Color(0xFFE2E6EE);

  // Light chrome.
  static const offWhite = Color(0xFFEEF1F6);
  static const raisedLight = Color(0xFFE2E6EE);
  static const lineLight = Color(0xFFD3D8E2);
  static const mutedLight = Color(0xFF4A5266); // 7.0:1 on offWhite
  static const ink = Color(0xFF1B1D22);

  /// The one accent: window-glow colour from the art.
  static const accent = Color(0xFFFFC878);

  /// Text over sky. Secondary colours are fixed values, not opacity steps,
  /// so they keep 4.5:1 over bright skies (design.md §5).
  static const onDarkSky = Colors.white;
  static const onDarkSky2 = Color(0xD9FFFFFF); // white 85%
  static const onLightSky = ink;
  static const onLightSky2 = Color(0xE61B1D22); // ink 90%
}

abstract final class AppSpace {
  static const xs = 4.0;
  static const s = 8.0;
  static const m = 16.0;
  static const l = 24.0;
  static const xl = 32.0;

  /// Screen margin: 16 dp on phones, 24 dp from the 600 dp breakpoint.
  static double margin(double width) => width >= AppBreakpoints.twoPane ? l : m;
}

abstract final class AppRadius {
  static const card = 20.0;
  static const sheet = 28.0;
  static const widget = 24.0;
  static const pill = 999.0;
}

abstract final class AppBreakpoints {
  /// From this window width up, the clock shows the scene and places side by side.
  static const twoPane = 600.0;
}

abstract final class AppFonts {
  /// The clock, place names and screen titles: Gabarito (Google Fonts, OFL),
  /// a friendly geometric sans; Regular for the big clock (it has no Light),
  /// Medium/SemiBold for names.
  static const display = 'Gabarito';

  /// Everything else: Manrope (Google Fonts, OFL), an open, readable sans.
  static const text = 'Manrope';

  /// Tabular figures stop ticking digits from jiggling.
  static const tabular = [FontFeature.tabularFigures()];
}

class AppTheme {
  AppTheme._();

  static ThemeData light() => _base(Brightness.light);
  static ThemeData dark() => _base(Brightness.dark);

  static ThemeData _base(Brightness b) {
    final dark = b == Brightness.dark;
    final bg = dark ? AppColors.night : AppColors.offWhite;
    final fg = dark ? AppColors.text : AppColors.ink;
    final muted = dark ? AppColors.muted : AppColors.mutedLight;

    final scheme = ColorScheme(
      brightness: b,
      primary: dark ? AppColors.accent : AppColors.ink,
      onPrimary: dark ? AppColors.ink : AppColors.offWhite,
      secondary: AppColors.accent,
      onSecondary: AppColors.ink,
      error: dark ? const Color(0xFFFFB4AB) : const Color(0xFFB3261E),
      onError: dark ? const Color(0xFF690005) : Colors.white,
      surface: bg,
      onSurface: fg,
      onSurfaceVariant: muted,
      surfaceContainerLow: dark ? AppColors.surface : Colors.white,
      surfaceContainer: dark ? AppColors.surface : Colors.white,
      surfaceContainerHigh: dark ? AppColors.raised : AppColors.raisedLight,
      surfaceContainerHighest: dark ? AppColors.raised : AppColors.raisedLight,
      outline: dark ? AppColors.line : AppColors.lineLight,
      outlineVariant: dark ? AppColors.line : AppColors.lineLight,
    );

    final base = ThemeData(
      useMaterial3: true,
      brightness: b,
      colorScheme: scheme,
      fontFamily: AppFonts.text,
      scaffoldBackgroundColor: bg,
      pageTransitionsTheme: appPageTransitions,
    );

    TextStyle? display(TextStyle? s) =>
        s?.copyWith(fontFamily: AppFonts.display, fontWeight: FontWeight.w600, letterSpacing: -0.3, color: fg);

    final tt = base.textTheme;
    return base.copyWith(
      textTheme: tt.copyWith(
        headlineMedium: display(tt.headlineMedium),
        headlineSmall: display(tt.headlineSmall)?.copyWith(fontSize: 26),
        titleLarge: display(tt.titleLarge),
        titleMedium: tt.titleMedium?.copyWith(fontWeight: FontWeight.w600, color: fg),
        bodyLarge: tt.bodyLarge?.copyWith(fontSize: 16, color: fg),
        bodyMedium: tt.bodyMedium?.copyWith(fontSize: 15, color: fg),
        bodySmall: tt.bodySmall?.copyWith(fontSize: 13, color: muted),
        labelLarge: tt.labelLarge?.copyWith(fontWeight: FontWeight.w600),
      ),
      appBarTheme: AppBarTheme(
        backgroundColor: bg,
        foregroundColor: fg,
        elevation: 0,
        scrolledUnderElevation: 0,
        centerTitle: false,
        titleTextStyle: display(tt.headlineSmall)?.copyWith(fontSize: 26),
        systemOverlayStyle: overlayFor(lightIcons: dark),
      ),
      bottomSheetTheme: BottomSheetThemeData(
        backgroundColor: dark ? AppColors.surface : Colors.white,
        showDragHandle: true,
        shape: const RoundedRectangleBorder(
          borderRadius: BorderRadius.vertical(top: Radius.circular(AppRadius.sheet)),
        ),
      ),
      floatingActionButtonTheme: FloatingActionButtonThemeData(
        backgroundColor: dark ? AppColors.accent : AppColors.ink,
        foregroundColor: dark ? AppColors.ink : AppColors.offWhite,
        shape: const RoundedRectangleBorder(borderRadius: BorderRadius.all(Radius.circular(18))),
      ),
      snackBarTheme: SnackBarThemeData(
        behavior: SnackBarBehavior.floating,
        backgroundColor: dark ? AppColors.text : AppColors.ink,
        contentTextStyle: TextStyle(fontFamily: AppFonts.text, color: dark ? AppColors.ink : AppColors.offWhite),
        actionTextColor: dark ? AppColors.ink : AppColors.accent,
      ),
      chipTheme: base.chipTheme.copyWith(shape: const StadiumBorder()),
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: dark ? AppColors.night : AppColors.offWhite,
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(16),
          borderSide: BorderSide(color: scheme.outline),
        ),
        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(16),
          borderSide: BorderSide(color: scheme.outline),
        ),
        focusedBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(16),
          borderSide: BorderSide(color: fg, width: 1.5),
        ),
      ),
      listTileTheme: const ListTileThemeData(minVerticalPadding: 12),
    );
  }

  /// Edge-to-edge system bars. [lightIcons] for dark backgrounds (night sky,
  /// dark chrome); dark icons for bright skies.
  static SystemUiOverlayStyle overlayFor({required bool lightIcons}) => SystemUiOverlayStyle(
        statusBarColor: Colors.transparent,
        systemNavigationBarColor: Colors.transparent,
        systemNavigationBarContrastEnforced: false,
        statusBarIconBrightness: lightIcons ? Brightness.light : Brightness.dark,
        statusBarBrightness: lightIcons ? Brightness.dark : Brightness.light,
        systemNavigationBarIconBrightness: lightIcons ? Brightness.light : Brightness.dark,
      );
}
