# HourScape release keep rules (P1-03).
# Home-screen widgets: the providers are referenced from the manifest (kept
# by aapt), but home_widget looks some classes up by name.
-keep class com.ornobaadi.hourscape.CityWidgetProvider { *; }
-keep class com.ornobaadi.hourscape.CityWidgetSmallProvider { *; }
-keep class es.antonborri.home_widget.** { *; }
# WorkManager starts the background Dart isolate through the plugin's
# worker class, found by name.
-keep class dev.fluttercommunity.workmanager.** { *; }
-keep class be.tramckrijte.workmanager.** { *; }
-keep class androidx.work.** { *; }
-dontwarn com.google.android.play.core.**
