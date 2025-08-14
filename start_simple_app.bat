@echo off
title AI Blog Assistant - Simple App
color 0B

echo.
echo ========================================
echo    🤖 AI Blog Assistant (Simple)
echo ========================================
echo.

echo 📍 Changing to project directory...
cd /d "C:\Users\ASUS\Cursor\Blog assistant"

echo.
echo ✅ Project directory: %CD%
echo.

echo 🚀 Starting Simple AI Blog Assistant...
echo.
echo 📋 App will be available at: http://localhost:8504
echo.

echo ========================================
echo    Starting Streamlit Application...
echo ========================================
echo.

streamlit run simple_app.py --server.address localhost --server.port 8504

echo.
echo ========================================
echo    App stopped. Press any key to exit.
echo ========================================
pause
