@echo off
chcp 65001 >nul
title HARSHA BHAI LEARNING - SETUP
cls

echo ==============================================
echo   HARSHA BHAI LEARNING - PROGRAMMAR
echo   Setup Script
echo ==============================================
echo.

echo [1/4] Checking Python...
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python not found. Install Python 3.12+
    pause
    exit /b 1
)
echo   Python found: 
python --version

echo [2/4] Installing dependencies...
pip install -r requirements.txt >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo WARNING: Some packages failed, installing individually...
    pip install Flask Flask-PyMongo Flask-Login Flask-WTF Flask-Limiter PyJWT bcrypt python-dotenv pymongo bleach flask-cors Flask-SocketIO eventlet yt-dlp
)
echo   Dependencies installed!

echo [3/4] Creating directories...
if not exist "uploads\answers" mkdir uploads\answers
if not exist "static\videos" mkdir static\videos
if not exist "static\css" mkdir static\css
if not exist "static\js" mkdir static\js
echo   Directories created!

echo [4/4] Setup complete!
echo.
echo ==============================================
echo   NEXT STEPS:
echo   1. Start MongoDB (if not running)
echo   2. Run: python run.py --seed
echo   3. Open: http://localhost:5000
echo.
echo   Admin Login:
echo     Username: harsha_bhai
echo     Password: Admin@123
echo.
echo   Download Videos:
echo     python download_videos.py
echo.
echo   Build APK:
echo     build_apk.bat
echo ==============================================
echo.
pause
