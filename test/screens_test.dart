import 'package:flutter/material.dart';
import 'package:flutter/semantics.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/features/cities/places_list.dart';
import 'package:hourscape/features/cities/places_page.dart';
import 'package:hourscape/features/clock/city_clock_view.dart';
import 'package:hourscape/features/clock/clock_page.dart';

import 'helpers.dart';

void main() {
  group('clock', () {
    testWidgets('shows the time, date and place for the first place', (tester) async {
      await pumpApp(tester, const ClockPage());

      expect(find.text('20:30'), findsOneWidget);
      expect(find.text('42'), findsOneWidget); // seconds
      expect(find.text('Thursday, 3 December'), findsOneWidget);
      expect(find.text('Dhaka'), findsOneWidget);
      expect(find.text('19° Clear'), findsOneWidget);
      expect(find.byTooltip('Places'), findsOneWidget);
    });

    testWidgets('12-hour clock shows 8:30 and PM', (tester) async {
      await pumpApp(tester, const ClockPage(), use24h: false);

      expect(find.text('8:30'), findsOneWidget);
      expect(find.text('PM'), findsOneWidget);
    });

    testWidgets('TalkBack reads one sentence for the place', (tester) async {
      final handle = tester.ensureSemantics();
      await pumpApp(tester, const ClockPage());

      final sentence = find.bySemanticsLabel(RegExp(r'^Dhaka, Thursday 3 December, 20:30, .*19 degrees, clear\.$'));
      expect(sentence, findsOneWidget);
      handle.dispose();
    });

    testWidgets('TalkBack can reach the day bar as a slider (P1-06)', (tester) async {
      final handle = tester.ensureSemantics();
      await pumpApp(tester, const ClockPage());

      final slider = find.semantics.byLabel('Time in Dhaka');
      expect(slider, findsOne);
      final data = slider.evaluate().single.getSemanticsData();
      expect(data.hasAction(SemanticsAction.increase), isTrue);
      expect(data.hasAction(SemanticsAction.decrease), isTrue);
      expect(find.semantics.byFlag(SemanticsFlag.isSlider), findsAtLeast(1)); // one per built page

      // An hour later through the accessibility action moves the clock.
      tester.semantics.increase(slider);
      await tester.pumpAndSettle();
      expect(find.text('21:30'), findsOneWidget);
      // The placard's own summary is still one button.
      expect(find.bySemanticsLabel('Sun, moon and hourly weather for Dhaka'), findsOneWidget);
      handle.dispose();
    });

    testWidgets('no overflow at 200% text on a small phone', (tester) async {
      await pumpApp(tester, const ClockPage(), size: const Size(360, 640), textScale: 2);

      expect(tester.takeException(), isNull);
      expect(find.text('Dhaka'), findsOneWidget);
    });

    testWidgets('swiping moves to the next place', (tester) async {
      await pumpApp(tester, const ClockPage());

      await tester.fling(find.byType(PageView), const Offset(-300, 0), 1000);
      await tester.pumpAndSettle();
      expect(find.text('London'), findsOneWidget);
      expect(find.text('14:30'), findsOneWidget);
    });
  });

  group('places', () {
    testWidgets('empty list leads to search', (tester) async {
      await pumpApp(tester, const PlacesPage(), savedIds: const []);

      expect(find.text('No places yet'), findsOneWidget);
      await tester.tap(find.text('Add place'));
      await tester.pumpAndSettle();
      expect(find.text('Popular places'), findsOneWidget);
    });

    testWidgets('rows show each place with home marked', (tester) async {
      await pumpApp(tester, const PlacesPage());

      expect(find.byType(PlaceRow), findsNWidgets(3));
      expect(find.text('Home · on widget'), findsOneWidget);
      expect(find.text('London'), findsOneWidget);
    });

    testWidgets('remove then undo puts the place back', (tester) async {
      await pumpApp(tester, const PlacesPage());

      await tester.drag(find.text('London'), const Offset(-500, 0));
      await tester.pumpAndSettle();
      expect(find.text('London removed'), findsOneWidget);
      expect(find.byType(PlaceRow), findsNWidgets(2));

      await tester.tap(find.text('Undo'));
      await tester.pumpAndSettle();
      expect(find.byType(PlaceRow), findsNWidgets(3));
      expect(find.text('London'), findsOneWidget);
    });

    testWidgets('search filters as you type and marks saved places', (tester) async {
      await pumpApp(tester, const PlacesPage());

      await tester.tap(find.text('Add place'));
      await tester.pumpAndSettle();
      expect(find.text('Popular places'), findsOneWidget);

      await tester.enterText(find.byType(TextField), 'lon');
      await tester.pump(const Duration(milliseconds: 200));
      await tester.pumpAndSettle();
      expect(find.text('Popular places'), findsNothing);
      // London, England (saved) and London, Ontario.
      expect(find.widgetWithText(ListTile, 'London'), findsNWidgets(2));
      expect(find.widgetWithText(ListTile, 'Ontario, Canada'), findsOneWidget);
      expect(find.text('Added'), findsOneWidget);
    });
  });

  group('two-pane', () {
    testWidgets('wide window shows the scene and the places side by side', (tester) async {
      await pumpApp(tester, const ClockPage(), size: const Size(1000, 700));

      expect(find.byType(CityClockView), findsOneWidget);
      expect(find.byType(PlacesList), findsOneWidget);
      expect(find.byType(PageView), findsNothing);
      expect(find.byTooltip('Places'), findsNothing);

      await tester.tap(find.byType(PlaceRow).at(1));
      await tester.pumpAndSettle();
      expect(find.text('14:30'), findsWidgets); // London's clock now on the left
      expect(tester.takeException(), isNull);
    });
  });
}
