#!/bin/sh
# Runs inside a Debian 13 VM (same kernel family as Godensio OS): sets up Waydroid like godensio-android-setup and installs an .apk
exec > /dev/ttyS1 2>&1   # second serial port: no login prompt there to cut the output
set -x
echo "== GODENSIO ANDROID TEST START"
modprobe binder_linux devices=binder,hwbinder,vndbinder; ls /dev/binder* /dev/binderfs 2>/dev/null
export DEBIAN_FRONTEND=noninteractive
apt-get update && apt-get install -y curl ca-certificates weston
curl -s https://repo.waydro.id | bash -s trixie || curl -s https://repo.waydro.id | bash
apt-get install -y waydroid
waydroid init && echo "== ANDROID LAYER: OK"
systemctl start waydroid-container
mkdir -p /run/user/0 && chmod 700 /run/user/0
export XDG_RUNTIME_DIR=/run/user/0 WAYLAND_DISPLAY=wayland-0
weston --backend=headless --socket=wayland-0 --width=1280 --height=800 & sleep 6
waydroid session start & 
for i in $(seq 1 90); do waydroid shell getprop sys.boot_completed 2>/dev/null | grep -q 1 && break; sleep 5; done
waydroid status
curl -sSLo /tmp/fdroid.apk https://f-droid.org/F-Droid.apk
waydroid app install /tmp/fdroid.apk; sleep 15
waydroid app list | grep -i -A1 f-droid && echo "== APK INSTALL: OK"
waydroid app launch org.fdroid.fdroid; sleep 20
waydroid shell screencap -p /data/local/tmp/s.png && echo "== SCREENSHOT BEGIN" && base64 -w 0 /var/lib/waydroid/data/local/tmp/s.png 2>/dev/null || base64 -w0 ~/.local/share/waydroid/data/local/tmp/s.png; echo; echo "== SCREENSHOT END"
echo "== GODENSIO ANDROID TEST END"
poweroff
