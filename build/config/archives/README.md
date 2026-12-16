Extra repositories are added by hook 0010-repository-keys.hook.chroot during the build:
* Waydroid (Android layer): https://repo.waydro.id/waydroid.gpg
* Godensio update channel: turned on when branding/keys/godensio-archive.gpg is copied to
  build/config/includes.chroot/usr/share/keyrings/ (make it once with `gpg --export`; keep the private key as a GitHub secret).
Firefox ESR comes from Debian itself, so it needs no extra repository.
