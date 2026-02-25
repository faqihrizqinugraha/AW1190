@echo off
chcp 65001 >nul
title 永恒之光里兹 - Updater v3.0
color 0A

:: Set console window size
mode con: cols=80 lines=30

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║        永恒之光里兹 - ETERNAL LIGHT RIZ BOT               ║
echo ║                    Update Wizard v3.0                     ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

:: Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [WARNING] Tidak running sebagai Administrator
    echo [INFO] Beberapa fitur mungkin tidak berjalan optimal
    echo.
)

:: Step 1: Backup konfigurasi
echo [1/7] Membackup konfigurasi...
if exist config.py (
    copy config.py config.py.backup /y >nul
    if exist config.py.backup (
        echo   ✓ Config dibackup ke config.py.backup
    ) else (
        echo   ✗ Gagal backup config
    )
) else (
    echo   - File config.py tidak ditemukan
)
echo.

:: Step 2: Backup logs
echo [2/7] Membackup logs...
if exist logs (
    if not exist backup_logs mkdir backup_logs
    xcopy /E /I /Y logs backup_logs\logs_%date:~-4,4%%date:~-7,2%%date:~-10,2% >nul
    echo   ✓ Logs dibackup ke folder backup_logs
) else (
    echo   - Folder logs tidak ditemukan
)
echo.

:: Step 3: Update pip
echo [3/7] Mengupdate pip...
python -m pip install --upgrade pip >nul 2>&1
if %errorLevel% equ 0 (
    for /f "tokens=*" %%i in ('python -m pip --version 2^>^&1') do set PIP_VERSION=%%i
    echo   ✓ %PIP_VERSION%
) else (
    echo   ✗ Gagal update pip
)
echo.

:: Step 4: Update dependencies
echo [4/7] Mengupdate dependencies...
if exist requirements.txt (
    echo   Menginstall/update dari requirements.txt...
    pip install --upgrade -r requirements.txt --quiet
    if %errorLevel% equ 0 (
        echo   ✓ Dependencies berhasil diupdate
    ) else (
        echo   ✗ Gagal update dependencies
        echo   Mencoba install satu per satu...
        
        pip install --upgrade colorama --quiet
        pip install --upgrade pyfiglet --quiet
        pip install --upgrade requests --quiet
        pip install --upgrade psutil --quiet
        pip install --upgrade pywin32 --quiet
    )
) else (
    echo   ✗ File requirements.txt tidak ditemukan
)
echo.

:: Step 5: Update pip packages
echo [5/7] Mengupdate semua package...
pip list --outdated --format=freeze | findstr /v "^\-e" | %__AppDir__%findstr /v "^-e" > outdated.txt 2>nul

set UPDATED=0
if exist outdated.txt (
    for /f "tokens=1 delims===" %%i in (outdated.txt) do (
        echo   ├─ Mengupdate %%i...
        pip install --upgrade %%i --quiet >nul 2>&1
        if !errorLevel! equ 0 set /a UPDATED+=1
    )
    del outdated.txt
    echo   └─ %UPDATED% package diupdate
) else (
    echo   - Semua package sudah terbaru
)
echo.

:: Step 6: Bersihkan cache
echo [6/7] Membersihkan cache...
if exist __pycache__ (
    rmdir /s /q __pycache__ >nul 2>&1
    echo   ✓ Cache Python dibersihkan
)
if exist logs (
    echo   - Logs tetap disimpan
)
echo.

:: Step 7: Verifikasi
echo [7/7] Verifikasi instalasi...
python -c "import colorama, pyfiglet, requests, psutil; print('✓ Semua module OK')" 2>nul
if %errorLevel% equ 0 (
    echo   ✓ Instalasi terverifikasi
) else (
    echo   ✗ Ada module yang bermasalah
    echo   Jalankan 'pip install -r requirements.txt' manual
)
echo.

:: Tampilkan versi
echo.
echo ════════════════════════════════════════════════════════════════
echo Versi Saat Ini:
for /f "tokens=*" %%i in ('python --version 2^>^&1') do echo   Python   : %%i
for /f "tokens=*" %%i in ('pip --version 2^>^&1') do echo   PIP      : %%i

:: Cek versi module
python -c "import colorama; print('   Colorama : ' + colorama.__version__)" 2>nul
python -c "import requests; print('   Requests : ' + requests.__version__)" 2>nul
python -c "import psutil; print('   Psutil   : ' + psutil.__version__)" 2>nul
echo ════════════════════════════════════════════════════════════════
echo.

:: Tanya restart
echo Update selesai!
echo.
echo [INFO] Konfigurasi lama tersimpan di: config.py.backup
echo [INFO] Logs lama tersimpan di: backup_logs\
echo.
choice /c RN /n /m "Tekan R untuk restart bot, atau N untuk keluar: "

if errorlevel 2 goto :EOF
if errorlevel 1 (
    echo.
    echo Restarting bot...
    timeout /t 2 /nobreak >nul
    start python main.py
    exit
)

pause