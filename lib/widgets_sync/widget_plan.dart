/// Which place each home-screen widget shows, and which pictures to render
/// (P2-04 per-widget place, P2-05 large widget). Pure Dart so it can be unit
/// tested; WidgetSync feeds it what home_widget reports.
library;

enum WidgetKind {
  /// 4×2: one place, wide picture.
  medium,

  /// 2×2: one place, square picture.
  small,

  /// 4×4: the first [largeCount] saved places, one band each.
  large;

  /// From the Android provider class name home_widget reports.
  static WidgetKind? fromClassName(String? name) {
    if (name == null) return null;
    if (name.endsWith('CityWidgetSmallProvider')) return WidgetKind.small;
    if (name.endsWith('CityWidgetLargeProvider')) return WidgetKind.large;
    if (name.endsWith('CityWidgetProvider')) return WidgetKind.medium;
    return null;
  }
}

/// A widget on the home screen and the place the user picked for it, if any.
class InstalledWidget {
  const InstalledWidget(this.id, this.kind, [this.choice, this.size]);

  final int id;
  final WidgetKind kind;
  final String? choice;

  /// Width and height in dp as the launcher reports them (written by the
  /// Kotlin provider as `wsize_<id>`), or null before it has.
  final (double, double)? size;

  /// Parses `wsize_<id>` ("250,140").
  static (double, double)? parseSize(String? s) {
    final p = s?.split(',');
    if (p == null || p.length != 2) return null;
    final w = double.tryParse(p[0]), h = double.tryParse(p[1]);
    return w == null || h == null || w <= 0 || h <= 0 ? null : (w, h);
  }
}

/// How a single-place widget lays itself out, by its shape. The Kotlin
/// provider uses the same thresholds to pick its layout.
enum WidgetShape {
  /// Short and wide (about 4×1): text centred on the left, band picture.
  band,

  /// The classic 4×2: text top left, landmark on the right.
  wide,

  /// Square or taller: time on top, landmark below.
  tall,
}

WidgetShape widgetShape(double width, double height) {
  final a = width / height;
  if (a >= 2.6) return WidgetShape.band;
  if (a < 1.25) return WidgetShape.tall;
  return WidgetShape.wide;
}

/// A picture made for one widget's exact shape.
class WidgetPicture {
  const WidgetPicture(this.place, this.shape, this.width, this.height);

  final String place;
  final WidgetShape shape;

  /// Pixels.
  final int width;
  final int height;

  /// Widgets of the same place and shape share a file.
  String get name => '${place}_${shape.name}_${width}x$height';

  /// The picture for a widget of [w]×[h] dp: the aspect ratio rounded to
  /// 0.1 (so a resize by a few dp reuses it), about 900 px on the long side.
  factory WidgetPicture.forSize(String place, double w, double h) {
    final a = ((w / h) * 10).round().clamp(4, 60) / 10;
    final shape = widgetShape(w, h);
    if (a >= 1) return WidgetPicture(place, shape, 900, (900 / a).round());
    return WidgetPicture(place, shape, (900 * a).round(), 900);
  }

  @override
  bool operator ==(Object other) => other is WidgetPicture && other.name == name;

  @override
  int get hashCode => name.hashCode;
}

class WidgetPlan {
  const WidgetPlan({
    required this.defaultCity,
    required this.cityFor,
    required this.large,
    required this.renders,
    this.pictures = const {},
  });

  /// Shown by a single-place widget with no (valid) choice yet, e.g. one
  /// added before the app had a chance to run.
  final String defaultCity;

  /// Single-place widget id → the place it shows.
  final Map<int, String> cityFor;

  /// Places in the large widget, top to bottom.
  final List<String> large;

  /// Place id → the picture shapes it needs.
  final Map<String, Set<WidgetKind>> renders;

  /// Single-place widget id → a picture of its exact shape (widgets whose
  /// size we know). The [renders] pictures remain the fallback.
  final Map<int, WidgetPicture> pictures;
}

const largeCount = 4;

/// [saved] is the user's places in order. A choice that is no longer saved
/// falls back to the first place, like a widget that was never configured.
WidgetPlan? planWidgets(List<String> saved, List<InstalledWidget> installed) {
  if (saved.isEmpty) return null;
  final first = saved.first;
  final savedSet = saved.toSet();
  final renders = <String, Set<WidgetKind>>{
    // Always ready, so a freshly added widget has a picture before we run.
    first: {WidgetKind.medium, WidgetKind.small},
  };
  final cityFor = <int, String>{};
  final pictures = <int, WidgetPicture>{};
  final large = saved.take(largeCount).toList();
  var hasLarge = false;
  for (final w in installed) {
    if (w.kind == WidgetKind.large) {
      hasLarge = true;
      continue;
    }
    final city = w.choice != null && savedSet.contains(w.choice) ? w.choice! : first;
    cityFor[w.id] = city;
    renders.putIfAbsent(city, () => {}).add(w.kind);
    if (w.size case (final width, final height)) pictures[w.id] = WidgetPicture.forSize(city, width, height);
  }
  if (hasLarge) {
    for (final c in large) {
      renders.putIfAbsent(c, () => {}).add(WidgetKind.large);
    }
  }
  return WidgetPlan(defaultCity: first, cityFor: cityFor, large: large, renders: renders, pictures: pictures);
}
