import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/solar/moon.dart';
import '../../core/solar/solar.dart';
import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/sky_dot.dart';

/// The first second of a cold start: the native splash's night lifts off the
/// real sky while the sky dot (sun or moon of the first place) rises from the
/// horizon to where the clock sits, and fades into it. About 900 ms, once per
/// process; skipped under Reduce motion. It never blocks input: a touch ends
/// it at once.
class LaunchReveal extends ConsumerStatefulWidget {
  const LaunchReveal({super.key, required this.child});

  final Widget child;

  /// Played already in this process (a tab rebuild or a new engine attach
  /// doesn't replay it).
  static bool played = false;

  @override
  ConsumerState<LaunchReveal> createState() => _LaunchRevealState();
}

class _LaunchRevealState extends ConsumerState<LaunchReveal> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(vsync: this, duration: const Duration(milliseconds: 900));
  bool _on = !LaunchReveal.played;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (!_on || _c.isAnimating || _c.isCompleted) return;
    LaunchReveal.played = true;
    if (MediaQuery.disableAnimationsOf(context)) {
      _on = false;
      return;
    }
    _c.forward().whenComplete(_end);
  }

  void _end() {
    if (mounted && _on) setState(() => _on = false);
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    // The child stays at the same place in the tree when the reveal ends,
    // so the clock keeps its state.
    return Listener(
      behavior: HitTestBehavior.translucent,
      onPointerDown: _on
          ? (_) {
              _c.stop();
              _end();
            }
          : null,
      child: Stack(fit: StackFit.expand, children: [widget.child, if (_on) _veil(context)]),
    );
  }

  Widget _veil(BuildContext context) {
    final cities = ref.watch(savedCitiesProvider).value ?? const <City>[];
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final city = cities.firstOrNull;
    final day = city == null || solarPosition(now, city.lat, city.lon).elevation > -4;
    final moon = moonPhase(now);
    final top = MediaQuery.paddingOf(context).top;

    return IgnorePointer(
      child: AnimatedBuilder(
        animation: _c,
        builder: (context, _) {
          final t = _c.value;
          // Night lifts over the first 60%.
          final veil = 1 - Curves.easeOut.transform((t / 0.6).clamp(0.0, 1.0));
          // The dot rises from the horizon to the clock (easeOutCubic),
          // then fades into it over the last 30%.
          final rise = Curves.easeOutCubic.transform((t / 0.75).clamp(0.0, 1.0));
          final fade = 1 - ((t - 0.7) / 0.3).clamp(0.0, 1.0);
          return LayoutBuilder(
            builder: (context, box) {
              final from = box.maxHeight * 0.72;
              final to = top + 48 + 46;
              final y = from + (to - from) * rise;
              final size = 26 - 12 * rise;
              return Stack(
                children: [
                  Positioned.fill(
                    child: ColoredBox(color: AppColors.night.withValues(alpha: veil)),
                  ),
                  Positioned(
                    left: box.maxWidth / 2 - size / 2,
                    top: y - size / 2,
                    child: Opacity(
                      opacity: fade,
                      child: SkyDotView(size: size, day: day, moon: moon),
                    ),
                  ),
                ],
              );
            },
          );
        },
      ),
    );
  }
}
