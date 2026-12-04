package com.ornobaadi.hourscape

import android.content.Context
import android.content.SharedPreferences
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Color
import android.graphics.Matrix
import android.graphics.Paint
import android.os.Handler
import android.os.Looper
import android.service.wallpaper.WallpaperService
import android.view.SurfaceHolder
import java.io.File

/**
 * Live wallpaper (P3-02): one place's scene under its real sky, lit by its
 * sun and moon. The picture is rendered in Dart by WidgetSync (the same
 * SceneRenderer as the app and widgets) into `wallpaper_path` and refreshed
 * every ~30 min and whenever the app opens; this service only draws it,
 * centre-cropped, when the home screen shows it. No ticking, no battery cost
 * while hidden.
 */
class SceneWallpaperService : WallpaperService() {
    override fun onCreateEngine(): Engine = SceneEngine()

    inner class SceneEngine : Engine(), SharedPreferences.OnSharedPreferenceChangeListener {
        private val prefs: SharedPreferences =
            applicationContext.getSharedPreferences("HomeWidgetPreferences", Context.MODE_PRIVATE)
        private val handler = Handler(Looper.getMainLooper())
        private var bitmap: Bitmap? = null
        private var loadedPath: String? = null
        private var loadedStamp = 0L
        private var visible = false
        private val paint = Paint(Paint.FILTER_BITMAP_FLAG or Paint.ANTI_ALIAS_FLAG)

        override fun onCreate(surfaceHolder: SurfaceHolder) {
            super.onCreate(surfaceHolder)
            prefs.registerOnSharedPreferenceChangeListener(this)
            // Tells WidgetSync to keep the wallpaper picture fresh.
            if (!isPreview) prefs.edit().putBoolean("wallpaper_active", true).apply()
        }

        override fun onDestroy() {
            prefs.unregisterOnSharedPreferenceChangeListener(this)
            if (!isPreview) prefs.edit().putBoolean("wallpaper_active", false).apply()
            bitmap?.recycle()
            bitmap = null
            super.onDestroy()
        }

        override fun onVisibilityChanged(visible: Boolean) {
            this.visible = visible
            if (visible) draw()
        }

        override fun onSurfaceChanged(holder: SurfaceHolder, format: Int, width: Int, height: Int) {
            super.onSurfaceChanged(holder, format, width, height)
            draw()
        }

        override fun onSharedPreferenceChanged(p: SharedPreferences?, key: String?) {
            if (key == "wallpaper_path" || key == "wallpaper_stamp") handler.post { if (visible) draw() }
        }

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
            try {
                canvas.drawColor(Color.parseColor("#0E1220"))
                load()?.let { bmp ->
                    // Centre-crop to the screen.
                    val scale = maxOf(canvas.width / bmp.width.toFloat(), canvas.height / bmp.height.toFloat())
                    val m = Matrix().apply {
                        postScale(scale, scale)
                        postTranslate((canvas.width - bmp.width * scale) / 2f, (canvas.height - bmp.height * scale) / 2f)
                    }
                    canvas.drawBitmap(bmp, m, paint)
                }
            } finally {
                holder.unlockCanvasAndPost(canvas)
            }
        }
    }
}
