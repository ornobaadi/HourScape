package com.ornobaadi.hourscape

import android.appwidget.AppWidgetManager
import android.content.Context
import android.content.SharedPreferences
import android.view.View
import android.widget.RemoteViews
import es.antonborri.home_widget.HomeWidgetLaunchIntent
import es.antonborri.home_widget.HomeWidgetProvider

/**
 * Large (4×4) home-screen widget (P2-05): the first four saved places, one
 * band each with its own scene and TextClock. The order follows the Places
 * list; WidgetSync writes `large_cities` and the `w_<place>_band` pictures.
 */
class CityWidgetLargeProvider : HomeWidgetProvider() {
    private val rows = intArrayOf(R.id.large_row0, R.id.large_row1, R.id.large_row2, R.id.large_row3)
    private val scenes = intArrayOf(R.id.large_scene0, R.id.large_scene1, R.id.large_scene2, R.id.large_scene3)
    private val clocks = intArrayOf(R.id.large_clock0, R.id.large_clock1, R.id.large_clock2, R.id.large_clock3)
    private val names = intArrayOf(R.id.large_name0, R.id.large_name1, R.id.large_name2, R.id.large_name3)

    override fun onUpdate(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetIds: IntArray,
        widgetData: SharedPreferences,
    ) {
        val places = widgetData.getString("large_cities", null)
            ?.split(',')
            ?.filter { it.isNotEmpty() && widgetData.contains("w_${it}_name") }
            ?.take(rows.size)
            .orEmpty()

        val spoken = mutableListOf<String>()
        val views = RemoteViews(context.packageName, R.layout.city_widget_large).apply {
            setViewVisibility(R.id.large_empty, if (places.isEmpty()) View.VISIBLE else View.GONE)
            for (i in rows.indices) {
                val place = places.getOrNull(i)
                setViewVisibility(rows[i], if (place == null) View.GONE else View.VISIBLE)
                if (place == null) continue
                val p = "w_${place}_"
                val fg = CityWidgetProvider.textColor(widgetData.getBoolean("${p}band_light", true))
                val name = widgetData.getString("${p}name", "") ?: ""
                val temp = widgetData.getString("${p}temp", "") ?: ""
                widgetData.getString("${p}tz", null)?.let { setString(clocks[i], "setTimeZone", it) }
                setTextViewText(names[i], if (temp.isEmpty()) name else "$name · $temp")
                setTextColor(clocks[i], fg)
                setTextColor(names[i], fg)
                CityWidgetProvider.bitmap(widgetData.getString("${p}band", null))?.let { setImageViewBitmap(scenes[i], it) }
                widgetData.getString("${p}spoken", null)?.let { spoken.add(it) }
            }
            if (spoken.isNotEmpty()) {
                setContentDescription(R.id.widget_root, spoken.joinToString("; ") + ". Opens HourScape")
            }
            setOnClickPendingIntent(
                R.id.widget_root,
                HomeWidgetLaunchIntent.getActivity(context, MainActivity::class.java),
            )
        }
        for (id in appWidgetIds) appWidgetManager.updateAppWidget(id, views)
    }
}
