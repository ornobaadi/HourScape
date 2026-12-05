import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/models/settings.dart';
import 'package:hourscape/features/clock/time_ruler.dart';

import 'helpers.dart';

Finder get _rulerTrack =>
    find.byWidgetPredicate((w) => w is CustomPaint && w.painter.runtimeType.toString() == '_RulerPainter');

Finder get _dayBar =>
    find.byWidgetPredicate((w) => w is CustomPaint && w.painter.runtimeType.toString() == '_DayBarPainter');

void main() {
  group('time travel', () {
    testWidgets('Compare scrubs back 6 hours, returns to now', (tester) async {
      await pumpHourScape(tester);
      expect(find.text('20:30'), findsOneWidget);

      await tester.tap(find.byTooltip('Compare'));
      await tester.pumpAndSettle();
      expect(find.byType(TimeRuler), findsOneWidget);
      expect(find.text('Now · drag to see other hours'), findsOneWidget);
      // P2-07: 14:30 UTC is inside the 13:00-16:00 UTC window when Dhaka,
      // London and New York are all awake.
      expect(find.text('Good time to call London and New York · 1h 30m left'), findsOneWidget);

      // The strip shows 24 h with now in the middle: a quarter along is
      // 6 h ago, and tapping glides there.
      final box = tester.getRect(_rulerTrack);
      await tester.tapAt(Offset(box.left + box.width * 0.25, box.top + 30));
      await tester.pumpAndSettle();
      expect(find.text('14:30'), findsOneWidget); // Dhaka's ruler row (the clock is on the Now tab)
      expect(find.text('6 h ago'), findsOneWidget);
      expect(find.text('Good time to call London and New York in 4h 30m (19:00 in Dhaka)'), findsOneWidget);

      await tester.tap(find.descendant(of: find.byType(TimeRuler), matching: find.text('Now')));
      await tester.pumpAndSettle();
      expect(find.text('20:30'), findsOneWidget);
      expect(find.text('Now · drag to see other hours'), findsOneWidget);

      await tester.tap(find.byTooltip('Now'));
      await tester.pumpAndSettle();
      expect(find.byType(TimeRuler), findsNothing);
      expect(find.text('20:30'), findsOneWidget);
      expect(tester.takeException(), isNull);
    });
  });

  group('drag through time', () {
    testWidgets('dragging the sun moves the clock; Back to now returns', (tester) async {
      await pumpHourScape(tester);
      expect(find.text('20:30'), findsOneWidget);
      expect(find.text('Drag the dot to see other hours and the forecast'), findsOneWidget);

      final bar = tester.getRect(_dayBar);
      await tester.timedDragFrom(bar.center, Offset(-bar.width * 0.3, 0), const Duration(seconds: 2));
      await tester.pumpAndSettle();
      expect(find.text('20:30'), findsNothing);
      expect(find.text('Back to now'), findsOneWidget);
      expect(find.text('Drag the dot to see other hours and the forecast'), findsNothing);

      await tester.tap(find.text('Back to now'));
      await tester.pumpAndSettle();
      expect(find.text('20:30'), findsOneWidget);
      expect(find.text('Back to now'), findsNothing);
      expect(tester.takeException(), isNull);
    });

    testWidgets('tapping the bar glides to that time of day', (tester) async {
      await pumpHourScape(tester);
      final bar = tester.getRect(_dayBar);
      // Dhaka 20:30 sits at 0.854 of the day; a quarter along is 06:00.
      await tester.tapAt(Offset(bar.left + bar.width * 0.25, bar.center.dy));
      await tester.pumpAndSettle();
      expect(find.text('06:00'), findsOneWidget);
      expect(find.text('Back to now'), findsOneWidget);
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
      expect(
        find.descendant(of: find.byType(DraggableScrollableSheet), matching: find.text('Now')),
        findsOneWidget,
      ); // first hourly tile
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

      await tester.tap(find.byTooltip('Settings'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('12-hour'));
      await tester.tap(find.text('°F'));
      await tester.pumpAndSettle();

      // Back from a tab returns to Now.
      final nav = tester.state<NavigatorState>(find.byType(Navigator).first);
      await nav.maybePop();
      await tester.pumpAndSettle();

      expect(find.text('8:30'), findsOneWidget);
      expect(find.text('PM'), findsOneWidget);
      expect(find.text('66° Clear'), findsOneWidget);
    });
  });

  group('onboarding', () {
    testWidgets('confirm the guessed home, add a place, skip the widget, land on the clock', (tester) async {
      await pumpHourScape(tester, settings: const AppSettings(clockFormat: ClockFormat.h24), savedIds: null);
      expect(find.text('Every place,\nunder its real sky.'), findsOneWidget);
      await tester.tap(find.text('Start'));
      await tester.pumpAndSettle();

      // Home is guessed from the time zone (London in tests).
      expect(find.text('Looks like home is'), findsOneWidget);
      await tester.tap(find.text('Yes, London is home'));
      await tester.pumpAndSettle();

      expect(find.text('Where are your people?'), findsOneWidget);
      expect(find.text('London'), findsNothing); // home isn't offered again
      expect(find.text('Just home for now'), findsOneWidget);
      await tester.tap(find.text('Dubai'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Continue with 1 place'));
      await tester.pumpAndSettle();

      expect(find.text('Keep their skies on your home screen'), findsOneWidget);
      await tester.tap(find.text('Later'));
      await tester.pumpAndSettle();

      expect(find.text("You're set."), findsOneWidget);
      await tester.tap(find.text('Open HourScape'));
      await tester.pumpAndSettle();

      expect(find.text('London'), findsOneWidget);
      expect(find.text('14:30'), findsOneWidget);
    });

    testWidgets('pick another home, then back goes to the previous step', (tester) async {
      await pumpHourScape(tester, settings: const AppSettings(clockFormat: ClockFormat.h24), savedIds: null);
      await tester.tap(find.text('Start'));
      await tester.pumpAndSettle();
      await tester.tap(find.text('Pick another place'));
      await tester.pumpAndSettle();
      await tester.enterText(find.byType(TextField), 'dhaka');
      await tester.pump(const Duration(milliseconds: 200));
      await tester.pumpAndSettle();
      await tester.tap(find.widgetWithText(ListTile, 'Dhaka'));
      await tester.pumpAndSettle();
      expect(find.text('Yes, Dhaka is home'), findsOneWidget);
      await tester.tap(find.text('Yes, Dhaka is home'));
      await tester.pumpAndSettle();
      expect(find.text('Step 2 of 3'), findsOneWidget);

      await tester.tap(find.byTooltip('Back'));
      await tester.pumpAndSettle();
      expect(find.text('Looks like home is'), findsOneWidget);
    });

    testWidgets('skip on the welcome saves a home: the clock is never empty', (tester) async {
      await pumpHourScape(tester, settings: const AppSettings(clockFormat: ClockFormat.h24), savedIds: null);
      await tester.tap(find.text('Skip'));
      await tester.pumpAndSettle();
      expect(find.text('Every place,\nunder its real sky.'), findsNothing);
      expect(find.byTooltip('Now'), findsOneWidget);
      expect(find.text('Add place'), findsNothing); // not the empty places list
      expect(find.text('London'), findsOneWidget); // the time-zone home
    });
  });
}
