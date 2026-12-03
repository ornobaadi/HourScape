/// Colour "look" of the sky, keyed by sun elevation. Pure Dart.
///
/// These values intentionally match LOOK_KEYS in tools/blender/iso_kit.py so
/// the code-drawn sky matches the lighting baked into landmark renders.
library;

import 'dart:math' as math;

class Rgb {
  final double r, g, b; // sRGB 0..1
  const Rgb(this.r, this.g, this.b);

  factory Rgb.hex(String hex) {
    final h = hex.replaceFirst('#', '');
    return Rgb(
      int.parse(h.substring(0, 2), radix: 16) / 255,
      int.parse(h.substring(2, 4), radix: 16) / 255,
      int.parse(h.substring(4, 6), radix: 16) / 255,
    );
  }

  Rgb lerp(Rgb o, double t) =>
      Rgb(r + (o.r - r) * t, g + (o.g - g) * t, b + (o.b - b) * t);

  /// Relative luminance (approx, sRGB-weighted) — used to pick text colour.
  double get luminance => 0.2126 * r + 0.7152 * g + 0.0722 * b;

  /// WCAG relative luminance (linearised sRGB), for contrast ratios.
  double get relativeLuminance {
    double lin(double c) => c <= 0.04045 ? c / 12.92 : math.pow((c + 0.055) / 1.055, 2.4).toDouble();
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b);
  }

  Rgb desaturate(double t) {
    final l = luminance;
    return lerp(Rgb(l, l, l), t);
  }

  Rgb scale(double k) => Rgb(
        (r * k).clamp(0.0, 1.0),
        (g * k).clamp(0.0, 1.0),
        (b * k).clamp(0.0, 1.0),
      );

  /// 0xAARRGGBB
  int toArgb([double alpha = 1]) =>
      ((alpha * 255).round() & 0xff) << 24 |
      ((r * 255).round() & 0xff) << 16 |
      ((g * 255).round() & 0xff) << 8 |
      ((b * 255).round() & 0xff);

  @override
  String toString() => 'Rgb(${r.toStringAsFixed(2)}, ${g.toStringAsFixed(2)}, ${b.toStringAsFixed(2)})';
}

class SceneLook {
  final Rgb skyTop;
  final Rgb skyBottom;

  /// 0..1 — how "night" it is (stars, lit windows, lamps).
  final double night;

  const SceneLook({required this.skyTop, required this.skyBottom, required this.night});

  /// Light text on dark skies, dark text on bright skies.
  bool get prefersLightText => skyTop.lerp(skyBottom, 0.35).luminance < 0.55;

  /// Sky colour at [y] (0 = top, 1 = bottom); mirrors the renderer's gradient
  /// (top colour → bottom colour at 72% height, then flat).
  Rgb skyAt(double y) => y >= 0.72 ? skyBottom : skyTop.lerp(skyBottom, y / 0.72);
}

/// WCAG contrast ratio between two colours (1..21).
double contrastRatio(Rgb a, Rgb b) {
  final la = a.relativeLuminance, lb = b.relativeLuminance;
  return (math.max(la, lb) + 0.05) / (math.min(la, lb) + 0.05);
}

final inkRgb = Rgb.hex('#1B1D22');
final whiteRgb = Rgb.hex('#FFFFFF');
final _black = Rgb.hex('#000000');

/// How to draw text over a patch of sky.
class TextOnSky {
  /// White text (true) or ink (false), whichever contrasts more.
  final bool light;

  /// Opacity of a scrim (black under light text, white under dark text)
  /// needed to reach the target contrast; 0 when the sky alone is enough.
  final double scrim;

  const TextOnSky(this.light, this.scrim);
}

/// Picks the text colour for [bg] and the smallest scrim that brings it to
/// [target] contrast (4.5:1 for normal text; design.md §5 and §10).
TextOnSky textOn(Rgb bg, {double target = 4.5}) {
  final light = contrastRatio(whiteRgb, bg) >= contrastRatio(inkRgb, bg);
  final fg = light ? whiteRgb : inkRgb;
  final veil = light ? _black : whiteRgb;
  for (var a = 0.0; a <= 0.6; a += 0.05) {
    if (contrastRatio(fg, bg.lerp(veil, a)) >= target) return TextOnSky(light, a);
  }
  return TextOnSky(light, 0.6);
}

class _Key {
  final double elevation;
  final Rgb top, bottom;
  final double night;
  const _Key(this.elevation, this.top, this.bottom, this.night);
}

final List<_Key> _keys = [
  _Key(-18, Rgb.hex('#0B1030'), Rgb.hex('#1C2550'), 1.0),
  _Key(-6, Rgb.hex('#1A2456'), Rgb.hex('#6A5A86'), 1.0),
  _Key(-1, Rgb.hex('#3F4E8C'), Rgb.hex('#F0A27A'), 0.6),
  _Key(4, Rgb.hex('#7090C8'), Rgb.hex('#FFC290'), 0.12),
  _Key(14, Rgb.hex('#6FA0E0'), Rgb.hex('#E8EEF2'), 0.0),
  _Key(40, Rgb.hex('#5C9CEB'), Rgb.hex('#CFE4F8'), 0.0),
];

final _morningBottom = Rgb.hex('#F6B3B8');
final _morningTop = Rgb.hex('#8A9AD8');
final _overcastTop = Rgb.hex('#8E9AAB');
final _overcastBottom = Rgb.hex('#C9CFD6');

/// [isMorning] gives dawn a cooler, pinker cast than dusk.
/// [overcast] 0..1 greys the sky.
SceneLook lookFor(double elevation, {bool isMorning = false, double overcast = 0}) {
  _Key a = _keys.first, b = _keys.last;
  double t = 0;
  if (elevation <= _keys.first.elevation) {
    a = b = _keys.first;
  } else if (elevation >= _keys.last.elevation) {
    a = b = _keys.last;
  } else {
    for (var i = 0; i < _keys.length - 1; i++) {
      if (elevation >= _keys[i].elevation && elevation <= _keys[i + 1].elevation) {
        a = _keys[i];
        b = _keys[i + 1];
        t = (elevation - a.elevation) / (b.elevation - a.elevation);
        break;
      }
    }
  }
  var top = a.top.lerp(b.top, t);
  var bottom = a.bottom.lerp(b.bottom, t);
  final night = a.night + (b.night - a.night) * t;

  if (isMorning && elevation > -8 && elevation < 15) {
    final k = 0.45 * (1 - (elevation - 3).abs() / 14).clamp(0.0, 1.0);
    top = top.lerp(_morningTop, k);
    bottom = bottom.lerp(_morningBottom, k);
  }

  if (overcast > 0) {
    // Keep night dark: blend toward grey proportionally to how bright it is.
    final dayness = 1 - night;
    top = top.lerp(_overcastTop.scale(0.25 + 0.75 * dayness), overcast * 0.75);
    bottom = bottom.lerp(_overcastBottom.scale(0.25 + 0.75 * dayness), overcast * 0.75);
  }
  return SceneLook(skyTop: top, skyBottom: bottom, night: night);
}
