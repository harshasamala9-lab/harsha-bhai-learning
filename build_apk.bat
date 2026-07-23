@echo off
echo =======================================
echo  HARSHA BHAI LEARNING - APK BUILDER
echo =======================================
echo.

REM Copy latest web build to mobile/www
echo [1/5] Copying web files...
xcopy /E /I /Y "templates" "mobile\www\templates\" >nul
xcopy /E /I /Y "static" "mobile\www\static\" >nul
echo      Done!

REM Check if Node.js is available
echo [2/5] Checking dependencies...
where node >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo      ERROR: Node.js not found. Install from https://nodejs.org
    pause
    exit /b 1
)
echo      Node.js found

REM Install Capacitor
echo [3/5] Installing Capacitor...
cd mobile
if not exist "node_modules" (
    npm install
)
echo      Done!

REM Sync Capacitor
echo [4/5] Syncing Capacitor...
npx cap sync android
echo      Done!

REM Build APK
echo [5/5] Building APK...
echo.
echo NOTE: You need Android Studio and Android SDK installed.
echo Opening Android Studio... build the APK from there.
echo.
echo Steps to build APK:
echo 1. Android Studio will open
echo 2. Go to Build -^> Build Bundle(s) / APK(s) -^> Build APK(s)
echo 3. APK will be saved to: mobile\android\app\build\outputs\apk\debug\
echo.
npx cap open android
echo.
echo =======================================
echo  APK build initiated!
echo  After building, copy the APK to:
echo  mobile\app-release.apk
echo  Then users can download from website.
echo =======================================
pause
