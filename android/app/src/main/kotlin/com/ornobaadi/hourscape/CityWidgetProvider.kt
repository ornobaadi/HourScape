package com.ornobaadi.hourscape

import android.appwidget.AppWidgetManager
import android.content.Context
import android.content.SharedPreferences
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Color
import android.net.Uri
import android.os.Bundle
import android.util.TypedValue
import android.widget.RemoteViews
import es.antonborri.home_widget.HomeWidgetBackgroundIntent
import es.antonborri.home_widget.HomeWidgetLaunchIntent
import es.antonborri.home_widget.HomeWidgetProvider
import java.io.File
import kotlin.math.roundToInt

/**
 * Single-place home-screen widget (4×2 by default; the 2×2 one shares this
 * code): a pre-rendered scene image (made in Dart by WidgetSync) + a native
 * TextClock, so the time updates every minute without waking the app. Each
 * widget shows the place picked for it (P2-04), else the first saved place.
 *
 * The widget adapts to its size: short and wide gets the band layout, tall
 * gets the time on top with the landmark below, anything between the
 * classic layout; the clock grows with the widget. Its size goes to
 * `wsize_<id>` so Dart renders a picture of exactly that shape
 * (`wimg_<id>`); after a resize we ask Dart for a new one.
 * Keys are documented in lib/widgets_sync/widget_sync.dart.
 */
open class CityWidgetProvider : HomeWidgetProvider() {
    override fun onUpdate(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetIds: IntArray,
        widgetData: SharedPreferences,
    ) = render(context, appWidgetManager, appWidgetIds, widgetData)

    override fun onAppWidgetOptionsChanged(
        context: Context,
        appWidgetManager: AppWidgetManager,
        appWidgetId: Int,
        newOptions: Bundle,
    ) {
        super.onAppWidgetOptionsChanged(context, appWidgetManager, appWidgetId, newOptions)
        val prefs = context.getSharedPreferences("HomeWidgetPreferences", Context.MODE_PRIVATE)
        val before = prefs.getString("wsize_$appWidgetId", null)
        render(context, appWidgetManager, intArrayOf(appWidgetId), prefs)
        if (bucket(before) != bucket(prefs.getString("wsize_$appWidgetId", null))) {
            // A new shape: have Dart render a picture that fits it.
            try {
                HomeWidgetBackgroundIntent.getBroadcast(context, Uri.parse("hourscape://resize")).send()
            } catch (e: Exception) {
            }
        }
    }

    companion object {
        const val DARK_TEXT = "#1B1D22"

        /** The place widget [id] shows, or null before the app has run. */
        fun placeFor(prefs: SharedPreferences, id: Int): String? =
            prefs.getString("wc_$id", null) ?: prefs.getString("default_city", null)

        fun bitmap(path: String?): Bitmap? =
            path?.takeIf { File(it).exists() }?.let { BitmapFactory.decodeFile(it) }

        fun textColor(light: Boolean) = if (light) Color.WHITE else Color.parseColor(DARK_TEXT)

        /** Same thresholds as `widgetShape` in lib/widgets_sync/widget_plan.dart. */
        fun shape(w: Float, h: Float): String {
            val a = w / h
            return when {
                a >= 2.6f -> "band"
                a < 1.25f -> "tall"
                else -> "wide"
            }
        }

        /** Aspect ratio to 0.1, the steps Dart renders in. */
        private fun bucket(size: String?): Int? {
            val p = size?.split(",") ?: return null
            if (p.size != 2) return null
            val w = p[0].toFloatOrNull() ?: return null
            val h = p[1].toFloatOrNull() ?: return null
            if (h <= 0f) return null
            return (w / h * 10).roundToInt()
        }

        /** Width and height in dp as shown in portrait, or null if unknown. */
        private fun sizeOf(manager: AppWidgetManager, id: Int): Pair<Float, Float>? {
            val o = manager.getAppWidgetOptions(id) ?: return null
            val w = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, 0)
            val h = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT, 0)
            return if (w > 0 && h > 0) Pair(w.toFloat(), h.toFloat()) else null
        }

        /** Renders every widget in [appWidgetIds] (medium and small alike). */
        fun render(
            context: Context,
            appWidgetManager: AppWidgetManager,
            appWidgetIds: IntArray,
            widgetData: SharedPreferences,
            defaultSize: Pair<Float, Float> = Pair(250f, 140f),
        ) {
            val edit = widgetData.edit()
            for (id in appWidgetIds) {
                val (w, h) = sizeOf(appWidgetManager, id) ?: defaultSize
                edit.putString("wsize_$id", "${w.roundToInt()},${h.roundToInt()}")
                val shape = shape(w, h)
                val layout = when (shape) {
                    "band" -> R.layout.city_widget_band
                    "tall" -> R.layout.city_widget_small
                    else -> R.layout.city_widget
                }
                // Fallback pictures (before Dart has seen this widget's size).
                val sceneField = when (shape) {
                    "band" -> "band"
                    "tall" -> "scene_small"
                    else -> "scene"
                }
                // The clock grows with the widget.
                val clockSp = when (shape) {
                    "band" -> (h * 0.40f).coerceIn(28f, 56f)
                    "tall" -> (w * 0.24f).coerceIn(30f, 72f)
                    else -> (h * 0.27f).coerceIn(38f, 72f)
                }
                val nameSp = (clockSp * 0.36f).coerceIn(13f, 22f)

                val p = placeFor(widgetData, id)?.let { "w_${it}_" }
                val views = RemoteViews(context.packageName, layout).apply {
                    val lightKey = when {
                        p == null -> "light_text"
                        shape == "band" -> "${p}band_light"
                        else -> "${p}light"
                    }
                    val fg = textColor(widgetData.getBoolean(lightKey, true))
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
                        // This widget's own picture if it matches the shape, else the place's.
                        val own = widgetData.getString("wimg_$id", null)
                            ?.takeIf { widgetData.getString("wimg_shape_$id", null) == shape }
                        (bitmap(own) ?: bitmap(widgetData.getString("$p$sceneField", null)))
                            ?.let { setImageViewBitmap(R.id.widget_scene, it) }
                    }
                    setTextViewTextSize(R.id.widget_clock, TypedValue.COMPLEX_UNIT_SP, clockSp)
                    setTextViewTextSize(R.id.widget_city, TypedValue.COMPLEX_UNIT_SP, nameSp)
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
            edit.apply()
        }
    }
}
