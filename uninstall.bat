@echo off
chcp 65001 >nul
title 永恒之光里兹 - Uninstaller v3.0
color 0C

:: Set console window
mode con: cols=80 lines=35

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║        永恒之光里兹 - ETERNAL LIGHT RIZ BOT               ║
echo ║                   Uninstall Wizard v3.0                   ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

echo PERINGATAN: Program ini akan menghapus bot dari sistem Anda!
echo.
echo ⚠️  Pastikan Anda sudah membackup data penting:
echo    - File log di folder logs/
echo    - Konfigurasi di config.py
echo    - Hasil export di folder exports/
echo.
echo.

:: Konfirmasi pertama
set /p confirm1="Ketik UNINSTALL untuk melanjutkan: "
if /i not "%confirm1%"=="UNINSTALL" (
    echo.
    echo Uninstall dibatalkan.
    pause
    exit /b
)

:: Konfirmasi kedua
echo.
echo PERINGATAN TERAKHIR: Semua file akan dihapus!
set /p confirm2="Yakin ingin menghapus? (y/n): "

if /i not "%confirm2%"=="y" (
    echo.
    echo Uninstall dibatalkan.
    pause
    exit /b
)

echo.
echo ====== MEMULAI UNINSTALL ======
echo.

:: Step 1: Backup opsional
echo [1/8] Backup data (opsional)...
set /p backup="Backup logs & config sebelum hapus? (y/n): "

if /i "%backup%"=="y" (
    set BACKUP_FOLDER=永恒之光里兹_backup_%date:~-4,4%%date:~-7,2%%date:~-10,2%
    mkdir %BACKUP_FOLDER% 2>nul
    
    if exist config.py copy config.py %BACKUP_FOLDER%\config.py.backup >nul
    if exist logs xcopy /E /I /Y logs %BACKUP_FOLDER%\logs >nul
    if exist exports xcopy /E /I /Y exports %BACKUP_FOLDER%\exports >nul
    
    echo   ✓ Data dibackup ke folder: %BACKUP_FOLDER%
) else (
    echo   - Backup dilewati
)
echo.

:: Step 2: Hapus cache Python
echo [2/8] Menghapus cache Python...
if exist __pycache__ (
    rmdir /s /q __pycache__ >nul 2>&1
    echo   ✓ __pycache__ dihapus
) else (
    echo   - Tidak ada cache
)
echo.

:: Step 3: Hapus folder logs
echo [3/8] Menghapus folder logs...
if exist logs (
    rmdir /s /q logs >nul 2>&1
    echo   ✓ Folder logs dihapus
) else (
    echo   - Folder logs tidak ada
)
echo.

:: Step 4: Hapus folder exports
echo [4/8] Menghapus folder exports...
if exist exports (
    rmdir /s /q exports >nul 2>&1
    echo   ✓ Folder exports dihapus
) else (
    echo   - Folder exports tidak ada
)
echo.

:: Step 5: Hapus folder backups
echo [5/8] Menghapus folder backups...
if exist backups (
    rmdir /s /q backups >nul 2>&1
    echo   ✓ Folder backups dihapus
) else (
    echo   - Folder backups tidak ada
)
echo.

:: Step 6: Hapus file log individual
echo [6/8] Menghapus file log...
del /q log_*.json 2>nul
del /q log_*.txt 2>nul
del /q *.log 2>nul
echo   ✓ File log dihapus
echo.

:: Step 7: Hapus file Python cache
echo [7/8] Menghapus file cache...
del /q *.pyc 2>nul
del /q *.pyo 2>nul
echo   ✓ File cache dihapus
echo.

:: Step 8: Hapus file bot
echo [8/8] Menghapus file bot...
set /p hapus_semua="Hapus SEMUA file bot? (termasuk main.py) (y/n): "

if /i "%hapus_semua%"=="y" (
    echo   Menghapus file Python...
    del /q *.py 2>nul
    
    echo   Menghapus file batch...
    del /q *.bat 2>nul
    
    echo   Menghapus file PowerShell...
    del /q *.ps1 2>nul
    
    echo   Menghapus file teks...
    del /q *.txt 2>nul
    del /q *.md 2>nul
    
    echo   Menghapus file HTML...
    del /q *.html 2>nul
    
    echo   Menghapus file JSON...
    del /q *.json 2>nul
    
    echo   ✓ Semua file bot dihapus
) else (
    echo   - File bot utama disimpan
    echo   File yang disimpan: *.py, *.bat, *.ps1, *.txt, *.md, *.html, *.json
)
echo.

:: Hapus shortcut desktop
echo [EXTRA] Menghapus shortcut desktop...
if exist "%USERPROFILE%\Desktop\永恒之光里兹.bat" (
    del "%USERPROFILE%\Desktop\永恒之光里兹.bat" >nul 2>&1
    echo   ✓ Shortcut desktop dihapus
) else (
    echo   - Tidak ada shortcut desktop
)
echo.

:: Uninstall Python packages (opsional)
echo.
set /p uninstall_pip="Hapus Python packages yang diinstall? (y/n): "

if /i "%uninstall_pip%"=="y" (
    echo.
    echo Menghapus packages...
    pip uninstall colorama pyfiglet requests psutil pywin32 -y >nul 2>&1
    echo   ✓ Packages dihapus
) else (
    echo   - Packages tetap terinstall
)

echo.
echo ====== UNINSTALL SELESAI ======
echo.

:: Ringkasan
echo RINGKASAN:
if /i "%backup%"=="y" echo   ✓ Data dibackup di folder %BACKUP_FOLDER%
if /i "%hapus_semua%"=="y" (
    echo   ✓ Semua file bot dihapus
) else (
    echo   - File bot utama masih ada
)
echo.

:: Tanya hapus folder
set /p hapus_folder="Hapus folder bot ini juga? (y/n): "

if /i "%hapus_folder%"=="y" (
    cd ..
    rmdir /s /q "永恒之光里兹" >nul 2>&1
    echo.
    echo ✓ Folder bot dihapus
    echo.
    echo Terima kasih telah menggunakan 永恒之光里兹
    timeout /t 3 /nobreak >nul
    exit
)

echo.
echo Terima kasih telah menggunakan 永恒之光里兹
echo.
pause