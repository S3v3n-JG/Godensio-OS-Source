#!/bin/sh
# Runs inside a D-Bus user session, like a signed-in Godensio user
set -x
pipewire & sleep 2; wireplumber & pipewire-pulse & sleep 4; ls -l $XDG_RUNTIME_DIR/pulse/
weston --backend=headless --socket=wayland-0 --width=1280 --height=800 & sleep 6
waydroid session start & 
for i in $(seq 1 180); do echo 'getprop sys.boot_completed' | waydroid shell 2>/dev/null | grep -q 1 && break; sleep 5; done
waydroid status
echo 'logcat -d' | waydroid shell | grep -aiE 'FATAL|crash|SurfaceFlinger.*(error|fail)|gralloc|egl' | tail -40
curl -sSLo /tmp/fdroid.apk https://f-droid.org/F-Droid.apk
waydroid app install /tmp/fdroid.apk; sleep 15
waydroid app list | grep -i -A1 f-droid && echo "== APK INSTALL: OK"
waydroid app launch org.fdroid.fdroid; sleep 20
echo 'screencap -p /data/local/tmp/s.png' | waydroid shell && echo "== SCREENSHOT BEGIN" && base64 -w 0 /var/lib/waydroid/data/local/tmp/s.png 2>/dev/null || base64 -w0 ~/.local/share/waydroid/data/local/tmp/s.png; echo; echo "== SCREENSHOT END"
