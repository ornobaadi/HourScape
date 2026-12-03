package com.ornobaadi.hourscape

import android.appwidget.AppWidgetManager
import android.content.Context
import android.content.SharedPreferences
import android.graphics.BitmapFactory
import android.graphics.Color
import android.widget.RemoteViews
import es.antonborri.home_widget.HomeWidgetLaunchIntent
import es.antonborri.home_widget.HomeWidgetProvider
import java.io.File

/**
 * Medium (4×2) home-screen widget: a pre-rendered scene image (made in Dart by
 * WidgetSync) + a native TextClock, so the time updates every minute without
 * waking the app. Data keys are written by lib/widgets_sync/widget_sync.dart.
 */
class CityWidgetProvider : HomeWidgetProvider() {
    override fun onUpdate(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetIds: IntArray,
        widgetData: SharedPreferences,
    ) = render(context, appWidgetManager, appWidgetIds, widgetData, R.layout.city_widget, "scene_path")

    companion object {
        /** Shared by the medium and small widgets; they differ in layout and picture. */
        fun render(
            context: Context,
            appWidgetManager: AppWidgetManager,
            appWidgetIds: IntArray,
            widgetData: SharedPreferences,
            layout: Int,
            sceneKey: String,
        ) {
            val light = widgetData.getBoolean("light_text", true)
            val fg = if (light) Color.WHITE else Color.parseColor("#1B1D22")

            for (id in appWidgetIds) {
                val views = RemoteViews(context.packageName, layout).apply {
                    widgetData.getString("city_tz", null)?.let { setString(R.id.widget_clock, "setTimeZone", it) }
                    setTextViewText(R.id.widget_city, widgetData.getString("city_name", "Open HourScape to set up"))
                    setTextViewText(R.id.widget_subtitle, widgetData.getString("subtitle", ""))
                    setTextColor(R.id.widget_clock, fg)
                    setTextColor(R.id.widget_city, fg)
                    setTextColor(R.id.widget_subtitle, fg)
                    setContentDescription(R.id.widget_root, widgetData.getString("spoken", null))

                    widgetData.getString(sceneKey, null)?.let { path ->
                        if (File(path).exists()) {
                            BitmapFactory.decodeFile(path)?.let { setImageViewBitmap(R.id.widget_scene, it) }
                        }
                    }
                    setOnClickPendingIntent(
                        R.id.widget_root,
                        HomeWidgetLaunchIntent.getActivity(context, MainActivity::class.java),
                    )
                }
                appWidgetManager.updateAppWidget(id, views)
            }
        }
    }
}
