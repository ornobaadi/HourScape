"""Adds INTERNET permission, predictive back and the home-screen widget
receivers (and the widget configure action) to the Flutter-generated AndroidManifest.xml, and names the app
"HourScape". Safe to run more than once."""
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "android/app/src/main/AndroidManifest.xml"
s = open(path, encoding="utf-8").read()

perm = '<uses-permission android:name="android.permission.INTERNET" />'
if "android.permission.INTERNET" not in s:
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

open(path, "w", encoding="utf-8").write(s)
print("patched", path)
