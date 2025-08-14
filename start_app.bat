@echo off
title AI Blog Assistant - Starting...
color 0A

echo.
echo ========================================
echo    🤖 AI Blog Assistant Launcher
echo ========================================
echo.

echo 📍 Changing to project directory...
cd /d "C:\Users\ASUS\Cursor\Blog assistant"

echo.
echo ✅ Project directory: %CD%
echo.

echo 🚀 Starting AI Blog Assistant...
echo.
echo 📋 App will be available at: http://localhost:8505
echo.
echo 💡 Press Ctrl+C to stop the app
echo.

echo ========================================
echo    Starting Streamlit Application...
echo ========================================
echo.

streamlit run complete_app.py --server.address localhost --server.port 8505

echo.
echo ========================================
echo    App stopped. Press any key to exit.
echo ========================================
pause
