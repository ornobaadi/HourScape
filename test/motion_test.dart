import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/theme/motion.dart';

Widget _host(Widget child, {bool reduce = false}) => MaterialApp(
  home: Builder(
    builder: (context) => MediaQuery(
      data: MediaQuery.of(context).copyWith(disableAnimations: reduce),
      child: Scaffold(body: Center(child: child)),
    ),
  ),
);

void main() {
  const style = TextStyle(fontSize: 40, fontFeatures: [FontFeature.tabularFigures()]);

  testWidgets('RollingText rolls only the changed digits, then rests as one Text', (tester) async {
    await tester.pumpWidget(_host(const RollingText('20:29', style: style)));
    expect(find.text('20:29'), findsOneWidget);

    await tester.pumpWidget(_host(const RollingText('20:30', style: style)));
    await tester.pump(const Duration(milliseconds: 100));
    // Mid-roll: the outgoing 2 and 9 and the incoming 3 and 0 are drawn.
    expect(find.text('9'), findsOneWidget);
    expect(find.text('3'), findsWidgets);
    expect(find.text('20:30'), findsOneWidget); // the full string still sizes it

    await tester.pumpAndSettle();
    expect(find.text('9'), findsNothing);
    expect(find.text('20:30'), findsOneWidget);
  });

  testWidgets('RollingText is instant with reduced motion or animate: false', (tester) async {
    await tester.pumpWidget(_host(const RollingText('09', style: style), reduce: true));
    await tester.pumpWidget(_host(const RollingText('10', style: style), reduce: true));
    await tester.pump(const Duration(milliseconds: 50));
    expect(find.text('0'), findsNothing);
    expect(find.text('10'), findsOneWidget);

    await tester.pumpWidget(_host(const RollingText('11', style: style, animate: false)));
    await tester.pump(const Duration(milliseconds: 50));
    expect(find.text('1'), findsNothing);
  });

  testWidgets('Pressable shrinks while held and springs back', (tester) async {
    await tester.pumpWidget(
      _host(
        const Pressable(
          child: SizedBox(width: 100, height: 100, child: ColoredBox(color: Colors.red)),
        ),
      ),
    );
    double scale() => tester
        .widget<Transform>(find.descendant(of: find.byType(Pressable), matching: find.byType(Transform)))
        .transform
        .storage[0]; // x scale

    final g = await tester.startGesture(tester.getCenter(find.byType(Pressable)));
    await tester.pumpAndSettle();
    expect(scale(), closeTo(0.97, 0.005));
    await g.up();
    await tester.pumpAndSettle();
    expect(scale(), closeTo(1, 0.005));
  });

  testWidgets('EntranceMotion ends fully visible and in place', (tester) async {
    await tester.pumpWidget(_host(EntranceMotion(delay: EntranceMotion.stagger(3), child: const Text('row'))));
    expect(
      tester.widget<Opacity>(find.descendant(of: find.byType(EntranceMotion), matching: find.byType(Opacity))).opacity,
      0,
    );
    await tester.pumpAndSettle();
    expect(
      tester.widget<Opacity>(find.descendant(of: find.byType(EntranceMotion), matching: find.byType(Opacity))).opacity,
      1,
    );
  });
}
