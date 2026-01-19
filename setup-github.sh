#!/bin/bash
# Setup script for GitHub Actions build

echo "======================================"
echo "GitHub Actions Setup for Dead Simple Player"
echo "======================================"
echo ""

# Check if we're in the right directory
if [ ! -f "main.py" ] || [ ! -f "buildozer.spec" ]; then
    echo "❌ Error: Please run this script from the DeadSimplePlayer-Android folder"
    echo "   cd ~/Desktop/DeadSimplePlayer-Android"
    exit 1
fi

echo "✅ Found project files"
echo ""

# Create .github/workflows directory
echo "📁 Creating .github/workflows directory..."
mkdir -p .github/workflows

# Copy workflow file (you'll need to provide this)
if [ -f "build-android.yml" ]; then
    cp build-android.yml .github/workflows/
    echo "✅ Workflow file installed"
else
    echo "⚠️  build-android.yml not found - you'll need to create it manually"
fi

# Copy .gitignore
if [ -f ".gitignore" ]; then
    echo "✅ .gitignore already exists"
else
    if [ -f "gitignore" ]; then
        mv gitignore .gitignore
        echo "✅ .gitignore installed"
    else
        echo "⚠️  .gitignore not found - you'll need to create it manually"
    fi
fi

echo ""
echo "======================================"
echo "✅ Setup Complete!"
echo "======================================"
echo ""
echo "Next steps:"
echo "1. Initialize git: git init"
echo "2. Add files: git add ."
echo "3. Commit: git commit -m 'Initial commit'"
echo "4. Add remote: git remote add origin https://github.com/DeadSimpleSoftware/DeadSimplePlayer-Android.git"
echo "5. Push: git push -u origin main"
echo ""
echo "Or use GitHub Desktop for easier upload!"
echo ""
