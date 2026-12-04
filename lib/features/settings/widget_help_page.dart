import 'package:flutter/material.dart';

import '../../theme/app_theme.dart';

/// Why the widget's picture can lag, and how to fix it per phone maker
/// (PRD risks: OEM background limits). The time itself never lags: it is a
/// native clock inside the widget.
class WidgetHelpPage extends StatelessWidget {
  const WidgetHelpPage({super.key});

  static const _makers = [
    ('Samsung', 'Settings → Apps → HourScape → Battery → Unrestricted.'),
    ('Xiaomi, Redmi, POCO', 'Settings → Apps → Manage apps → HourScape → Battery saver → No restrictions. Also turn on Autostart.'),
    ('Oppo, Realme, OnePlus', 'Settings → Battery → More settings → Optimise battery use → HourScape → Don\'t optimise. Allow auto launch.'),
    ('Vivo', 'Settings → Battery → Background power consumption → HourScape → Allow.'),
    ('Huawei, Honor', 'Settings → Battery → App launch → HourScape → Manage manually, all switches on.'),
    ('Google Pixel and others', 'Settings → Apps → HourScape → App battery usage → Unrestricted.'),
  ];

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Scaffold(
      appBar: AppBar(title: const Text('Widget updates')),
      body: ListView(
        padding: EdgeInsets.fromLTRB(
          AppSpace.m,
          AppSpace.s,
          AppSpace.m,
          MediaQuery.paddingOf(context).bottom + AppSpace.l,
        ),
        children: [
          Text(
            'The time on the widget is always right. The picture behind it refreshes about every 30 minutes '
            'and whenever you open HourScape. Some phones stop apps working in the background to save battery, '
            'so the picture can fall behind.',
            style: theme.textTheme.bodyLarge,
          ),
          const SizedBox(height: AppSpace.m),
          Text(
            'Each 4×2 or 2×2 widget can show a different place: touch and hold the widget, then choose '
            'Reconfigure or the pencil (Android 12 and newer). The large 4×4 widget shows your first four '
            'places; drag places in the Places list to change which.',
            style: theme.textTheme.bodyLarge,
          ),
          const SizedBox(height: AppSpace.m),
          Text('To let it update, allow HourScape to run in the background:', style: theme.textTheme.bodyLarge),
          const SizedBox(height: AppSpace.s),
          for (final (maker, steps) in _makers)
            Padding(
              padding: const EdgeInsets.only(top: AppSpace.m),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(maker, style: theme.textTheme.titleMedium),
                  const SizedBox(height: AppSpace.xs),
                  Text(steps, style: theme.textTheme.bodyMedium),
                ],
              ),
            ),
          const SizedBox(height: AppSpace.l),
          Text(
            'Menu names differ between phone models and Android versions. dontkillmyapp.com has guides for more phones.',
            style: theme.textTheme.bodySmall,
          ),
        ],
      ),
    );
  }
}
