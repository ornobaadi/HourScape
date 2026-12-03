import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/models/settings.dart';
import 'package:hourscape/features/clock/time_ruler.dart';

import 'helpers.dart';

Finder get _rulerTrack => find.byWidgetPredicate(
      (w) => w is CustomPaint && w.painter.runtimeType.toString() == '_RulerPainter',
    );

void main() {
  group('time travel', () {
    testWidgets('opens, scrubs back 12 hours, returns to now, closes', (tester) async {
      await pumpHourScape(tester);
      expect(find.text('20:30'), findsOneWidget);

      await tester.tap(find.byTooltip('Time travel'));
      await tester.pumpAndSettle();
      expect(find.byType(TimeRuler), findsOneWidget);
      expect(find.text('Drag through the day'), findsOneWidget);

      // A quarter of the way along a ±24 h track is 12 hours ago.
      final box = tester.getRect(_rulerTrack);
      await tester.tapAt(Offset(box.left + box.width * 0.25, box.top + 30));
      await tester.pumpAndSettle();
      expect(find.text('08:30'), findsNWidgets(2)); // the big clock and Dhaka's ruler row
      expect(find.text('12 h ago'), findsOneWidget);

      await tester.tap(find.text('Now'));
      await tester.pumpAndSettle();
      expect(find.text('20:30'), findsNWidgets(2)); // ruler still open
      expect(find.text('Drag through the day'), findsOneWidget);

      await tester.tap(find.byTooltip('Close time travel'));
      await tester.pumpAndSettle();
      expect(find.byType(TimeRuler), findsNothing);
      expect(find.text('20:30'), findsOneWidget);
      expect(tester.takeException(), isNull);
    });
  });

  group('place details', () {
    testWidgets('tapping the place shows sun, moon and the next hours', (tester) async {
      await pumpHourScape(tester);

      await tester.tap(find.text('Dhaka'));
      await tester.pumpAndSettle();
      expect(find.text('Next hours'), findsOneWidget);
      expect(find.text('Sunrise'), findsOneWidget);
      expect(find.text('Daylight'), findsOneWidget);
      expect(find.text('Now'), findsOneWidget); // first hourly tile
      await tester.scrollUntilVisible(
        find.text('Weather data by Open-Meteo.com'),
        200,
        scrollable: find.descendant(of: find.byType(DraggableScrollableSheet), matching: find.byType(Scrollable)).first,
      );
      expect(find.text('Weather data by Open-Meteo.com'), findsOneWidget);
    });
  });

  group('settings', () {
    testWidgets('12-hour clock and Fahrenheit apply everywhere', (tester) async {
      await pumpHourScape(tester);

      await tester.tap(find.byTooltip('Places'));
      await tester.pumpAndSettle();
      await tester.tap(find.byTooltip('Settings'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('12-hour'));
      await tester.tap(find.text('°F'));
      await tester.pumpAndSettle();

      await tester.pageBack();
      await tester.pumpAndSettle();
      await tester.pageBack();
      await tester.pumpAndSettle();

      expect(find.text('8:30'), findsOneWidget);
      expect(find.text('PM'), findsOneWidget);
      expect(find.text('66° Clear'), findsOneWidget);
    });
  });

  group('onboarding', () {
    testWidgets('pick home, add a place, skip the widget, land on the clock', (tester) async {
      await pumpHourScape(tester, settings: const AppSettings(clockFormat: ClockFormat.h24), savedIds: null);
      expect(find.text('Where\'s home?'), findsOneWidget);

      await tester.enterText(find.byType(TextField), 'lond');
      await tester.pump(const Duration(milliseconds: 200));
      await tester.pumpAndSettle();
      await tester.tap(find.widgetWithText(ListTile, 'London'));
      await tester.pumpAndSettle();

      expect(find.text('Who else do you keep time with?'), findsOneWidget);
      expect(find.widgetWithText(FilterChip, 'London'), findsNothing); // home isn't offered again
      await tester.tap(find.widgetWithText(FilterChip, 'Dubai'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Continue with 2 places'));
      await tester.pumpAndSettle();

      expect(find.text('Keep it on your home screen'), findsOneWidget);
      await tester.tap(find.text('Not now'));
      await tester.pumpAndSettle();

      expect(find.text('London'), findsOneWidget);
      expect(find.text('14:30'), findsOneWidget);
    });

    testWidgets('back goes to the previous step', (tester) async {
      await pumpHourScape(tester, settings: const AppSettings(clockFormat: ClockFormat.h24), savedIds: null);
      await tester.enterText(find.byType(TextField), 'dhaka');
      await tester.pump(const Duration(milliseconds: 200));
      await tester.pumpAndSettle();
      await tester.tap(find.widgetWithText(ListTile, 'Dhaka'));
      await tester.pumpAndSettle();
      expect(find.text('Step 2 of 3'), findsOneWidget);

      await tester.tap(find.byTooltip('Back'));
      await tester.pumpAndSettle();
      expect(find.text('Where\'s home?'), findsOneWidget);
    });
  });
}
