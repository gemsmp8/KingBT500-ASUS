# ASUS BT500 physical test checklist

Keep the test phase isolated and record each result with timestamps.

1. **USB and match:** confirm `0b05:190e`, driver match, and interface/endpoint diagnostics.
2. **Controller initialization:** expect ROM `hci_ver=0x0a hci_rev=0x000b lmp_subver=0x8761`; after upload expect firmware identity `hci_rev=0xdfc6 lmp_subver=0xd922` (the actual displayed ordering may vary by macOS).
3. **Bluetooth activation and discovery:** check System Information and Bluetooth Settings; make the target device discoverable before scanning.
4. **Pairing/security:** pair keyboard and mouse; verify reconnect and input after reboot. Note any authentication, PIN, link-key, timeout, or HCI status errors from bluetoothd/BlueTool.
5. **Audio:** pair a headset, test output and microphone profiles separately.
6. **Sleep/wake:** test with USB port power maintained and with power removed; note if firmware upload re-runs after wake or requires replug/reboot.
7. **Reconnect:** disconnect/reconnect, reboot, and compare.

A firmware upload success only establishes that firmware was transferred and the controller reset. It does not prove pairing, authentication, ACL/SCO, or reconnection.

Collect data with `sudo ./scripts/collect-diagnostics.sh`. Before sharing logs, review them for machine names, device addresses, and other identifying details.
