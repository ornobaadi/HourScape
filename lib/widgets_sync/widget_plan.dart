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
  const InstalledWidget(this.id, this.kind, [this.choice]);

  final int id;
  final WidgetKind kind;
  final String? choice;
}

class WidgetPlan {
  const WidgetPlan({required this.defaultCity, required this.cityFor, required this.large, required this.renders});

  /// Shown by a single-place widget with no (valid) choice yet, e.g. one
  /// added before the app had a chance to run.
  final String defaultCity;

  /// Single-place widget id → the place it shows.
  final Map<int, String> cityFor;

  /// Places in the large widget, top to bottom.
  final List<String> large;

  /// Place id → the picture shapes it needs.
  final Map<String, Set<WidgetKind>> renders;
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
  }
  if (hasLarge) {
    for (final c in large) {
      renders.putIfAbsent(c, () => {}).add(WidgetKind.large);
    }
  }
  return WidgetPlan(defaultCity: first, cityFor: cityFor, large: large, renders: renders);
}
