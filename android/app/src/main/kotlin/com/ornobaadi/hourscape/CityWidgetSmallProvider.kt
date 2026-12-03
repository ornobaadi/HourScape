package com.ornobaadi.hourscape

import android.appwidget.AppWidgetManager
import android.content.Context
import android.content.SharedPreferences
import es.antonborri.home_widget.HomeWidgetProvider

/** Small (2×2) home-screen widget: square scene, time and place at the top. */
class CityWidgetSmallProvider : HomeWidgetProvider() {
    override fun onUpdate(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetIds: IntArray,
        widgetData: SharedPreferences,
    ) = CityWidgetProvider.render(
        context,
        appWidgetManager,
        appWidgetIds,
        widgetData,
        R.layout.city_widget_small,
        "scene_small_path",
    )
}
