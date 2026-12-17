// Godensio layout: Start (Metro tiles) + taskbar + Live Activities + tray + dial clock
var desktopsArray = desktopsForActivity(currentActivity());
for (var j = 0; j < desktopsArray.length; j++) {
  desktopsArray[j].wallpaperPlugin = "org.kde.image";
  desktopsArray[j].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
  desktopsArray[j].writeConfig("Image", "file:///usr/share/wallpapers/GodensioReceiver/");
}
var panel = new Panel;
panel.location = "bottom";
panel.height = Math.round(gridUnit * 3.4);
panel.floating = true;
panel.lengthMode = "fill";
var start = panel.addWidget("org.godensio.start");
start.globalShortcut = "Alt+F1";   // the Windows/Meta key opens Start
var tasks = panel.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", ["applications:org.kde.dolphin.desktop","applications:firefox-esr.desktop","applications:godensio-office-desk.desktop","applications:godensio-teacher-desk.desktop","applications:godensio-mix-desk.desktop","applications:godensio-email-desk.desktop","applications:org.kde.discover.desktop","applications:systemsettings.desktop"]);
panel.addWidget("org.kde.plasma.panelspacer");
panel.addWidget("org.godensio.live");
panel.addWidget("org.kde.plasma.systemtray");
panel.addWidget("org.kde.plasma.digitalclock");
