import 'package:flutter/material.dart';

import '../../data/models/weather.dart';

/// One icon per condition, used everywhere the app shows weather.
IconData weatherIcon(WeatherCondition c, {bool night = false}) => switch (c) {
      WeatherCondition.clear => night ? Icons.nightlight_outlined : Icons.wb_sunny_outlined,
      WeatherCondition.partlyCloudy => Icons.wb_cloudy_outlined,
      WeatherCondition.cloudy => Icons.cloud_outlined,
      WeatherCondition.fog => Icons.foggy,
      WeatherCondition.drizzle || WeatherCondition.rain || WeatherCondition.heavyRain => Icons.umbrella_outlined,
      WeatherCondition.snow => Icons.ac_unit,
      WeatherCondition.thunder => Icons.thunderstorm_outlined,
    };
