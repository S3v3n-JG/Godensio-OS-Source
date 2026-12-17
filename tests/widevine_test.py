# Plays a Widevine-protected stream in Firefox ESR with the Godensio policies and saves a screenshot
import time, json, sys
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
o = Options(); o.binary_location = "/usr/bin/firefox-esr"
import os
if os.path.isdir("/tmp/wvprofile"): o.profile = "/tmp/wvprofile"   # profile where Firefox already fetched Widevine on its own
# Test drivers turn the Widevine download off; put back Firefox's normal settings
for k,v in {"media.gmp-manager.updateEnabled":True,
  "media.gmp-manager.url":"https://aus5.mozilla.org/update/3/GMP/%VERSION%/%BUILD_ID%/%BUILD_TARGET%/%LOCALE%/%CHANNEL%/%OS_VERSION%/%DISTRIBUTION%/%DISTRIBUTION_VERSION%/update.xml",
  "media.gmp-provider.enabled":True,"media.gmp-widevinecdm.autoupdate":True,"media.gmp-manager.lastCheck":0,
  "media.gmp-manager.checkContentSignature":True}.items(): o.set_preference(k,v)
d = webdriver.Firefox(options=o)
d.set_window_size(1280, 800)
res = {}
try:
    d.get("https://example.com/")
    ks = None
    for i in range(60):  # Firefox fetches the Widevine module in the background after start
        ks = d.execute_async_script("""const cb=arguments[0];
          navigator.requestMediaKeySystemAccess('com.widevine.alpha',[{initDataTypes:['cenc'],
            videoCapabilities:[{contentType:'video/mp4;codecs="avc1.42E01E"'}]}])
          .then(a=>cb('ok '+a.keySystem)).catch(e=>cb('no '+e.name));""")
        if ks.startswith("ok"): break
        time.sleep(5)
    res["widevine"] = ks
    d.execute_script("""document.body.innerHTML='<h1>Godensio OS · Widevine test</h1><video id=v width=960 autoplay muted controls></video><p id=s>loading</p>';
      const s=document.createElement('script');s.src='https://cdnjs.cloudflare.com/ajax/libs/shaka-player/4.11.7/shaka-player.compiled.js';
      s.onload=async()=>{const p=new shaka.Player();await p.attach(document.getElementById('v'));
        p.configure({drm:{servers:{'com.widevine.alpha':'https://cwip-shaka-proxy.appspot.com/no_auth'}}});
        try{await p.load('https://storage.googleapis.com/shaka-demo-assets/angel-one-widevine/dash.mpd');document.getElementById('s').textContent='playing'}
        catch(e){document.getElementById('s').textContent='error '+e.code}};
      document.head.appendChild(s);""")
    time.sleep(25)
    res["status"] = d.execute_script("return document.getElementById('s').textContent")
    res["currentTime"] = d.execute_script("return document.getElementById('v').currentTime")
    res["decoded_frames"] = d.execute_script("var q=document.getElementById('v').getVideoPlaybackQuality&&document.getElementById('v').getVideoPlaybackQuality();return q?q.totalVideoFrames:-1")
    d.save_screenshot("shots/widevine.png")
finally:
    print(json.dumps(res)); open("shots/widevine.json","w").write(json.dumps(res, indent=1)); d.quit()
sys.exit(0 if res.get("currentTime",0) > 3 else 1)
