import 'package:flutter/cupertino.dart';
import 'package:flutter/material.dart';
import 'package:flutter/physics.dart';

/// Motion tokens and small building blocks (design.md §8). The feel is
/// iOS-like: quick, decelerating, springy without overshooting much, and
/// always off when the user (or the system) asks for reduced motion.
abstract final class AppMotion {
  /// iOS's default "ease out" for things arriving: fast start, long settle.
  static const emphasized = Cubic(0.2, 0.9, 0.1, 1.0);

  /// Things leaving: accelerate away.
  static const exit = Cubic(0.4, 0.0, 1.0, 1.0);

  /// Standard moves on screen.
  static const standard = Cubic(0.25, 0.1, 0.25, 1.0);

  static const fast = Duration(milliseconds: 180);
  static const medium = Duration(milliseconds: 320);
  static const slow = Duration(milliseconds: 460);

  /// Press-down and release: a critically damped-ish spring.
  static const pressSpring = SpringDescription(mass: 1, stiffness: 520, damping: 34);

  /// Bottom sheets slide up like iOS cards.
  static const sheet = AnimationStyle(
    curve: emphasized,
    duration: Duration(milliseconds: 440),
    reverseCurve: exit,
    reverseDuration: Duration(milliseconds: 260),
  );

  static bool reduced(BuildContext context) => MediaQuery.disableAnimationsOf(context);

  /// [d], or zero under reduced motion.
  static Duration of(BuildContext context, Duration d) => reduced(context) ? Duration.zero : d;
}

/// iOS-style navigation on every platform: pages slide in from the right with
/// the old page drifting left behind them, and a swipe from the left edge
/// goes back.
const appPageTransitions = PageTransitionsTheme(
  builders: {
    TargetPlatform.android: CupertinoPageTransitionsBuilder(),
    TargetPlatform.iOS: CupertinoPageTransitionsBuilder(),
    TargetPlatform.fuchsia: CupertinoPageTransitionsBuilder(),
    TargetPlatform.linux: CupertinoPageTransitionsBuilder(),
    TargetPlatform.macOS: CupertinoPageTransitionsBuilder(),
    TargetPlatform.windows: CupertinoPageTransitionsBuilder(),
  },
);

/// Rubber-band overscroll everywhere, like iOS.
class AppScrollBehavior extends MaterialScrollBehavior {
  const AppScrollBehavior();

  @override
  ScrollPhysics getScrollPhysics(BuildContext context) =>
      const BouncingScrollPhysics(parent: AlwaysScrollableScrollPhysics());

  @override
  Widget buildOverscrollIndicator(BuildContext context, Widget child, ScrollableDetails details) => child;
}

/// Shrinks slightly while pressed and springs back on release, the way iOS
/// cards and buttons respond to touch. Wraps the child only; taps still go to
/// the child's own handlers.
class Pressable extends StatefulWidget {
  const Pressable({super.key, required this.child, this.scale = 0.97, this.enabled = true});

  final Widget child;

  /// Scale while held down.
  final double scale;
  final bool enabled;

  @override
  State<Pressable> createState() => _PressableState();
}

class _PressableState extends State<Pressable> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController.unbounded(vsync: this, value: 1);

  void _to(double target) {
    if (!mounted) return;
    if (AppMotion.reduced(context)) {
      _c.value = 1;
      return;
    }
    _c.animateWith(SpringSimulation(AppMotion.pressSpring, _c.value, target, _c.velocity));
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    if (!widget.enabled) return widget.child;
    return Listener(
      behavior: HitTestBehavior.translucent,
      onPointerDown: (_) => _to(widget.scale),
      onPointerUp: (_) => _to(1),
      onPointerCancel: (_) => _to(1),
      child: AnimatedBuilder(
        animation: _c,
        builder: (_, child) => Transform.scale(scale: _c.value, child: child),
        child: widget.child,
      ),
    );
  }
}

/// Fades and lifts its child into place once, after [delay]. Used to stagger
/// list rows the first time a screen appears.
class EntranceMotion extends StatefulWidget {
  const EntranceMotion({super.key, required this.child, this.delay = Duration.zero, this.offset = 14});

  final Widget child;
  final Duration delay;

  /// Starting distance below the final position, in logical pixels.
  final double offset;

  /// Delay for the [i]th item of a list (capped so long lists don't drag).
  static Duration stagger(int i) => Duration(milliseconds: 35 * i.clamp(0, 8));

  @override
  State<EntranceMotion> createState() => _EntranceMotionState();
}

class _EntranceMotionState extends State<EntranceMotion> with SingleTickerProviderStateMixin {
  // The delay is the start of an Interval rather than a timer, so the whole
  // entrance is one animation (tests and screenshots settle on it).
  late final AnimationController _c = AnimationController(vsync: this, duration: AppMotion.slow + widget.delay);
  late final Animation<double> _t = CurvedAnimation(
    parent: _c,
    curve: Interval(
      widget.delay.inMicroseconds / (AppMotion.slow + widget.delay).inMicroseconds,
      1,
      curve: AppMotion.emphasized,
    ),
  );

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_c.status != AnimationStatus.dismissed) return;
    if (AppMotion.reduced(context)) {
      _c.value = 1;
    } else {
      _c.forward();
    }
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => AnimatedBuilder(
    animation: _t,
    builder: (_, child) => Opacity(
      opacity: _t.value.clamp(0.0, 1.0),
      child: Transform.translate(offset: Offset(0, (1 - _t.value) * widget.offset), child: child),
    ),
    child: widget.child,
  );
}

/// Text whose changed characters roll: the old character slides up and out
/// while the new one rises in, like the digits of iOS's clock and timers.
/// Unchanged characters stay still. Meant for tabular figures, so every
/// character keeps its width; strings of different lengths are lined up on
/// the right ("9:45" to "10:00"). With [animate] false (or reduced motion)
/// it is a plain [Text].
class RollingText extends StatefulWidget {
  const RollingText(
    this.text, {
    super.key,
    required this.style,
    this.animate = true,
    this.duration = const Duration(milliseconds: 380),
    this.textScaler,
    this.order,
  });

  final String text;
  final TextStyle style;
  final bool animate;
  final Duration duration;
  final TextScaler? textScaler;

  /// Where this value sits in time (e.g. its epoch milliseconds). When it
  /// goes down, the digits roll the other way, so dragging back in time
  /// reads as going back. Null: always roll up.
  final int? order;

  @override
  State<RollingText> createState() => _RollingTextState();
}

class _RollingTextState extends State<RollingText> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(vsync: this, duration: widget.duration, value: 1);
  late final Animation<double> _t = CurvedAnimation(parent: _c, curve: AppMotion.emphasized);
  String _from = '';
  bool _down = false;

  @override
  void didUpdateWidget(RollingText old) {
    super.didUpdateWidget(old);
    if (old.text == widget.text) return;
    final reduced = AppMotion.reduced(context);
    if (!widget.animate || reduced) {
      _c.value = 1;
      return;
    }
    // Pad on the left so both strings have the new one's length; a missing
    // character rolls in from nothing.
    final n = widget.text.length;
    _from = old.text.length >= n ? old.text.substring(old.text.length - n) : old.text.padLeft(n, '\u0000');
    _down = old.order != null && widget.order != null && widget.order! < old.order!;
    _c.duration = widget.duration;
    _c.forward(from: 0);
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  Text _glyph(String s) => Text(s, style: widget.style, textScaler: widget.textScaler, maxLines: 1);

  @override
  Widget build(BuildContext context) {
    // The full string is always laid out: it sizes the widget, it is what
    // TalkBack reads, and at rest it is all that is drawn.
    final full = Text(widget.text, style: widget.style, textScaler: widget.textScaler, maxLines: 1);
    return AnimatedBuilder(
      animation: _t,
      builder: (context, _) {
        if (_c.isCompleted || _from.length != widget.text.length) return full;
        final t = _t.value;
        final size = (widget.style.fontSize ?? 14) * 0.55 * (_down ? -1 : 1);
        return Stack(
          clipBehavior: Clip.none,
          children: [
            Opacity(opacity: 0, alwaysIncludeSemantics: true, child: full),
            Positioned.fill(
              child: ExcludeSemantics(
                // Glyph by glyph can differ from the shaped string by a hair;
                // let it, rather than report an overflow.
                child: OverflowBox(
                  alignment: Alignment.topLeft,
                  minWidth: 0,
                  maxWidth: double.infinity,
                  child: Row(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      for (var i = 0; i < widget.text.length; i++)
                        if (_from[i] == widget.text[i])
                          _glyph(widget.text[i])
                        else
                          ClipRect(
                            child: Stack(
                              children: [
                                Opacity(opacity: 0, child: _glyph(widget.text[i])),
                                if (_from[i] != '\u0000')
                                  Transform.translate(
                                    offset: Offset(0, -t * size),
                                    child: Opacity(opacity: (1 - t * 1.6).clamp(0.0, 1.0), child: _glyph(_from[i])),
                                  ),
                                Transform.translate(
                                  offset: Offset(0, (1 - t) * size),
                                  child: Opacity(opacity: t.clamp(0.0, 1.0), child: _glyph(widget.text[i])),
                                ),
                              ],
                            ),
                          ),
                    ],
                  ),
                ),
              ),
            ),
          ],
        );
      },
    );
  }
}
