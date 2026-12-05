import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/widgets_sync/widget_plan.dart';

void main() {
  const saved = ['dhaka-bd', 'london-gb', 'new-york-us', 'tokyo-jp', 'paris-fr'];

  test('no saved places: nothing to render', () {
    expect(planWidgets(const [], const []), isNull);
  });

  test('no widgets yet: the first place is ready in both single-place shapes', () {
    final p = planWidgets(saved, const [])!;
    expect(p.defaultCity, 'dhaka-bd');
    expect(p.renders, {
      'dhaka-bd': {WidgetKind.medium, WidgetKind.small},
    });
    expect(p.cityFor, isEmpty);
  });

  test('each single-place widget shows its own choice', () {
    final p = planWidgets(saved, const [
      InstalledWidget(1, WidgetKind.medium, 'london-gb'),
      InstalledWidget(2, WidgetKind.small, 'tokyo-jp'),
      InstalledWidget(3, WidgetKind.medium),
    ])!;
    expect(p.cityFor, {1: 'london-gb', 2: 'tokyo-jp', 3: 'dhaka-bd'});
    expect(p.renders['london-gb'], {WidgetKind.medium});
    expect(p.renders['tokyo-jp'], {WidgetKind.small});
    expect(p.renders.containsKey('paris-fr'), isFalse);
  });

  test('a choice that was removed from the places falls back to the first place', () {
    final p = planWidgets(saved, const [InstalledWidget(7, WidgetKind.small, 'rome-it')])!;
    expect(p.cityFor[7], 'dhaka-bd');
    expect(p.renders.keys, ['dhaka-bd']);
  });

  test('the large widget shows the first four places, rendered as bands', () {
    final p = planWidgets(saved, const [InstalledWidget(9, WidgetKind.large)])!;
    expect(p.large, ['dhaka-bd', 'london-gb', 'new-york-us', 'tokyo-jp']);
    for (final c in p.large) {
      expect(p.renders[c], contains(WidgetKind.large), reason: c);
    }
    expect(p.renders.containsKey('paris-fr'), isFalse);
    expect(p.cityFor, isEmpty);
  });

  test('without a large widget no bands are rendered', () {
    final p = planWidgets(saved, const [InstalledWidget(1, WidgetKind.medium)])!;
    expect(p.renders.values.expand((k) => k), isNot(contains(WidgetKind.large)));
  });

  test('fewer than four places fill fewer bands', () {
    final p = planWidgets(const ['dhaka-bd', 'london-gb'], const [InstalledWidget(9, WidgetKind.large)])!;
    expect(p.large, ['dhaka-bd', 'london-gb']);
  });

  test('provider class names map to kinds', () {
    expect(WidgetKind.fromClassName('com.x.CityWidgetProvider'), WidgetKind.medium);
    expect(WidgetKind.fromClassName('com.x.CityWidgetSmallProvider'), WidgetKind.small);
    expect(WidgetKind.fromClassName('com.x.CityWidgetLargeProvider'), WidgetKind.large);
    expect(WidgetKind.fromClassName('com.x.Other'), isNull);
  });

  test('widget shapes follow the aspect ratio, like the Kotlin provider', () {
    expect(widgetShape(320, 100), WidgetShape.band);
    expect(widgetShape(320, 180), WidgetShape.wide);
    expect(widgetShape(150, 150), WidgetShape.tall);
    expect(widgetShape(180, 300), WidgetShape.tall);
  });

  test('a widget with a known size gets a picture of its own shape', () {
    final p = planWidgets(saved, [
      InstalledWidget(1, WidgetKind.medium, 'london-gb', InstalledWidget.parseSize('320,200')),
      InstalledWidget(2, WidgetKind.medium, 'london-gb', InstalledWidget.parseSize('322,201')),
      const InstalledWidget(3, WidgetKind.small),
    ])!;
    final a = p.pictures[1]!;
    expect(a.shape, WidgetShape.wide);
    expect((a.width, a.height), (900, 563)); // 1.6:1
    expect(p.pictures[2], a); // a few dp apart: the same file
    expect(p.pictures.containsKey(3), isFalse); // size not reported yet
    expect(InstalledWidget.parseSize('x'), isNull);
    expect(WidgetPicture.forSize('tokyo-jp', 150, 300).height, 900);
  });
}
