@echo off
chcp 65001 >nul
title 永恒之光里兹 - Eternal Light Riz Bot v3.0
color 0A

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║        永恒之光里兹 - ETERNAL LIGHT RIZ BOT               ║
echo ║                    Starting System...                     ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

:: Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python tidak ditemukan!
    echo.
    echo Silakan install Python dari: https://www.python.org/downloads/
    echo.
    echo Pastikan saat install, centang "Add Python to PATH"
    echo.
    pause
    exit /b
)

:: Display Python version
for /f "tokens=*" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] %PYTHON_VERSION%

:: Check pip
pip --version >nul 2>&1
if errorlevel 1 (
    echo [WARNING] pip tidak ditemukan, mencoba menginstall...
    python -m ensurepip --upgrade
)

:: Install/Update dependencies
echo.
echo [INFO] Menginstall dependencies...
pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERROR] Gagal menginstall dependencies!
    echo Mencoba install satu per satu...
    pip install colorama
    pip install pyfiglet
    pip install requests
    pip install psutil
)

:: Clear screen
cls

:: Run bot
echo.
echo [INFO] Menjalankan bot...
echo.
python main.py

:: If bot exits with error
if errorlevel 1 (
    echo.
    echo [ERROR] Bot mengalami error!
    echo.
    echo Tekan R untuk restart, atau tombol lain untuk keluar
    choice /c RQ /n /m "Pilihan (R=Restart, Q=Quit): "
    if errorlevel 2 exit /b
    if errorlevel 1 goto :EOF
)

pause