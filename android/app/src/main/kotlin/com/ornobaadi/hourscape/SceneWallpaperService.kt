package com.ornobaadi.hourscape

import android.content.Context
import android.content.SharedPreferences
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Matrix
import android.graphics.Paint
import android.os.Handler
import android.os.Looper
import android.os.PowerManager
import android.os.SystemClock
import android.service.wallpaper.WallpaperService
import android.view.SurfaceHolder
import java.io.File
import kotlin.math.max
import kotlin.math.sin
import kotlin.random.Random

/**
 * Live wallpaper (P3-02): one place's scene under its real sky, lit by its
 * sun and moon. The still picture (sky, clouds, landmark) is rendered in
 * Dart by WidgetSync, with the same SceneRenderer as the app, into
 * `wallpaper_path` and refreshed every ~30 min and whenever the app opens.
 *
 * Rain, snow and lightning are live: Dart leaves them out of the picture and
 * writes their strength to `wallpaper_fx` ("rain,snow,thunder"); this service
 * animates them on top, with the same motion as the app's
 * SceneRenderer._precipitation. Frames are drawn only while the wallpaper is
 * visible, at 30 fps, and not at all in battery saver. With clear weather
 * nothing ticks.
 */
class SceneWallpaperService : WallpaperService() {
    override fun onCreateEngine(): Engine = SceneEngine()

    inner class SceneEngine : Engine(), SharedPreferences.OnSharedPreferenceChangeListener {
        private val prefs: SharedPreferences =
            applicationContext.getSharedPreferences("HomeWidgetPreferences", Context.MODE_PRIVATE)
        private val handler = Handler(Looper.getMainLooper())
        private val power = applicationContext.getSystemService(Context.POWER_SERVICE) as PowerManager
        private var bitmap: Bitmap? = null
        private var loadedPath: String? = null
        private var loadedStamp = 0L
        private var visible = false
        private val paint = Paint(Paint.FILTER_BITMAP_FLAG or Paint.ANTI_ALIAS_FLAG)
        private val start = SystemClock.elapsedRealtime()

        // Weather, 0..1.
        private var rain = 0f
        private var snow = 0f
        private var thunder = false

        // Particles: x0, y0 (0..1), speed, size/phase. Seeded, as in Dart.
        private var drops = FloatArray(0)
        private var flakes = FloatArray(0)

        private val rainPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply {
            color = Color.WHITE
            strokeCap = Paint.Cap.ROUND
        }
        private val snowPaint = Paint(Paint.ANTI_ALIAS_FLAG).apply { color = Color.argb(230, 255, 255, 255) }
        private val flashPaint = Paint()
        private val density = applicationContext.resources.displayMetrics.density

        private val frame = Runnable { draw() }

        override fun onCreate(surfaceHolder: SurfaceHolder) {
            super.onCreate(surfaceHolder)
            prefs.registerOnSharedPreferenceChangeListener(this)
            readFx()
            // Tells WidgetSync to keep the wallpaper picture fresh.
            if (!isPreview) prefs.edit().putBoolean("wallpaper_active", true).apply()
        }

        override fun onDestroy() {
            handler.removeCallbacks(frame)
            prefs.unregisterOnSharedPreferenceChangeListener(this)
            if (!isPreview) prefs.edit().putBoolean("wallpaper_active", false).apply()
            bitmap?.recycle()
            bitmap = null
            super.onDestroy()
        }

        override fun onVisibilityChanged(visible: Boolean) {
            this.visible = visible
            handler.removeCallbacks(frame)
            if (visible) draw()
        }

        override fun onSurfaceChanged(holder: SurfaceHolder, format: Int, width: Int, height: Int) {
            super.onSurfaceChanged(holder, format, width, height)
            handler.removeCallbacks(frame)
            draw()
        }

        override fun onSurfaceDestroyed(holder: SurfaceHolder) {
            handler.removeCallbacks(frame)
            super.onSurfaceDestroyed(holder)
        }

        override fun onSharedPreferenceChanged(p: SharedPreferences?, key: String?) {
            if (key == "wallpaper_fx") readFx()
            if (key == "wallpaper_path" || key == "wallpaper_stamp" || key == "wallpaper_fx") {
                handler.post {
                    handler.removeCallbacks(frame)
                    if (visible) draw()
                }
            }
        }

        private fun readFx() {
            val p = prefs.getString("wallpaper_fx", null)?.split(",")
            rain = p?.getOrNull(0)?.toFloatOrNull() ?: 0f
            snow = p?.getOrNull(1)?.toFloatOrNull() ?: 0f
            thunder = p?.getOrNull(2) == "1"
            val rnd = Random(99)
            drops = FloatArray((200 * rain).toInt() * 3) { rnd.nextFloat() }
            flakes = FloatArray((160 * snow).toInt() * 4) { rnd.nextFloat() }
        }

        private fun animated() = (rain > 0.01f || snow > 0.01f || thunder) && !power.isPowerSaveMode

        private fun load(): Bitmap? {
            val path = prefs.getString("wallpaper_path", null) ?: return bitmap
            val file = File(path)
            if (!file.exists()) return bitmap
            val stamp = file.lastModified()
            if (path != loadedPath || stamp != loadedStamp) {
                BitmapFactory.decodeFile(path)?.let {
                    bitmap?.recycle()
                    bitmap = it
                    loadedPath = path
                    loadedStamp = stamp
                }
            }
            return bitmap
        }

        private fun draw() {
            val holder = surfaceHolder
            val canvas = try {
                holder.lockCanvas()
            } catch (e: Exception) {
                null
            } ?: return
            val t = (SystemClock.elapsedRealtime() - start) / 1000f
            try {
                canvas.drawColor(Color.parseColor("#0E1220"))
                load()?.let { bmp ->
                    // Centre-crop to the screen.
                    val scale = max(canvas.width / bmp.width.toFloat(), canvas.height / bmp.height.toFloat())
                    val m = Matrix().apply {
                        postScale(scale, scale)
                        postTranslate((canvas.width - bmp.width * scale) / 2f, (canvas.height - bmp.height * scale) / 2f)
                    }
                    canvas.drawBitmap(bmp, m, paint)
                }
                if (animated()) weather(canvas, t)
            } finally {
                try {
                    holder.unlockCanvasAndPost(canvas)
                } catch (e: Exception) {
                }
            }
            if (visible && animated()) handler.postDelayed(frame, 33)
        }

        /** Mirrors SceneRenderer._precipitation and the lightning flash. */
        private fun weather(c: Canvas, t: Float) {
            val w = c.width.toFloat()
            val h = c.height.toFloat()
            if (rain > 0.01f) {
                val len = h * 0.03f
                rainPaint.alpha = ((0.35f + 0.15f * rain) * 255).toInt()
                rainPaint.strokeWidth = 1.2f * density
                var i = 0
                while (i + 2 < drops.size) {
                    val x0 = drops[i]
                    val y0 = drops[i + 1]
                    val sp = 0.9f + drops[i + 2] * 0.6f
                    val y = (((y0 + t * sp) % 1.1f) - 0.05f) * h
                    val x = ((x0 + y / h * 0.12f) % 1f) * w
                    c.drawLine(x, y, x - len * 0.18f, y - len, rainPaint)
                    i += 3
                }
            }
            if (snow > 0.01f) {
                var i = 0
                while (i + 3 < flakes.size) {
                    val x0 = flakes[i]
                    val y0 = flakes[i + 1]
                    val sp = 0.05f + flakes[i + 2] * 0.06f
                    val ph = flakes[i + 3] * 6.28f
                    val y = ((y0 + t * sp) % 1.05f) * h
                    val x = (((x0 + 0.015f * sin(t * 0.9f + ph)) % 1f + 1f) % 1f) * w
                    c.drawCircle(x, y, (1.2f + flakes[i + 3] * 1.8f) * density, snowPaint)
                    i += 4
                }
            }
            if (thunder) {
                // A soft brightening now and then (never more than 3 a second).
                val cycle = t % 9f
                val flash = when {
                    cycle < 0.12f -> 1f - cycle / 0.12f
                    cycle in 0.3f..0.4f -> 0.6f * (1f - (cycle - 0.3f) / 0.1f)
                    else -> 0f
                }
                if (flash > 0f) {
                    flashPaint.color = Color.argb((0.18f * flash * 255).toInt(), 255, 255, 255)
                    c.drawRect(0f, 0f, w, h, flashPaint)
                }
            }
        }
    }
}
