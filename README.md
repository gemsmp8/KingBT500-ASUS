# KingBT500-ASUS

**Bluetooth audio confirmed on one Intel Hackintosh running macOS Tahoe 26 with ASUS USB-BT500.** This remains an experimental driver.

Experimental macOS firmware initializer for ASUS USB-BT500 (USB VID:PID
`0b05:190e`), derived from the GPL-2.0-or-later
[bennetzakaria/RTLBluetoothFirmware](https://github.com/bennetzakaria/RTLBluetoothFirmware)
project. Firmware upload is the kernel extension's job; macOS Bluetooth services,
with BlueToolFixup, handle pairing, authentication, encryption, keys, ACL/SCO and
reconnection after the controller is handed off.

## Hardware evidence

Linux upstream's `btusb.c` identifies `0b05:190e` as ASUS USB-BT500 and
enables Realtek wideband-speech support. The upstream Linux Realtek table maps
the RTL8761BU/V USB controller to ROM identity `hci_ver=0x0a`,
`hci_rev=0x000b`, `lmp_subver=0x8761`, and firmware `rtl8761bu_fw` plus
configuration. [Linux btusb.c](https://github.com/torvalds/linux/blob/master/drivers/bluetooth/btusb.c),
[Linux btrtl.c](https://github.com/torvalds/linux/blob/master/drivers/bluetooth/btrtl.c),
[upstream ASUS device patch](https://lists.ubuntu.com/archives/kernel-team/2022-June/130847.html).
This supports using the UB500-family image and HCI upload flow. It does not
establish macOS physical functionality for every ASUS hardware revision.

## Implementation and verification state

- Implemented: ASUS native USB matching, RTL8761BU firmware/config selection,
  ROM detection, HCI firmware transfer and upload diagnostics.
- Build: successful Intel x86_64 build reported for commit `512338e75527f92fc6316c7a638d702393267447`.
- Physical testing: the maintainer confirmed successful speaker connection and music playback on macOS Tahoe 26 on 2026-11-30.
- Not yet verified: HID input, other audio devices, microphone, automatic reconnect, sleep/wake and long-term stability.
- AirDrop, Handoff and Continuity are not supported claims; Bluetooth alone does not provide the required Wi-Fi/AWDL functionality.

## Requirements and OpenCore

Requires macOS 26 Tahoe on Intel x86_64, OpenCore, Lilu and BlueToolFixup from
[BrcmPatchRAM releases (BlueToolFixup)](https://github.com/acidanthera/BrcmPatchRAM/releases/latest) and [Lilu releases](https://github.com/acidanthera/Lilu/releases/latest). Use
proper USB mapping and load in order: Lilu, BlueToolFixup, ASUSBT500Firmware.
Do not inject other firmware loaders for the same controller.

Back up EFI and config.plist before installation. In `Kernel -> Add`, set
BundlePath `ASUSBT500Firmware.kext`, ExecutablePath
`Contents/MacOS/ASUSBT500Firmware`, PlistPath `Contents/Info.plist`,
Arch `x86_64`, MinKernel `21.0.0`, Enabled `true`. Snapshot with
ProperTree or add manually.

Preserve current NVRAM. Some BlueToolFixup configurations use Data
`bluetoothExternalDongleFailed=00` and
`bluetoothInternalControllerInfo=0000000000000000000000000000` under
`7C436110-AB2A-4BBB-A880-FE41995C9F82`, with the same names in NVRAM Delete.
Apply only if current BlueToolFixup instructions or logs require them; don't
blindly delete unrelated Bluetooth NVRAM. Avoid disabling SIP or other security
features unless OpenCore specifically blocks injection, and retain original
settings for rollback.

Install the compiled kext from the Actions ZIP to `EFI/OC/Kexts`, update
OpenCore config, and reboot with the adapter connected. For rollback remove/disable
the kext and revert only the NVRAM edits made for this test. If boot is blocked,
use an OpenCore recovery USB to remove it.

## Step-by-step installation

1. Download `ASUSBT500-Tahoe-x86_64.zip` from the [Releases page](https://github.com/gemsmp8/KingBT500-ASUS/releases) and extract it.
2. Download compatible RELEASE builds of [Lilu](https://github.com/acidanthera/Lilu/releases) and [BlueToolFixup](https://github.com/acidanthera/BrcmPatchRAM/releases).
3. In macOS Terminal, run `diskutil list` to identify the EFI partition containing your active OpenCore installation. Mount it using `sudo diskutil mount diskXs1`, replacing the identifier with the actual EFI partition. Use `diskutil info diskXs1` to find its mount point.
4. Back up the entire EFI folder to another drive or your Desktop. Keep a bootable recovery EFI available.
5. Copy `ASUSBT500Firmware.kext`, `BlueToolFixup.kext` and, if absent or outdated, a compatible `Lilu.kext` into `EFI/OC/Kexts`. Disable any competing Bluetooth firmware loader for this adapter. Do not remove unrelated Ethernet drivers such as RealtekRTL8111.
6. Download [ProperTree](https://github.com/corpnewt/ProperTree), extract it and launch `ProperTree.command` (Python 3 with Tk may be required).
7. Open `EFI/OC/config.plist` in ProperTree. Use File > OC Snapshot (Cmd+R on macOS) and select the OC directory. Review any proposed changes before accepting them.
8. Under Kernel > Add, verify that Lilu, BlueToolFixup and ASUSBT500Firmware are enabled in that order. Set the ASUS entry's Arch to x86_64 and MinKernel to 21.0.0 as described above. Preserve unrelated settings. Save the plist.
9. Reboot with the adapter connected to a mapped USB port. Open System Settings > Bluetooth, pair a device and test actual connectivity. For a speaker, select it under Sound > Output and play audio.

### Troubleshooting and rollback

If Bluetooth discovers devices but cannot connect, collect the diagnostics below before changing settings. Check USB enumeration, firmware initialization and the post-upload firmware version. Share logs only after removing identifying information. To roll back, restore your backed-up EFI or disable the ASUS kext in Kernel > Add and remove its bundle. Revert any test-specific NVRAM changes.

## Firmware

The Realtek binaries are not stored in this repository. The build fetches the
`linux-firmware` RTL8761BU firmware and configuration and checks size, signature
and SHA-256 against values published by
[gevuz/RTL8761BTFirmware](https://github.com/gevuz/RTL8761BTFirmware). Separate
Realtek firmware licensing applies; see that project's `LICENCE.rtlwifi_firmware.txt`.

## Diagnostics

```sh
sudo ./scripts/collect-diagnostics.sh
sudo log show --last boot --style compact --predicate 'eventMessage CONTAINS "ASUSBT500Firmware"'
system_profiler SPUSBDataType
system_profiler SPBluetoothDataType
```

Follow `docs/HARDWARE_TESTING.md`. Firmware upload success proves initialization
only, not pairing or working Bluetooth connectivity.

## Attribution and license

Derived loader code: bennetzakaria/RTLBluetoothFirmware, GPL-2.0-or-later.
Protocol reference: Linux kernel `btrtl.c` / `btusb.c`, GPL-2.0.
Lilu and BlueToolFixup copyrights and licenses remain with acidanthera. See
[LICENSE](LICENSE) and linked upstream repositories.
