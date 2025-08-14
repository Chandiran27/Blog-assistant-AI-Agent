@echo off
title AI Blog Assistant - Data Management
color 0E

echo.
echo ========================================
echo    📊 AI Blog Assistant Data Manager
echo ========================================
echo.

echo 📍 Changing to project directory...
cd /d "C:\Users\ASUS\Cursor\Blog assistant"

echo.
echo ✅ Project directory: %CD%
echo.

echo 📋 Available commands:
echo.
echo 1. View all stored data
echo 2. Create backup
echo 3. Clear all data
echo 4. Exit
echo.

set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" (
    echo.
    echo 📊 Viewing stored data...
    python manage_data.py view
    pause
) else if "%choice%"=="2" (
    echo.
    echo 🔄 Creating backup...
    python manage_data.py backup
    pause
) else if "%choice%"=="3" (
    echo.
    echo 🗑️ Clearing all data...
    python manage_data.py clear
    pause
) else if "%choice%"=="4" (
    echo.
    echo 👋 Goodbye!
    exit
) else (
    echo.
    echo ❌ Invalid choice. Please try again.
    pause
)

goto :eof
