#!/bin/bash

echo "================================================"
echo "Dead Simple Player - Android APK Builder"
echo "================================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if buildozer is installed
if ! command -v buildozer &> /dev/null; then
    echo "Installing buildozer and dependencies..."
    pip install buildozer cython
fi

echo ""
echo "Starting Android APK build..."
echo "This will take 15-30 minutes on first build."
echo "Subsequent builds will be much faster (2-5 min)"
echo ""

# Build the APK
buildozer -v android debug

if [ $? -eq 0 ]; then
    echo ""
    echo "================================================"
    echo "✅ BUILD SUCCESSFUL!"
    echo "================================================"
    echo ""
    echo "Your APK is located at:"
    echo "bin/deadsimpleplayer-1.0.0-arm64-v8a-debug.apk"
    echo ""
    echo "Transfer this APK to your Android phone and install it."
else
    echo ""
    echo "================================================"
    echo "❌ BUILD FAILED"
    echo "================================================"
    echo ""
    echo "Check the output above for errors."
    echo "Common fixes:"
    echo "1. Make sure system dependencies are installed (see README_BUILD.md)"
    echo "2. Try: buildozer android clean"
    echo "3. Then run this script again"
fi
