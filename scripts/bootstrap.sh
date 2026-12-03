#!/usr/bin/env bash
# One-time setup: generates the Flutter platform folders around this repo's
# files, adds dependencies at their latest versions, and installs the Android
# home-screen widget.
#
#   ./scripts/bootstrap.sh com.ornobaadi
#
set -euo pipefail
ORG="${1:-com.ornobaadi}"
NAME="hourscape"
cd "$(dirname "$0")/.."

# Keep our files safe from `flutter create`.
BACKUP="$(mktemp -d)"
for f in pubspec.yaml analysis_options.yaml README.md .gitignore lib/main.dart; do
  [ -f "$f" ] && mkdir -p "$BACKUP/$(dirname "$f")" && cp "$f" "$BACKUP/$f"
done

flutter create --org "$ORG" --project-name "$NAME" --platforms android,ios .

for f in pubspec.yaml analysis_options.yaml README.md .gitignore lib/main.dart; do
  [ -f "$BACKUP/$f" ] && cp "$BACKUP/$f" "$f"
done
rm -f test/widget_test.dart   # template test references the counter app

flutter pub add flutter_riverpod http timezone shared_preferences path_provider home_widget workmanager
flutter pub add dev:flutter_lints

# Android home-screen widgets (Kotlin, layouts, manifest receivers)
python3 scripts/install_widget.py "$ORG.$NAME"

flutter pub get
flutter analyze || true
flutter test
echo
echo "Done. Run:  flutter run"
