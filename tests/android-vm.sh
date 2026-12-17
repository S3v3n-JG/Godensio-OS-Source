#!/bin/sh
# Runs inside a Debian 13 VM (same kernel family as Godensio OS): sets up Waydroid like godensio-android-setup and installs an .apk
exec > /dev/ttyS1 2>&1   # second serial port: no login prompt there to cut the output
set -x
echo "== GODENSIO ANDROID TEST START"
modprobe binder_linux devices=binder,hwbinder,vndbinder; ls /dev/binder* /dev/binderfs 2>/dev/null
export DEBIAN_FRONTEND=noninteractive
apt-get update && apt-get install -y curl ca-certificates weston dbus-user-session dbus-x11
curl -s https://repo.waydro.id | bash -s trixie || curl -s https://repo.waydro.id | bash
apt-get install -y waydroid
waydroid init && echo "== ANDROID LAYER: OK"
apt-get install -y lxc >/dev/null 2>&1; lxc-checkconfig | grep -iE "missing|required" | head -20
systemctl start waydroid-container
mkdir -p /run/user/0 && chmod 700 /run/user/0
export XDG_RUNTIME_DIR=/run/user/0 WAYLAND_DISPLAY=wayland-0
cp /root/android-session.sh /tmp/s.sh 2>/dev/null; dbus-run-session -- sh /root/android-session.sh
echo "== WAYDROID LOG"; tail -60 /var/lib/waydroid/waydroid.log; journalctl -u waydroid-container --no-pager | tail -30
echo "== GODENSIO ANDROID TEST END"
poweroff
