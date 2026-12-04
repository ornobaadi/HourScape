package com.ornobaadi.hourscape

import android.appwidget.AppWidgetManager
import android.content.Context
import android.content.SharedPreferences
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Color
import android.widget.RemoteViews
import es.antonborri.home_widget.HomeWidgetLaunchIntent
import es.antonborri.home_widget.HomeWidgetProvider
import java.io.File

/**
 * Medium (4×2) home-screen widget: a pre-rendered scene image (made in Dart by
 * WidgetSync) + a native TextClock, so the time updates every minute without
 * waking the app. Each widget shows the place picked for it (P2-04), else the
 * first saved place. Keys are documented in lib/widgets_sync/widget_sync.dart.
 */
class CityWidgetProvider : HomeWidgetProvider() {
    override fun onUpdate(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetIds: IntArray,
        widgetData: SharedPreferences,
    ) = render(context, appWidgetManager, appWidgetIds, widgetData, R.layout.city_widget, "scene")

    companion object {
        const val DARK_TEXT = "#1B1D22"

        /** The place widget [id] shows, or null before the app has run. */
        fun placeFor(prefs: SharedPreferences, id: Int): String? =
            prefs.getString("wc_$id", null) ?: prefs.getString("default_city", null)

        fun bitmap(path: String?): Bitmap? =
            path?.takeIf { File(it).exists() }?.let { BitmapFactory.decodeFile(it) }

        fun textColor(light: Boolean) = if (light) Color.WHITE else Color.parseColor(DARK_TEXT)

        /** Shared by the medium and small widgets; they differ in layout and picture. */
        fun render(
            context: Context,
            appWidgetManager: AppWidgetManager,
            appWidgetIds: IntArray,
            widgetData: SharedPreferences,
            layout: Int,
            sceneField: String,
        ) {
            for (id in appWidgetIds) {
                val p = placeFor(widgetData, id)?.let { "w_${it}_" }
                val views = RemoteViews(context.packageName, layout).apply {
                    val fg = textColor(widgetData.getBoolean(if (p == null) "light_text" else "${p}light", true))
                    if (p == null) {
                        // Keys from before per-widget places, until the app runs once.
                        setTextViewText(R.id.widget_city, widgetData.getString("city_name", "Open HourScape to set up"))
                        setTextViewText(R.id.widget_subtitle, widgetData.getString("subtitle", ""))
                        widgetData.getString("city_tz", null)?.let { setString(R.id.widget_clock, "setTimeZone", it) }
                        val legacy = if (sceneField == "scene") "scene_path" else "scene_small_path"
                        bitmap(widgetData.getString(legacy, null))?.let { setImageViewBitmap(R.id.widget_scene, it) }
                    } else {
                        widgetData.getString("${p}tz", null)?.let { setString(R.id.widget_clock, "setTimeZone", it) }
                        setTextViewText(R.id.widget_city, widgetData.getString("${p}name", ""))
                        setTextViewText(R.id.widget_subtitle, widgetData.getString("${p}subtitle", ""))
                        widgetData.getString("${p}spoken", null)?.let {
                            setContentDescription(R.id.widget_root, "$it, opens HourScape")
                        }
                        bitmap(widgetData.getString("$p$sceneField", null))?.let { setImageViewBitmap(R.id.widget_scene, it) }
                    }
                    setTextColor(R.id.widget_clock, fg)
                    setTextColor(R.id.widget_city, fg)
                    setTextColor(R.id.widget_subtitle, fg)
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
