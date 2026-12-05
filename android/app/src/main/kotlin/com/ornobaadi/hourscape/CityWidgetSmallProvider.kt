package com.ornobaadi.hourscape

import android.appwidget.AppWidgetManager
import android.content.Context
import android.content.SharedPreferences

/**
 * Small (2×2) home-screen widget. Same code as the 4×2 one, which picks its
 * layout from the widget's size; only the size assumed before the launcher
 * reports one differs.
 */
class CityWidgetSmallProvider : CityWidgetProvider() {
    override fun onUpdate(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetIds: IntArray,
        widgetData: SharedPreferences,
    ) = render(context, appWidgetManager, appWidgetIds, widgetData, defaultSize = Pair(140f, 140f))
}
