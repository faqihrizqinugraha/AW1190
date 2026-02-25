# 永恒之光里兹 - PowerShell Launcher v3.0
# -*- coding: utf-8 -*-

# Set console to UTF-8
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$Host.UI.RawUI.WindowTitle = "永恒之光里兹 - Eternal Light Riz Bot v3.0"

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║        永恒之光里兹 - ETERNAL LIGHT RIZ BOT               ║" -ForegroundColor Cyan
Write-Host "║                    Starting System...                     ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Check Python
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python tidak ditemukan!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Silakan install Python dari: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Pastikan saat install, centang 'Add Python to PATH'" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit
}

# Check pip
try {
    $pipVersion = pip --version 2>&1
    Write-Host "[OK] pip terinstall" -ForegroundColor Green
} catch {
    Write-Host "[WARNING] pip tidak ditemukan, mencoba menginstall..." -ForegroundColor Yellow
    python -m ensurepip --upgrade
}

# Install dependencies
Write-Host ""
Write-Host "[INFO] Menginstall dependencies..." -ForegroundColor Yellow
pip install --upgrade pip
pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[ERROR] Gagal menginstall dependencies!" -ForegroundColor Red
    Write-Host "Mencoba install satu per satu..." -ForegroundColor Yellow
    pip install colorama
    pip install pyfiglet
    pip install requests
    pip install psutil
}

# Clear screen
Clear-Host

# Run bot
Write-Host ""
Write-Host "[INFO] Menjalankan bot..." -ForegroundColor Green
Write-Host ""
python main.py

# If bot exits with error
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[ERROR] Bot mengalami error!" -ForegroundColor Red
    Write-Host ""
    
    $choice = Read-Host "Tekan R untuk restart, atau Enter untuk keluar"
    if ($choice -eq "R" -or $choice -eq "r") {
        & $PSCommandPath
        exit
    }
}

Read-Host "Press Enter to exit"