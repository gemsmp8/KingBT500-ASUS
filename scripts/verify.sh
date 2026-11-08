#!/bin/bash
echo "KingBT500 Installation Verification"
echo ""
echo "1. Checking kext in EFI..."
if [ -d "/Volumes/EFI/EFI/OC/Kexts/RTLBluetoothFirmware.kext" ]; then
    echo "✓ Kext found"
else
    echo "✗ Kext not found in EFI"
fi
echo ""
echo "2. Checking boot log..."
log show --last boot --predicate 'eventMessage CONTAINS "RTLBluetoothFirmware"' | tail -5
echo ""
echo "3. Checking Bluetooth..."
system_profiler SPBluetoothDataType | head -10
