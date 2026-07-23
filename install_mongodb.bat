@echo off
chcp 65001 >nul
title INSTALL MONGODB
cls

echo ==============================================
echo   MongoDB Installation Helper
echo ==============================================
echo.
echo Option 1: Install MongoDB Community Edition
echo Option 2: Use MongoDB Atlas (Cloud - Free)
echo Option 3: Use Docker (if Docker Desktop is installed)
echo.

choice /c 123 /n /m "Choose an option (1/2/3): "
if %ERRORLEVEL% EQU 1 goto install_local
if %ERRORLEVEL% EQU 2 goto use_atlas
if %ERRORLEVEL% EQU 3 goto use_docker

:install_local
echo.
echo Downloading MongoDB Community Server...
echo Visit: https://www.mongodb.com/try/download/community
echo.
echo Quick steps:
echo 1. Download MSI installer for Windows
echo 2. Run installer (choose Complete setup)
echo 3. Make sure "Install MongoDB as a Service" is checked
echo 4. After install, MongoDB runs automatically
echo.
echo Verify: Open CMD and run: mongosh
echo.
pause
goto :eof

:use_atlas
echo.
echo Setting up MongoDB Atlas (Free Cloud):
echo 1. Visit: https://www.mongodb.com/atlas
echo 2. Sign up for free account
echo 3. Create a cluster (Free M0 tier)
echo 4. Create database user
echo 5. Whitelist your IP address
echo 6. Get connection string
echo.
echo Update .env file with your Atlas connection string:
echo MONGO_URI=mongodb+srv://USERNAME:PASSWORD@cluster.xxxxx.mongodb.net/harsha_bhai_learning
echo.
pause
goto :eof

:use_docker
echo.
echo Make sure Docker Desktop is installed and running.
echo.
echo Run MongoDB container:
docker run -d ^
  --name harsha_mongodb ^
  -p 27017:27017 ^
  -v mongodb_data:/data/db ^
  mongo:7
echo.
echo MongoDB is now running on localhost:27017
echo.
pause
goto :eof
