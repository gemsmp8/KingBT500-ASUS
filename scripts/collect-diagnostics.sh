#!/bin/bash
set -eu
OUT="${1:-$PWD/ASUSBT500-diagnostics-$(date +%Y%m%d-%H%M%S)}"
mkdir -p "$OUT"
{
  date
  sw_vers
  uname -a
  system_profiler SPUSBDataType
  system_profiler SPBluetoothDataType
  ioreg -p IOUSB -l -w0
  ioreg -l -w0 | grep -i -C 4 'ASUSBT500Firmware\|bluetoothExternalDongleFailed' || true
  kextstat 2>/dev/null | grep -i 'ASUSBT500\|BlueToolFixup\|Lilu' || true
  nvram -p | grep -i bluetooth || true
} > "$OUT/system.txt" 2>&1
sudo log show --last boot --style compact --predicate 'eventMessage CONTAINS "ASUSBT500Firmware"' > "$OUT/driver.log" 2>&1 || true
sudo log show --last 2h --style compact --predicate 'process == "bluetoothd" OR process == "BlueTool"' > "$OUT/bluetooth.log" 2>&1 || true
tar -czf "$OUT.tar.gz" -C "$(dirname "$OUT")" "$(basename "$OUT")"
echo "Wrote $OUT.tar.gz"
