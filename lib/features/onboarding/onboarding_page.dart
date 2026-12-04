import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:home_widget/home_widget.dart';

import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../../widgets_sync/widget_sync.dart';
import '../cities/place_search_sheet.dart';

/// First run (phases.md Phase 1): pick home, pick the other places, then
/// offer the home-screen widget. Three short steps; Skip is always there.
/// Finishing sets `onboarded`, and the app swaps to the clock, so Back from
/// the clock never comes back here.
class OnboardingPage extends ConsumerStatefulWidget {
  const OnboardingPage({super.key});

  /// Places people most often keep time with from Bangladesh, then global.
  static const suggestionIds = [
    'london-gb', 'new-york-us', 'dubai-ae', 'riyadh-sa', 'kolkata-in', 'toronto-ca',
    'sydney-au', 'kuala-lumpur-my', 'singapore-sg', 'tokyo-jp', 'doha-qa', 'paris-fr',
  ];

  @override
  ConsumerState<OnboardingPage> createState() => _OnboardingPageState();
}

class _OnboardingPageState extends ConsumerState<OnboardingPage> {
  int _step = 0;
  City? _home;
  final _others = <City>[];
  List<City> _suggestions = const [];

  @override
  void initState() {
    super.initState();
    _loadSuggestions();
  }

  Future<void> _loadSuggestions() async {
    final repo = ref.read(cityRepositoryProvider);
    final list = <City>[];
    for (final id in OnboardingPage.suggestionIds) {
      final c = await repo.byId(id);
      if (c != null) list.add(c);
    }
    if (mounted) setState(() => _suggestions = list);
  }

  Future<void> _finish() async {
    final home = _home;
    if (home != null) {
      await ref.read(savedCitiesProvider.notifier).replaceAll([home, ..._others]);
    }
    await ref.read(settingsProvider.notifier).update((s) => s.copyWith(onboarded: true));
    WidgetSync.updateAll();
  }

  Future<void> _addWidget() async {
    if (Platform.isAndroid && (await HomeWidget.isRequestPinWidgetSupported() ?? false)) {
      // Make sure the widget has a picture before the launcher shows it.
      await _saveChoices();
      await WidgetSync.updateAll();
      await HomeWidget.requestPinWidget(androidName: WidgetSync.androidName);
    }
    await _finish();
  }

  Future<void> _saveChoices() async {
    final home = _home;
    if (home != null) {
      await ref.read(savedCitiesProvider.notifier).replaceAll([home, ..._others]);
    }
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return PopScope(
      canPop: _step == 0,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop && _step > 0) setState(() => _step--);
      },
      child: Scaffold(
        appBar: AppBar(
          leading: _step == 0
              ? null
              : IconButton(
                  onPressed: () => setState(() => _step--),
                  icon: const Icon(Icons.arrow_back),
                  tooltip: 'Back',
                ),
          title: Text('Step ${_step + 1} of 3', style: theme.textTheme.bodyMedium),
          actions: [
            TextButton(onPressed: _finish, child: const Text('Skip')),
            const SizedBox(width: AppSpace.s),
          ],
        ),
        body: SafeArea(
          top: false,
          child: AnimatedSwitcher(
            duration: MediaQuery.disableAnimationsOf(context) ? Duration.zero : const Duration(milliseconds: 220),
            switchInCurve: Curves.easeOut,
            child: switch (_step) {
              0 => _HomeStep(
                  key: const ValueKey(0),
                  onPick: (c) => setState(() {
                    _home = c;
                    _others.remove(c);
                    _step = 1;
                  }),
                ),
              1 => _OthersStep(
                  key: const ValueKey(1),
                  home: _home,
                  suggestions: _suggestions.where((c) => c != _home).toList(),
                  selected: _others,
                  onToggle: (c) => setState(() => _others.contains(c) ? _others.remove(c) : _others.add(c)),
                  onContinue: () => setState(() => _step = 2),
                ),
              _ => _WidgetStep(key: const ValueKey(2), onAdd: _addWidget, onLater: _finish),
            },
          ),
        ),
      ),
    );
  }
}

class _Heading extends StatelessWidget {
  const _Heading(this.title, this.body);

  final String title;
  final String body;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Padding(
      padding: const EdgeInsets.fromLTRB(AppSpace.l, AppSpace.s, AppSpace.l, AppSpace.m),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title, style: theme.textTheme.headlineMedium),
          const SizedBox(height: AppSpace.s),
          Text(body, style: theme.textTheme.bodyLarge),
        ],
      ),
    );
  }
}

class _HomeStep extends StatelessWidget {
  const _HomeStep({super.key, required this.onPick});

  final ValueChanged<City> onPick;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const _Heading(
          'Where\'s home?',
          'HourScape shows every place under its real sky. Start with the place you live.',
        ),
        Expanded(
          child: PlaceSearch(autofocus: false, markSaved: false, onPick: (c, _) => onPick(c)),
        ),
      ],
    );
  }
}

class _OthersStep extends StatelessWidget {
  const _OthersStep({
    super.key,
    required this.home,
    required this.suggestions,
    required this.selected,
    required this.onToggle,
    required this.onContinue,
  });

  final City? home;
  final List<City> suggestions;
  final List<City> selected;
  final ValueChanged<City> onToggle;
  final VoidCallback onContinue;

  Future<void> _search(BuildContext context) => showModalBottomSheet<void>(
        context: context,
        isScrollControlled: true,
        useSafeArea: true,
        sheetAnimationStyle: AppMotion.sheet,
        builder: (sheet) => SizedBox(
          height: MediaQuery.sizeOf(sheet).height * 0.85,
          child: Padding(
            padding: EdgeInsets.only(bottom: MediaQuery.viewInsetsOf(sheet).bottom),
            child: PlaceSearch(
              markSaved: false,
              onPick: (c, _) {
                if (c != home && !selected.contains(c)) onToggle(c);
                Navigator.of(sheet).pop();
              },
            ),
          ),
        ),
      );

  @override
  Widget build(BuildContext context) {
    final extra = selected.where((c) => !suggestions.contains(c)).toList();
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const _Heading(
          'Who else do you keep time with?',
          'Pick the places where your family, friends or team are. You can change these any time.',
        ),
        Expanded(
          child: SingleChildScrollView(
            padding: const EdgeInsets.symmetric(horizontal: AppSpace.l),
            child: Wrap(
              spacing: AppSpace.s,
              runSpacing: AppSpace.s,
              children: [
                for (final c in [...suggestions, ...extra])
                  FilterChip(
                    label: Text(c.name),
                    selected: selected.contains(c),
                    onSelected: (_) => onToggle(c),
                  ),
                ActionChip(
                  avatar: const Icon(Icons.search, size: 18),
                  label: const Text('Another place'),
                  onPressed: () => _search(context),
                ),
              ],
            ),
          ),
        ),
        Padding(
          padding: const EdgeInsets.all(AppSpace.l),
          child: FilledButton(
            onPressed: onContinue,
            style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(52)),
            child: Text(selected.isEmpty ? 'Continue with just home' : 'Continue with ${selected.length + 1} places'),
          ),
        ),
      ],
    );
  }
}

class _WidgetStep extends StatelessWidget {
  const _WidgetStep({super.key, required this.onAdd, required this.onLater});

  final VoidCallback onAdd;
  final VoidCallback onLater;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const _Heading(
          'Keep it on your home screen',
          'A widget shows a place under its sky, with a clock that is always right; the large one shows four. '
              'You can also add them later: long-press your home screen, then Widgets.',
        ),
        const Spacer(),
        Padding(
          padding: const EdgeInsets.fromLTRB(AppSpace.l, 0, AppSpace.l, AppSpace.s),
          child: FilledButton.icon(
            onPressed: onAdd,
            style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(52)),
            icon: const Icon(Icons.widgets_outlined),
            label: const Text('Add widget'),
          ),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(AppSpace.l, 0, AppSpace.l, AppSpace.l),
          child: TextButton(
            onPressed: onLater,
            style: TextButton.styleFrom(minimumSize: const Size.fromHeight(48)),
            child: const Text('Not now'),
          ),
        ),
      ],
    );
  }
}
