"""Adds INTERNET permission, predictive back and the home-screen widget
receivers (and the widget configure action) to the Flutter-generated AndroidManifest.xml, and names the app
"HourScape". Safe to run more than once."""
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "android/app/src/main/AndroidManifest.xml"
s = open(path, encoding="utf-8").read()

for name in ["INTERNET",
             # P3-06 reminders: re-arm after a reboot; exact timing when the
             # user allows "Alarms & reminders" (never requested unasked).
             "RECEIVE_BOOT_COMPLETED", "SCHEDULE_EXACT_ALARM", "POST_NOTIFICATIONS"]:
    if f"android.permission.{name}" not in s:
        perm = f'<uses-permission android:name="android.permission.{name}" />'
        s = s.replace("<application", perm + "\n    <application", 1)

if "enableOnBackInvokedCallback" not in s:
    s = s.replace("<application", '<application\n        android:enableOnBackInvokedCallback="true"', 1)

s = s.replace('android:label="hourscape"', 'android:label="HourScape"', 1)

# (class name, label shown in the widget picker, provider info xml)
RECEIVERS = [
    ("CityWidgetProvider", "City clock", "city_widget_info"),
    ("CityWidgetSmallProvider", "City clock (small)", "city_widget_small_info"),
    ("CityWidgetLargeProvider", "Places (large)", "city_widget_large_info"),
]

# P2-04: the launcher opens MainActivity to pick a widget's place; home_widget
# reads the CONFIGURE intent and the app shows the picker.
configure = '<action android:name="android.appwidget.action.APPWIDGET_CONFIGURE" />'
if configure not in s:
    main = s.index('android:name=".MainActivity"')
    end = s.index("</activity>", main)
    s = s[:end] + f"""    <intent-filter>
                {configure}
            </intent-filter>
        """ + s[end:]

for cls, label, info in RECEIVERS:
    if f'".{cls}"' in s:
        continue
    receiver = f"""        <receiver
            android:name=".{cls}"
            android:exported="true"
            android:label="{label}">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
            </intent-filter>
            <meta-data
                android:name="android.appwidget.provider"
                android:resource="@xml/{info}" />
        </receiver>
"""
    i = s.rindex("</application>")
    s = s[:i].rstrip(" ") + receiver + "    " + s[i:]

# flutter_local_notifications receivers for scheduled reminders (P3-06).
if "ScheduledNotificationReceiver" not in s:
    rec = """        <receiver android:exported="false" android:name="com.dexterous.flutterlocalnotifications.ScheduledNotificationReceiver" />
        <receiver android:exported="false" android:name="com.dexterous.flutterlocalnotifications.ScheduledNotificationBootReceiver">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED"/>
                <action android:name="android.intent.action.MY_PACKAGE_REPLACED"/>
                <action android:name="android.intent.action.QUICKBOOT_POWERON" />
                <action android:name="com.htc.intent.action.QUICKBOOT_POWERON"/>
            </intent-filter>
        </receiver>
"""
    i = s.rindex("</application>")
    s = s[:i].rstrip(" ") + rec + "    " + s[i:]

open(path, "w", encoding="utf-8").write(s)
print("patched", path)
