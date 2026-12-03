#!/usr/bin/env bash
# ReMaf2 X — Mafia II launcher (Wine/compatibility-layer based), reproducible build.
# Clones the GPL-3 base at a pinned commit, applies our patch, trims bundled payloads
# (they are downloaded on first start instead), regenerates icon + control layouts,
# builds and signs (v1+v2) with ../mafia2/.signing_keys.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${WORK:-$HERE/work}"
BASE_REPO=https://github.com/The412Banner/Bannerlator.git
BASE_COMMIT=8b118469563c46304eb23f6015e311d906aa3604
VERSION=1.1.0
SDK="${ANDROID_HOME:-/opt/android-sdk}"
NDK_BIN="${NDK_BIN:-$(ls -d "$SDK"/ndk/*/toolchains/llvm/prebuilt/linux-x86_64/bin | tail -1)}"
BT="$(ls -d "$SDK"/build-tools/* | tail -1)"
KEYS="$HERE/../mafia2/.signing_keys"
[ -f "$KEYS/release.key.pem" ] || { echo "missing $KEYS/release.key.pem"; exit 1; }

if [ ! -d "$WORK/src/.git" ]; then
  git clone --filter=blob:none "$BASE_REPO" "$WORK/src"
fi
cd "$WORK/src"
git checkout -f -q "$BASE_COMMIT"
git clean -fdq -e app/src/main/jniLibs -e app/src/main/assets/imagefs.tar.zst
git apply "$HERE/remaf.patch"
xargs -a "$HERE/trim.list" rm -f
rm -f app/src/main/assets/imagefs.tar.zst
python3 "$HERE/tools/make_icon.py" app/src/main/res
python3 "$HERE/tools/make_profiles.py" app/src/main/assets/inputcontrols/profiles
python3 "$HERE/tools/make_control_icons.py" app/src/main/assets/inputcontrols/icons

# JNI input writer (Rust)
if [ ! -f app/src/main/jniLibs/arm64-v8a/libbannerin.so ]; then
  rustup target add aarch64-linux-android
  (cd app/src/main/cpp/bannerin && NDK_BIN="$NDK_BIN" bash ci/build.sh android)
  find app/src/main/cpp/bannerin -name libbannerin.so -path '*aarch64*' -exec cp {} app/src/main/jniLibs/arm64-v8a/ \; -quit
fi

./gradlew --no-daemon -q --no-configuration-cache :app:assembleStandardDebug
APK=app/build/outputs/apk/standard/debug/app-standard-debug.apk
OUT="$HERE/../output"; mkdir -p "$OUT"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
openssl pkcs8 -topk8 -nocrypt -in "$KEYS/release.key.pem" -outform DER -out "$TMP/k.pk8"
"$BT/zipalign" -f -p 4 "$APK" "$TMP/a.apk"
"$BT/apksigner" sign --key "$TMP/k.pk8" --cert "$KEYS/release.cert.pem" \
  --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled false \
  --out "$OUT/ReMaf2 X $VERSION.apk" "$TMP/a.apk"
rm -f "$OUT/ReMaf2 X $VERSION.apk.idsig"
ls -l "$OUT/ReMaf2 X $VERSION.apk"
