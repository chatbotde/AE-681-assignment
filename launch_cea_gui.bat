@echo off
REM Quick launcher for CEA GUI
REM Run this after installing Java

echo ========================================
echo CEA GUI Launcher
echo ========================================
echo.

REM Check if Java is installed
java -version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Java is not installed!
    echo.
    echo Please install Java from: https://www.java.com/en/download/
    echo Then run this script again.
    pause
    exit /b 1
)

echo Java found! Launching CEA GUI...
echo.

REM Change to CEA directory
cd /d "%~dp0CEAexec-win1\CEAexec-win1"

REM Launch CEA GUI
java -jar CEAgui.jar

echo.
echo CEA GUI closed.
pause
