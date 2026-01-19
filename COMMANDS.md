# Quick Command Reference

## First Time Setup
```bash
# Install system dependencies (run once)
sudo apt update && sudo apt install -y git zip unzip openjdk-17-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev python3-venv
```

## Build APK (Every time)
```bash
# Easy way - use the script
./build_android.sh

# Manual way
python3 -m venv venv
source venv/bin/activate
pip install buildozer cython
buildozer -v android debug
```

## After Build
```bash
# Find your APK
ls bin/*.apk

# Copy to phone and install
```

## Common Commands
```bash
# Clean build (if errors)
buildozer android clean

# Rebuild
./build_android.sh

# Check buildozer version
buildozer version

# View build log
cat .buildozer/android/platform/build-*/build.log
```

## File Locations
- **APK Output**: `bin/deadsimpleplayer-*.apk`
- **Build logs**: `.buildozer/android/platform/build-*/build.log`
- **Downloaded SDK**: `.buildozer/android/platform/`

That's it! Just run `./build_android.sh` and wait. ☕
