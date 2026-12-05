package com.ornobaadi.hourscape

import android.Manifest
import android.app.WallpaperManager
import android.content.ComponentName
import android.content.ContentUris
import android.content.Intent
import android.content.pm.PackageManager
import android.os.PowerManager
import android.provider.CalendarContract
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel
import java.util.TimeZone

/**
 * The Flutter activity plus two small channels (sources in platform/android;
 * install_widget.py copies this over the generated file):
 *
 * - `hourscape/calendar` (P3-04): read-only device calendar for the day
 *   planner. Asks for READ_CALENDAR only when the user taps "Allow".
 * - `hourscape/wallpaper` (P3-02): opens the system preview for the live
 *   wallpaper and says whether it is the current one.
 * - `hourscape/device`: the phone's IANA time zone, so onboarding can
 *   suggest home without asking for location; and battery saver, which
 *   stops the sky's ambient motion.
 */
class MainActivity : FlutterActivity() {
    private var pendingPermission: MethodChannel.Result? = null

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        val messenger = flutterEngine.dartExecutor.binaryMessenger

        MethodChannel(messenger, "hourscape/calendar").setMethodCallHandler { call, result ->
            when (call.method) {
                "status" -> result.success(hasCalendar())
                "request" -> {
                    if (hasCalendar()) {
                        result.success(true)
                    } else {
                        pendingPermission?.success(false)
                        pendingPermission = result
                        requestPermissions(arrayOf(Manifest.permission.READ_CALENDAR), REQUEST_CALENDAR)
                    }
                }
                "events" -> {
                    val start = call.argument<Number>("start")?.toLong()
                    val end = call.argument<Number>("end")?.toLong()
                    if (start == null || end == null || !hasCalendar()) {
                        result.success(emptyList<Map<String, Any?>>())
                    } else {
                        try {
                            result.success(events(start, end))
                        } catch (e: Exception) {
                            result.error("calendar", e.message, null)
                        }
                    }
                }
                else -> result.notImplemented()
            }
        }

        MethodChannel(messenger, "hourscape/device").setMethodCallHandler { call, result ->
            when (call.method) {
                "timeZone" -> result.success(TimeZone.getDefault().id)
                "powerSave" -> result.success(
                    (getSystemService(POWER_SERVICE) as PowerManager).isPowerSaveMode,
                )
                else -> result.notImplemented()
            }
        }

        MethodChannel(messenger, "hourscape/wallpaper").setMethodCallHandler { call, result ->
            when (call.method) {
                "active" -> result.success(
                    WallpaperManager.getInstance(this).wallpaperInfo?.packageName == packageName,
                )
                "open" -> {
                    val preview = Intent(WallpaperManager.ACTION_CHANGE_LIVE_WALLPAPER).putExtra(
                        WallpaperManager.EXTRA_LIVE_WALLPAPER_COMPONENT,
                        ComponentName(this, SceneWallpaperService::class.java),
                    )
                    try {
                        startActivity(preview)
                        result.success(true)
                    } catch (e: Exception) {
                        try {
                            startActivity(Intent(WallpaperManager.ACTION_LIVE_WALLPAPER_CHOOSER))
                            result.success(true)
                        } catch (e2: Exception) {
                            result.success(false)
                        }
                    }
                }
                else -> result.notImplemented()
            }
        }
    }

    private fun hasCalendar() =
        checkSelfPermission(Manifest.permission.READ_CALENDAR) == PackageManager.PERMISSION_GRANTED

    /** Event instances overlapping [start, end) in epoch ms, recurring ones expanded. */
    private fun events(start: Long, end: Long): List<Map<String, Any?>> {
        val uri = CalendarContract.Instances.CONTENT_URI.buildUpon().also {
            ContentUris.appendId(it, start)
            ContentUris.appendId(it, end)
        }.build()
        val projection = arrayOf(
            CalendarContract.Instances.TITLE,
            CalendarContract.Instances.BEGIN,
            CalendarContract.Instances.END,
            CalendarContract.Instances.ALL_DAY,
            CalendarContract.Instances.DISPLAY_COLOR,
            CalendarContract.Instances.CALENDAR_DISPLAY_NAME,
        )
        val out = mutableListOf<Map<String, Any?>>()
        contentResolver.query(
            uri,
            projection,
            "${CalendarContract.Instances.VISIBLE} = 1",
            null,
            "${CalendarContract.Instances.BEGIN} ASC",
        )?.use { c ->
            while (c.moveToNext() && out.size < 200) {
                out.add(
                    mapOf(
                        "title" to (c.getString(0) ?: ""),
                        "start" to c.getLong(1),
                        "end" to c.getLong(2),
                        "allDay" to (c.getInt(3) == 1),
                        "color" to c.getInt(4),
                        "calendar" to (c.getString(5) ?: ""),
                    ),
                )
            }
        }
        return out
    }

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode == REQUEST_CALENDAR) {
            pendingPermission?.success(grantResults.firstOrNull() == PackageManager.PERMISSION_GRANTED)
            pendingPermission = null
        }
    }

    companion object {
        private const val REQUEST_CALENDAR = 4201
    }
}
