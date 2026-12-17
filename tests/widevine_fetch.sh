#!/bin/sh
# Opens a Widevine page in a normal Firefox profile, like a user would, and waits for Firefox to fetch the Widevine module
P=/tmp/wvprofile; mkdir -p $P
cat > $P/user.js <<'J'
user_pref("media.gmp.log.dump", true);
user_pref("media.gmp.log.level", "All");
user_pref("browser.dom.window.dump.enabled", true);
J
xvfb-run -a dbus-launch --exit-with-session firefox-esr --profile $P "https://shaka-player-demo.appspot.com/demo/#asset=https://storage.googleapis.com/shaka-demo-assets/angel-one-widevine/dash.mpd;play" > /tmp/ff.log 2>&1 &
for i in $(seq 1 40); do ls -d $P/gmp-widevinecdm/*/ 2>/dev/null && break; sleep 10; done
echo "waited $((i*10)) s"
pkill -x firefox-esr || true; sleep 5
grep -iE "gmp|widevine|eme" /tmp/ff.log | grep -v "^\s*$" | head -40
ls -R $P/gmp-widevinecdm 2>/dev/null | head
