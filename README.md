# Godensio OS

A Debian 13 (trixie) based operating system for PCs and laptops first, with adaptive layouts for tablets, phones and TVs.
Main look: **Receiver** (brushed aluminium, walnut frame, amber dial window, red needle), taken from the Godensio landing page.

## What is in this folder

| Folder | What it does |
|---|---|
| `build/` | The live-build project that makes the installable ISO (amd64 first, arm64 next). |
| `build/config/package-lists/` | Every package that goes into the OS. |
| `build/config/hooks/live/` | Scripts that run while the image is made (fonts, Godensio desks, Android layer, Windows layer, branding). |
| `build/config/includes.chroot/` | Files copied straight into the OS: themes, icons, boot animation, Start and Live Activities widgets, update rules, DRM settings. |
| `shell/` | Source of the Godensio Start (Metro live tiles) and Live Activities widgets. |
| `branding/` | Logo, icon set and boot-animation frames. |
| `docs/` | How each part works, including `WIDEVINE.md`. |
| `.github/workflows/build-iso.yml` | Builds the ISO on GitHub. Test builds get no version number; a version is given only on "push". |

## Build (when you are ready; nothing is compiled yet)

On a Debian 13 machine or in the GitHub workflow:

```
sudo apt install live-build
cd build
sudo lb clean --purge
sudo lb config
sudo lb build
```

The result is `godensio-os-<version>-amd64.hybrid.iso`.

## Releases

* Test builds: run the workflow with *release* off. The ISO is kept as a workflow file named `godensio-os-test-<commit>`, with no version number.
* Release: run the workflow with *release* on and a version. Only then is a version given and the ISO published to Godensio-Desk-Releases.
