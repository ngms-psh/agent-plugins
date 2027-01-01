#!/usr/bin/env bash
# Fetch the newest texts of all three sources and rebuild data/ and the word list.
# Needs curl, unzip, awk and python3, about 8 GB of free disk and 2 to 5 minutes.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
raw=https://raw.githubusercontent.com

echo "Google"
mkdir "$work/android"
android() {  # name, folder with values/ and values-da/
  for v in values values-da; do
    curl -fsSL --retry 2 --max-time 60 "$raw/$2/$v/strings.xml" -o "$work/android/$1.$v.xml" || echo "  missing: $1 $v"
  done
}
for app in Settings Contacts Calendar Email SoundRecorder; do
  android "${app,,}" "aosp-mirror/platform_packages_apps_${app,,}/master/res" &
done
base=aosp-mirror/platform_frameworks_base/master
android framework $base/core/res/res &
android systemui $base/packages/SystemUI/res &
android keyguard $base/packages/SystemUI/res-keyguard &
android settingslib $base/packages/SettingsLib/res &
android packageinstaller $base/packages/PackageInstaller/res &
for app in DeskClock Messaging Gallery2 DocumentsUI Launcher3; do
  android "${app,,}" "LineageOS/android_packages_apps_$app/HEAD/res" &
done
android calculator LineageOS/android_packages_apps_ExactCalculator/HEAD/res &
android permissioncontroller LineageOS/android_packages_modules_Permission/HEAD/PermissionController/res &
android printspooler LineageOS/android_frameworks_base/HEAD/packages/PrintSpooler/res &
android dialer LineageOS/android_packages_apps_Dialer/HEAD/java/com/android/dialer/app/res &
android bluetooth LineageOS/android_packages_modules_Bluetooth/HEAD/android/app/res &
wait
python3 "$here/tools/build_sources.py" google "$work/android"

echo "Microsoft"
curl -fsSL --retry 2 -o "$work/ms.zip" https://download.microsoft.com/download/b/2/d/b2db7a7c-8d33-47f3-b2c1-ee5e6445cf45/MicrosoftTermCollection.zip
unzip -qo "$work/ms.zip" '*DANISH*' -d "$work/ms"
python3 "$here/tools/build_sources.py" microsoft "$(find "$work/ms" -iname '*danish*.tbx' | head -1)"

echo "Apple"
apple=$raw/kishikawakatsumi/applelocalization-data/HEAD/data.sql
# The newest iOS is the last table, and the parts are named aa, ab, ac ...
mapfile -t parts < <(echo {a..z}{a..z} | tr ' ' '\n' |
  xargs -P 16 -I{} sh -c "curl -fs --max-time 30 -r 0-0 -o /dev/null '$apple.{}' && echo {}" | sort)
echo "  ${#parts[@]} parts"
start=${#parts[@]}; table=
while (( start > 0 )); do
  start=$(( start - 1 )); p=${parts[start]}
  curl -fsSL --retry 2 -o "$work/part.$p" "$apple.$p"
  table=$(grep -a '^COPY ios' "$work/part.$p" | tail -1 | cut -d' ' -f2) && [ -n "$table" ] && break
done
echo "  $table"
for p in "${parts[@]:start}"; do cat "$work/part.$p"; done |
  awk -F'\t' -v t="$table" '/^COPY /{keep = index($0, "COPY " t " ") == 1; next}
    keep && ($5 == "da" || $5 ~ /^en/) {print t "\t" $2 "\t" $3 "\t" $4 "\t" $5 "\t" $6 "\t" $7}' > "$work/apple.tsv"
python3 "$here/tools/build_sources.py" apple "$work/apple.tsv"

echo "Word list"
python3 "$here/tools/build_terms.py"
