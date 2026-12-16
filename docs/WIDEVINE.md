# Protected streaming (Widevine) on Godensio OS

## What works on PCs and laptops: Widevine L3

* Firefox ESR comes from Debian. Its DRM setting is turned on and locked by `/etc/firefox/policies/policies.json`.
* The first time a protected video plays, Firefox downloads the Widevine module from Google by itself. Godensio does not ship the module, because it may only be distributed by Google.
* `godensio-drm-status` shows whether Widevine is installed, the security level, Secure Boot and TPM.
* Quality is decided by each service. On Linux, Netflix allows up to 720p in Firefox and Chrome; Opera on Linux is allowed 1080p. 4K needs L1.

## What L1 needs (for a future Godensio device)

L1 is given to a **device**, not to an operating system. A Godensio TV box, tablet or mini-PC could get it if:

1. The chip has a Trusted Execution Environment (for example ARM TrustZone with OP-TEE) and a secure video path, so decoded video never leaves protected memory.
2. Secure Boot is on from the first bootloader up (Godensio OS already ships shim and signed GRUB for this).
3. The device has HDCP 2.2 on its video output for HD and 4K.
4. Godensio signs the Widevine agreement with Google, or works through an accredited partner (a "3PL" such as Irdeto) that handles integration, testing, key provisioning and certification.
5. The vendor OEMCrypto library runs inside the TEE. Godensio OS already has its place: `/usr/lib/godensio/drm/` (`oemcrypto-check` and `liboemcrypto.so`). When present, `godensio-drm-status` reports L1.

## Checklist before applying for L1

- [ ] Hardware chosen with TEE and secure video path
- [ ] Secure Boot chain signed with the Godensio key
- [ ] HDCP 2.2 output tested
- [ ] Widevine agreement or 3PL partner signed
- [ ] OEMCrypto built for the device and placed in `/usr/lib/godensio/drm/`
- [ ] Device passes the Widevine test suite
