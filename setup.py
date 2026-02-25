#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════╗
║        永恒之光里兹 - ETERNAL LIGHT RIZ BOT                ║
║                    Setup Wizard v3.0                       ║
║         Auto-install dependencies & create folders         ║
╚════════════════════════════════════════════════════════════╝
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

# Warna untuk output (jika colorama belum terinstall)
class Warna:
    HEADER = '\033[95m'
    BIRU = '\033[94m'
    HIJAU = '\033[92m'
    KUNING = '\033[93m'
    MERAH = '\033[91m'
    CYAN = '\033[96m'
    PUTIH = '\033[97m'
    MAGENTA = '\033[95m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_banner():
    """Tampilkan banner setup"""
    banner = f"""
{Warna.CYAN}{Warna.BOLD}
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║             ███████╗████████╗███████╗██████╗ ███╗   ██╗          ║
║             ██╔════╝╚══██╔══╝██╔════╝██╔══██╗████╗  ██║          ║
║             █████╗     ██║   █████╗  ██████╔╝██╔██╗ ██║          ║
║             ██╔══╝     ██║   ██╔══╝  ██╔══██╗██║╚██╗██║          ║
║             ███████╗   ██║   ███████╗██║  ██║██║ ╚████║          ║
║             ╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝  ╚═══╝          ║
║                                                                   ║
║                    {Warna.KUNING}SETUP WIZARD v3.0{Warna.CYAN}                            ║
║              {Warna.HIJAU}Auto Installation & Configuration{Warna.CYAN}                  ║
╚═══════════════════════════════════════════════════════════════════╝
{Warna.RESET}
    """
    print(banner)

def check_python():
    """Cek versi Python"""
    print(f"{Warna.BOLD}[1] Memeriksa Python...{Warna.RESET}")
    
    version = sys.version_info
    print(f"    ├─ Versi: {Warna.HIJAU}{sys.version.split()[0]}{Warna.RESET}")
    print(f"    ├─ Major: {version.major}")
    print(f"    └─ Minor: {version.minor}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 6):
        print(f"    {Warna.MERAH}✗ Python 3.6+ diperlukan!{Warna.RESET}")
        return False
    
    print(f"    {Warna.HIJAU}✓ Python OK{Warna.RESET}\n")
    return True

def check_pip():
    """Cek pip terinstall"""
    print(f"{Warna.BOLD}[2] Memeriksa PIP...{Warna.RESET}")
    
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                               capture_output=True, text=True)
        if result.returncode == 0:
            pip_version = result.stdout.split()[1]
            print(f"    ├─ Versi PIP: {Warna.HIJAU}{pip_version}{Warna.RESET}")
            print(f"    {Warna.HIJAU}✓ PIP OK{Warna.RESET}\n")
            return True
        else:
            print(f"    {Warna.MERAH}✗ PIP tidak ditemukan{Warna.RESET}")
            return False
    except:
        print(f"    {Warna.MERAH}✗ PIP tidak ditemukan{Warna.RESET}")
        return False

def install_pip():
    """Install pip jika belum ada"""
    print(f"{Warna.BOLD}   Menginstall PIP...{Warna.RESET}")
    try:
        subprocess.check_call([sys.executable, "-m", "ensurepip", "--upgrade"])
        print(f"    {Warna.HIJAU}✓ PIP berhasil diinstall{Warna.RESET}\n")
        return True
    except:
        print(f"    {Warna.MERAH}✗ Gagal install PIP{Warna.RESET}")
        return False

def install_dependencies():
    """Install semua dependencies dari requirements.txt"""
    print(f"{Warna.BOLD}[3] Menginstall dependencies...{Warna.RESET}")
    
    dependencies = [
        "colorama",
        "pyfiglet", 
        "requests",
        "psutil"
    ]
    
    # Windows specific
    if platform.system() == "Windows":
        dependencies.append("pywin32")
    
    success = True
    for dep in dependencies:
        print(f"    ├─ Menginstall {dep}...", end=" ")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", dep])
            print(f"{Warna.HIJAU}✓{Warna.RESET}")
        except:
            print(f"{Warna.MERAH}✗{Warna.RESET}")
            success = False
    
    if success:
        print(f"    {Warna.HIJAU}✓ Semua dependencies berhasil diinstall{Warna.RESET}\n")
    else:
        print(f"    {Warna.KUNING}⚠ Beberapa dependencies gagal, coba manual{Warna.RESET}\n")
    
    return success

def create_folders():
    """Buat folder yang diperlukan"""
    print(f"{Warna.BOLD}[4] Membuat folder...{Warna.RESET}")
    
    folders = [
        "logs",
        "backups",
        "exports"
    ]
    
    for folder in folders:
        path = Path(f"./{folder}")
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            print(f"    ├─ Membuat folder: {Warna.HIJAU}{folder}/{Warna.RESET}")
        else:
            print(f"    ├─ Folder sudah ada: {Warna.CYAN}{folder}/{Warna.RESET}")
    
    print(f"    {Warna.HIJAU}✓ Struktur folder siap{Warna.RESET}\n")

def check_browsers():
    """Deteksi browser yang terinstall"""
    print(f"{Warna.BOLD}[5] Mendeteksi browser...{Warna.RESET}")
    
    browser_paths = {
        "Chrome": [
            "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
            "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
            os.path.expanduser("~\\AppData\\Local\\Google\\Chrome\\Application\\chrome.exe")
        ],
        "Edge": [
            "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
            os.path.expanduser("~\\AppData\\Local\\Microsoft\\Edge\\Application\\msedge.exe")
        ],
        "Firefox": [
            "C:\\Program Files\\Mozilla Firefox\\firefox.exe",
            "C:\\Program Files (x86)\\Mozilla Firefox\\firefox.exe"
        ],
        "Opera": [
            "C:\\Program Files\\Opera\\launcher.exe",
            os.path.expanduser("~\\AppData\\Local\\Programs\\Opera\\launcher.exe")
        ],
        "Brave": [
            "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
            os.path.expanduser("~\\AppData\\Local\\BraveSoftware\\Brave-Browser\\Application\\brave.exe")
        ]
    }
    
    found_browsers = []
    for browser, paths in browser_paths.items():
        for path in paths:
            if os.path.exists(path):
                found_browsers.append(browser)
                print(f"    ├─ {Warna.HIJAU}✓{Warna.RESET} {browser}: {os.path.basename(path)}")
                break
    
    if not found_browsers:
        print(f"    {Warna.KUNING}⚠ Tidak ada browser terdeteksi{Warna.RESET}")
        print(f"    {Warna.KUNING}  Bot akan menggunakan browser default{Warna.RESET}")
    else:
        print(f"    {Warna.HIJAU}✓ {len(found_browsers)} browser terdeteksi{Warna.RESET}")
    
    print()
    return found_browsers

def create_example_config():
    """Buat contoh konfigurasi jika belum ada"""
    print(f"{Warna.BOLD}[6] Memeriksa konfigurasi...{Warna.RESET}")
    
    if not Path("./config.py").exists():
        print(f"    {Warna.KUNING}⚠ File config.py tidak ditemukan{Warna.RESET}")
        print(f"    {Warna.CYAN}  Membuat file config.py baru...{Warna.RESET}")
        
        config_content = '''# Konfigurasi Bot 永恒之光里兹
# -*- coding: utf-8 -*-

KONFIGURASI = {
    # URL Target - GANTI DENGAN URL ANDA!
    "url": "https://example.com",
    
    # Durasi Bot Berjalan (dalam detik)
    # 1800 = 30 menit, 3600 = 1 jam, 7200 = 2 jam
    "durasi": 3600,
    
    # Interval Kunjungan (dalam detik)
    "min_jeda": 8,
    "max_jeda": 25,
    
    # Durasi melihat halaman (dalam detik)
    "min_lihat": 5,
    "max_lihat": 30,
    
    # Mode Browser
    "incognito": True,
    "multi_tab": True,
    "headless": False,
    
    # Human-like Behavior (0.0 - 1.0)
    "scroll_chance": 0.7,
    "click_chance": 0.3,
    "new_tab_chance": 0.1,
    "typing_chance": 0.2,
    
    # Pengaturan Browser
    "prefer_browser": "auto",
    "max_browser_instance": 3,
    
    # Tampilan Console
    "console_width": 100,
    "console_height": 40,
    "theme": "dark",
    "show_advanced": True,
    
    # Bahasa
    "language": "id",
    
    # Logging
    "save_log": True,
    "log_format": "json",
    "auto_open_dashboard": True
}
'''
        with open("config.py", "w", encoding="utf-8") as f:
            f.write(config_content)
        print(f"    {Warna.HIJAU}✓ File config.py dibuat{Warna.RESET}")
    else:
        print(f"    {Warna.HIJAU}✓ File config.py sudah ada{Warna.RESET}")
    
    print()

def test_import():
    """Test import module"""
    print(f"{Warna.BOLD}[7] Testing imports...{Warna.RESET}")
    
    modules = [
        "colorama",
        "pyfiglet",
        "requests", 
        "psutil"
    ]
    
    if platform.system() == "Windows":
        modules.append("win32api")
    
    success_count = 0
    for module in modules:
        try:
            __import__(module)
            print(f"    ├─ {Warna.HIJAU}✓{Warna.RESET} {module}")
            success_count += 1
        except ImportError:
            print(f"    ├─ {Warna.MERAH}✗{Warna.RESET} {module}")
    
    print(f"    {Warna.HIJAU}✓ {success_count}/{len(modules)} module siap{Warna.RESET}\n")

def create_start_scripts():
    """Buat shortcut untuk start"""
    print(f"{Warna.BOLD}[8] Membuat shortcut...{Warna.RESET}")
    
    # Desktop shortcut (Windows)
    if platform.system() == "Windows":
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
        shortcut_path = os.path.join(desktop, "永恒之光里兹.bat")
        
        with open(shortcut_path, "w") as f:
            f.write(f'''@echo off
cd /d "{os.getcwd()}"
start run.bat
''')
        print(f"    ├─ {Warna.HIJAU}✓{Warna.RESET} Shortcut di Desktop dibuat")
    
    print(f"    {Warna.HIJAU}✓ Shortcut siap{Warna.RESET}\n")

def show_summary():
    """Tampilkan ringkasan setup"""
    print(f"{Warna.BOLD}{'='*60}{Warna.RESET}")
    print(f"{Warna.HIJAU}{Warna.BOLD}SETUP SELESAI!{Warna.RESET}")
    print(f"{Warna.BOLD}{'='*60}{Warna.RESET}")
    print()
    print(f"{Warna.CYAN}📁 Struktur Folder:{Warna.RESET}")
    print(f"   ├─ logs/     - Untuk menyimpan file log")
    print(f"   ├─ backups/  - Untuk backup konfigurasi")
    print(f"   └─ exports/  - Untuk export data")
    print()
    print(f"{Warna.CYAN}🚀 Cara Menjalankan:{Warna.RESET}")
    print(f"   1. Edit {Warna.KUNING}config.py{Warna.RESET} - Ganti URL target")
    print(f"   2. Jalankan {Warna.HIJAU}run.bat{Warna.RESET} atau {Warna.HIJAU}python main.py{Warna.RESET}")
    print(f"   3. Buka {Warna.MAGENTA}http://localhost:8000{Warna.RESET} untuk dashboard")
    print()
    print(f"{Warna.CYAN}📚 Dokumentasi:{Warna.RESET}")
    print(f"   ├─ README.md  - Panduan lengkap")
    print(f"   └─ contoh_log.json - Contoh file log")
    print()
    print(f"{Warna.KUNING}⚠️  Jangan lupa:{Warna.RESET}")
    print(f"   - Ganti URL di config.py dengan target Anda")
    print(f"   - Atur durasi sesuai kebutuhan")
    print(f"   - Gunakan jeda yang wajar (8-25 detik)")
    print()
    print(f"{Warna.HIJAU}✨ Setup selesai! Selamat menggunakan 永恒之光里兹{Warna.RESET}")
    print(f"{Warna.BOLD}{'='*60}{Warna.RESET}")

def main():
    """Fungsi utama setup"""
    # Clear screen
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Tampilkan banner
    print_banner()
    
    # Setup steps
    steps = [
        check_python,
        check_pip,
        install_dependencies,
        create_folders,
        check_browsers,
        create_example_config,
        test_import,
        create_start_scripts
    ]
    
    for step in steps:
        result = step()
        if result is False:
            print(f"{Warna.MERAH}Setup gagal pada langkah ini.{Warna.RESET}")
            response = input(f"{Warna.KUNING}Lanjutkan? (y/n): {Warna.RESET}")
            if response.lower() != 'y':
                print(f"{Warna.MERAH}Setup dibatalkan.{Warna.RESET}")
                return
    
    # Tampilkan ringkasan
    show_summary()
    
    # Tanya apakah mau langsung jalankan bot
    response = input(f"\n{Warna.KUNING}Jalankan bot sekarang? (y/n): {Warna.RESET}")
    if response.lower() == 'y':
        print(f"\n{Warna.CYAN}Menjalankan bot...{Warna.RESET}")
        try:
            subprocess.run([sys.executable, "main.py"])
        except Exception as e:
            print(f"{Warna.MERAH}Error: {e}{Warna.RESET}")
    
    input(f"\n{Warna.KUNING}Tekan ENTER untuk keluar...{Warna.RESET}")

if __name__ == "__main__":
    main()