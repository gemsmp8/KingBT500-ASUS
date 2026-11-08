#!/bin/bash
set -e
echo "Building KingBT500 kext for ASUS USB-BT500..."
echo ""
cd "$(dirname "$0")/../"
make clean
make
echo ""
echo "✓ Build complete: RTLBluetoothFirmware.kext"
