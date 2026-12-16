# Godensio shell

The Godensio desktop is KDE Plasma 6 with these Godensio parts on top:

| Part | Source |
|---|---|
| Start with Metro live tiles | `build/config/includes.chroot/usr/share/plasma/plasmoids/org.godensio.start/` |
| Live Activities pill | `build/config/includes.chroot/usr/share/plasma/plasmoids/org.godensio.live/` |
| Receiver look (default) | `build/config/includes.chroot/usr/share/plasma/look-and-feel/org.godensio.receiver/` |
| Liquid Glass look | `build/config/includes.chroot/usr/share/plasma/look-and-feel/org.godensio.liquidglass/` |
| Sign-in screen | `build/config/includes.chroot/usr/share/sddm/themes/godensio/` |
| Boot animation | `build/config/includes.chroot/usr/share/plymouth/themes/godensio/` + `branding/boot/` |

Try the widgets on any Plasma 6 computer without building the ISO:

```
kpackagetool6 -t Plasma/Applet -i build/config/includes.chroot/usr/share/plasma/plasmoids/org.godensio.start
plasmawindowed org.godensio.start
```
