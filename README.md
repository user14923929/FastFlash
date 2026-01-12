
# FastFlash

A GUI wrapper for Android Fastboot, designed for developers and enthusiasts.

## ⚠️ Warning

**This tool can brick your device if used incorrectly. Ensure you know what you're doing before proceeding.**

## Features

- 📱 Device detection
- 🔓/🔒 Bootloader unlock/lock
- ⚡ Flash images to partitions (boot, vendor_boot, dtbo, recovery)
- 🚀 Slot management (A/B)

# FastFlash

A GUI wrapper for Android Fastboot operations. Flash images, manage bootloader lock states, and control device slots with ease.

## Features

- 📱 Device detection
- 🔓/🔒 Bootloader unlock/lock
- ⚡ Flash images to partitions (boot, vendor_boot, dtbo, recovery)
- 🚀 Manage active slots (A/B)
- 🔄 Device reboot
- 📝 Command logging

## Requirements

- Python 3.x
- Android SDK Platform Tools (fastboot)
- Device in fastboot mode

## Usage

1. Install dependencies: `pip install tkinter`
2. Ensure fastboot is in PATH
3. Run: `python main.py`

## ⚠️ Warning

**This tool can brick your device.** Incorrect usage will render your smartphone unusable. Use at your own risk.

## License

MIT
