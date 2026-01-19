# Dead Simple Player - Android Build Instructions

## 🚀 Quick Start (3 Steps)

### Step 1: Install System Dependencies (One-time setup)

Open terminal and run:

```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev python3-venv
```

This installs all the tools needed to build Android apps. Takes about 2-3 minutes.

### Step 2: Navigate to This Folder

```bash
cd /path/to/DeadSimplePlayer-Android
```

For example:
```bash
cd ~/Desktop/DeadSimplePlayer-Android
```

### Step 3: Run the Build Script

```bash
./build_android.sh
```

That's it! The script will:
- Create a virtual environment
- Install Buildozer
- Build your Android APK

**First build takes 15-30 minutes** (downloads Android SDK/NDK, ~2GB)
**Subsequent builds take 2-5 minutes**

☕ Grab a coffee and wait!

## 📱 After Build Completes

Your APK will be in:
```
bin/deadsimpleplayer-1.0.0-arm64-v8a-debug.apk
```

**To install on your phone:**
1. Copy the APK to your phone (USB, email, cloud storage, etc.)
2. Open the APK file on your phone
3. Allow "Install from unknown sources" if prompted
4. Install and grant storage permissions

## 🔧 Manual Build (Alternative)

If you prefer to run commands manually:

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install buildozer
pip install buildozer cython

# Build APK
buildozer -v android debug

# Find your APK
ls bin/*.apk
```

## 🐛 Troubleshooting

### Build fails?

```bash
# Clean previous build
buildozer android clean

# Try again
./build_android.sh
```

### "Permission denied" when running script?

```bash
chmod +x build_android.sh
./build_android.sh
```

### Need to rebuild after code changes?

```bash
# Quick rebuild (doesn't re-download SDK)
./build_android.sh
```

### Want to see less output?

```bash
# Remove -v flag for quieter output
buildozer android debug
```

## 📦 What's Included

- **main.py** - Your music player (Kivy version)
- **buildozer.spec** - Android build configuration
- **deadsimpleplayer.kv** - Styling (Dead Simple theme)
- **build_android.sh** - Automated build script
- **README_BUILD.md** - This file

## 🎨 Customization

### Change app name:
Edit `buildozer.spec`, line 4:
```
title = Your Custom Name
```

### Change version:
Edit `buildozer.spec`, line 14:
```
version = 1.0.1
```

### Add custom icon:
1. Create `icon.png` (512x512px recommended)
2. Edit `buildozer.spec`, add line:
```
icon.filename = icon.png
```

## 💾 Disk Space Requirements

- System dependencies: ~500 MB
- Android SDK/NDK: ~2 GB
- Build artifacts: ~1 GB
- **Total: ~3.5 GB**

Make sure you have at least 5 GB free space.

## 🔄 Building Updates

When you make changes to your app:

1. Edit `main.py` (make your changes)
2. Update version in `buildozer.spec` (e.g., 1.0.0 → 1.0.1)
3. Run `./build_android.sh`
4. New APK appears in `bin/` folder

## 📱 Testing on Phone

After installing the APK:
1. Open "Dead Simple Player"
2. Grant storage permissions when prompted
3. Navigate to `/storage/emulated/0/Music` (or your music folder)
4. Tap a song to play
5. Use PREV/NEXT buttons to navigate

## ⚙️ System Requirements

- Ubuntu/Debian/Zorin Linux (or derivatives)
- Python 3.8 or newer
- 5+ GB free disk space
- Internet connection for first build

## 🎵 Supported Audio Formats

On Android, the following formats work reliably:
- ✅ MP3
- ✅ OGG
- ✅ WAV
- ⚠️ FLAC (may not work on all devices)
- ⚠️ M4A (device-dependent)

## 📖 Additional Resources

- Buildozer docs: https://buildozer.readthedocs.io/
- Kivy docs: https://kivy.org/doc/stable/
- Python for Android: https://python-for-android.readthedocs.io/

## ❓ Questions?

Check the original `README_ANDROID.md` and `QUICKSTART.md` for more detailed information.

---

**Happy building! 🎵**
