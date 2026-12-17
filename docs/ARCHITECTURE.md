# How Godensio OS fits together

**Base:** Debian 13 (trixie), KDE Plasma 6 on Wayland, all of it behind the Godensio look.

**Look:** *Receiver*, copied from the Godensio landing page (brushed aluminium, walnut frame, amber dial window, red needle, Archivo). *Liquid Glass* and the launcher's 8 accent colors come from Godensio Launcher. The logo watermark sits on both wallpapers.

**Start:** `org.godensio.start`, Metro live tiles in 1×1, 2×1 and 2×2 sizes. Live tiles flip to show their back face (recent file, now playing, next event, weather, new mail). Users pin their own apps. In tablet mode Start fills the screen.

**Live Activities:** `org.godensio.live`, a dial-window pill on the panel for what is happening now: music (any media player), downloads, updates and Godensio Link file transfers, with progress.

**Adaptive layout:** Plasma switches to tablet mode on its own when a keyboard is removed or the screen is touch only (bigger targets, on-screen keyboard, rotation through `iio-sensor-proxy`). Phone and TV layouts are the next step (Plasma Mobile and Plasma Bigscreen).

**Local profile:** the installer (Calamares) creates one local account on the device, with a name and a password or 4-digit PIN. Nothing goes to an online account. The sign-in screen (`sddm/themes/godensio`) shows the profile and asks for the PIN.

**Updates without reinstalling:** `unattended-upgrades` updates the OS, Godensio packages, Firefox ESR and the Android layer every day; a Flatpak timer updates Store apps. A Timeshift snapshot is taken before packages change (`/usr/lib/godensio/snapshot-before-update`), and Debian keeps the previous kernel as a backup boot option.

**Apps:** every Godensio desk is preinstalled (hook 0040) and opens in its own app window. Debian apps and Flathub apps come through Discover. Android apps run in Waydroid; Windows programs run in Wine, which downloads once (about 700 MB) the first time a Windows program is installed. Double-clicking an `.apk`, `.exe`, `.msi` or `.deb` opens `godensio-install`.

**Drivers:** most come with the kernel and Debian firmware. `godensio-drivers` runs the hardware check and offers extra drivers such as NVIDIA's.

**DRM:** see `WIDEVINE.md`.
