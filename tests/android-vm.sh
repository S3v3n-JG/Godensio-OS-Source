#!/bin/sh
# Runs inside a Debian 13 VM (same kernel family as Godensio OS): sets up Waydroid like godensio-android-setup and installs an .apk
exec > /dev/ttyS1 2>&1   # second serial port: no login prompt there to cut the output
set -x
echo "== GODENSIO ANDROID TEST START"
modprobe binder_linux devices=binder,hwbinder,vndbinder; ls /dev/binder* /dev/binderfs 2>/dev/null
export DEBIAN_FRONTEND=noninteractive
apt-get update && apt-get install -y curl ca-certificates weston dbus-user-session dbus-x11 pipewire-audio wireplumber pipewire-pulse
curl -s https://repo.waydro.id | bash -s trixie || curl -s https://repo.waydro.id | bash
apt-get install -y waydroid
# Same steps as Godensio's own Android setup (without the password prompt)
sed -e "s/^pkexec sh -c '/sh -c '/" -e '/kdialog/d' /root/godensio-android-setup > /tmp/gas && sh /tmp/gas --quiet && echo "== ANDROID LAYER: OK"
grep -A3 properties /var/lib/waydroid/waydroid.cfg
apt-get install -y lxc >/dev/null 2>&1; lxc-checkconfig | grep -iE "missing|required" | head -20
systemctl start waydroid-container
mkdir -p /run/user/0 && chmod 700 /run/user/0
export XDG_RUNTIME_DIR=/run/user/0 WAYLAND_DISPLAY=wayland-0
cp /root/android-session.sh /tmp/s.sh 2>/dev/null; dbus-run-session -- sh /root/android-session.sh
echo "== LXC LOG"; timeout 20 lxc-start -P /var/lib/waydroid/lxc -n waydroid -F -l DEBUG -o /tmp/lxc.log; grep -iE "error|fail" /tmp/lxc.log | tail -25
echo "== WAYDROID LOG"; tail -60 /var/lib/waydroid/waydroid.log; journalctl -u waydroid-container --no-pager | tail -30
echo "== GODENSIO ANDROID TEST END"
poweroff
