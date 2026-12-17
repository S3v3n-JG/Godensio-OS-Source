# Status

Checked in this source (without building):
- All JSON, YAML and XML files parse.
- All shell scripts pass a syntax check.
- Every app launcher has a name, a command and an icon from the Godensio icon theme.
- No AI product names anywhere in the OS files.

Needs a real build and a test machine:
- [ ] `lb build` finishes and the ISO boots on UEFI and BIOS
- [ ] Boot animation timing on real hardware
- [ ] Start and Live Activities widgets load on Plasma 6 (they use Plasma's media and job models)
- [ ] Godensio desks open from their tiles (each desk opens its own folder in the web build: office/, email/, studio/, mastering/, video/)
- [ ] Stream Desk launcher points at its real address once it is published
- [x] Godensio apt channel signing key created (public key in the OS; private key is the GitHub secret GODENSIO_APT_KEY)
- [ ] Waydroid first-run download and APK install
- [ ] Wine install of a sample `.exe` and `.msi`
- [ ] Widevine download in Firefox and playback on a test stream
- [ ] ISO size against GitHub's 2 GB release-file limit (the workflow splits it if needed)
