#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
╔════════════════════════════════════════════════════════════╗
║            永恒之光里兹 - ETERNAL LIGHT RIZ                ║
║                Bot Traffic Web Premium                    ║
║                    Version 3.0.0                          ║
║              Human-like Behavior Bot for Windows          ║
╚════════════════════════════════════════════════════════════╝
"""

import os
import sys
import time
import random
import subprocess
import platform
import webbrowser
import json
import threading
import socket
import http.server
import socketserver
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import urllib.parse

# Import konfigurasi
try:
    from config import KONFIGURASI, LOG_FOLDER, DASHBOARD_FILE
except ImportError:
    # Fallback config
    KONFIGURASI = {
        "url": "https://example.com",
        "durasi": 3600,
        "min_jeda": 8,
        "max_jeda": 25,
        "min_lihat": 5,
        "max_lihat": 30,
        "incognito": True,
        "multi_tab": True,
        "headless": False,
        "scroll_chance": 0.7,
        "click_chance": 0.3,
        "new_tab_chance": 0.1,
        "typing_chance": 0.2,
        "prefer_browser": "auto",
        "max_browser_instance": 3,
        "console_width": 100,
        "console_height": 40,
        "theme": "dark",
        "show_advanced": True,
        "language": "id",
        "save_log": True,
        "log_format": "json",
        "auto_open_dashboard": True
    }
    LOG_FOLDER = Path("./logs")
    DASHBOARD_FILE = Path("./dashboard.html")
    LOG_FOLDER.mkdir(exist_ok=True)

# Windows-specific imports
if os.name == 'nt':
    try:
        import ctypes
        from ctypes import wintypes
        import msvcrt
    except ImportError:
        pass

# ============== COLOR CODES ==============
class Warna:
    """Kelas untuk warna console"""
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
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    
    # Background
    BG_HITAM = '\033[40m'
    BG_MERAH = '\033[41m'
    BG_HIJAU = '\033[42m'
    BG_KUNING = '\033[43m'
    BG_BIRU = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_PUTIH = '\033[47m'

# ============== USER AGENTS ==============
USER_AGENTS = [
    # Chrome
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    
    # Edge
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 Edg/119.0.0.0",
    
    # Firefox
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:122.0) Gecko/20100101 Firefox/122.0",
    
    # Opera
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 OPR/106.0.0.0",
    
    # Vivaldi
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Vivaldi/6.4.0",
    
    # Brave
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Brave/120.0.0.0"
]

# ============== BROWSER PATHS ==============
BROWSER_PATHS = {
    "chrome": [
        "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
        os.path.expanduser("~\\AppData\\Local\\Google\\Chrome\\Application\\chrome.exe"),
        os.path.expanduser("~\\AppData\\Local\\Chromium\\Application\\chrome.exe")
    ],
    "edge": [
        "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
        os.path.expanduser("~\\AppData\\Local\\Microsoft\\Edge\\Application\\msedge.exe")
    ],
    "firefox": [
        "C:\\Program Files\\Mozilla Firefox\\firefox.exe",
        "C:\\Program Files (x86)\\Mozilla Firefox\\firefox.exe"
    ],
    "opera": [
        "C:\\Program Files\\Opera\\launcher.exe",
        os.path.expanduser("~\\AppData\\Local\\Programs\\Opera\\launcher.exe")
    ],
    "brave": [
        "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
        os.path.expanduser("~\\AppData\\Local\\BraveSoftware\\Brave-Browser\\Application\\brave.exe")
    ],
    "vivaldi": [
        "C:\\Program Files\\Vivaldi\\Application\\vivaldi.exe",
        os.path.expanduser("~\\AppData\\Local\\Vivaldi\\Application\\vivaldi.exe")
    ]
}

# ============== BROWSER ARGUMENTS ==============
BROWSER_ARGS = {
    "chrome": {
        "incognito": ["--incognito"],
        "common": [
            "--disable-blink-features=AutomationControlled",
            "--disable-automation",
            "--no-first-run",
            "--disable-web-security",
            "--disable-features=IsolateOrigins,site-per-process",
            "--disable-session-crashed-bubble",
            "--disable-infobars"
        ]
    },
    "edge": {
        "incognito": ["--inprivate"],
        "common": [
            "--disable-blink-features=AutomationControlled",
            "--disable-automation",
            "--no-first-run",
            "--disable-features=IsolateOrigins,site-per-process"
        ]
    },
    "firefox": {
        "incognito": ["-private-window"],
        "common": []
    },
    "opera": {
        "incognito": ["--private"],
        "common": []
    },
    "brave": {
        "incognito": ["--incognito"],
        "common": [
            "--disable-blink-features=AutomationControlled",
            "--disable-automation"
        ]
    },
    "vivaldi": {
        "incognito": ["--incognito"],
        "common": []
    }
}

# ============== STATISTICS CLASS ==============
class BotStatistics:
    """Kelas untuk menyimpan statistik bot"""
    
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.waktu_mulai = time.time()
        self.waktu_akhir = None
        self.total_kunjungan = 0
        self.kunjungan_berhasil = 0
        self.kunjungan_gagal = 0
        self.browser_stats = {}
        self.riwayat_kunjungan = []
        self.total_scroll = 0
        self.total_click = 0
        self.total_tab_baru = 0
        self.total_errors = 0
    
    def tambah_kunjungan(self, browser: str, berhasil: bool = True, url: str = "", durasi: int = 0):
        self.total_kunjungan += 1
        if berhasil:
            self.kunjungan_berhasil += 1
        else:
            self.kunjungan_gagal += 1
        
        if browser not in self.browser_stats:
            self.browser_stats[browser] = 0
        self.browser_stats[browser] += 1
        
        self.riwayat_kunjungan.append({
            "waktu": datetime.now().isoformat(),
            "browser": browser,
            "url": url,
            "berhasil": berhasil,
            "durasi": durasi
        })
        
        # Batasi riwayat
        if len(self.riwayat_kunjungan) > 100:
            self.riwayat_kunjungan = self.riwayat_kunjungan[-100:]
    
    def tambah_scroll(self):
        self.total_scroll += 1
    
    def tambah_click(self):
        self.total_click += 1
    
    def tambah_tab_baru(self):
        self.total_tab_baru += 1
    
    def tambah_error(self):
        self.total_errors += 1
    
    def get_sukses_rate(self) -> float:
        if self.total_kunjungan == 0:
            return 0
        return (self.kunjungan_berhasil / self.total_kunjungan) * 100
    
    def get_durasi_berjalan(self) -> float:
        if self.waktu_akhir:
            return self.waktu_akhir - self.waktu_mulai
        return time.time() - self.waktu_mulai
    
    def to_dict(self) -> dict:
        return {
            "waktu_mulai": datetime.fromtimestamp(self.waktu_mulai).isoformat(),
            "waktu_akhir": datetime.fromtimestamp(self.waktu_akhir).isoformat() if self.waktu_akhir else None,
            "total_kunjungan": self.total_kunjungan,
            "kunjungan_berhasil": self.kunjungan_berhasil,
            "kunjungan_gagal": self.kunjungan_gagal,
            "sukses_rate": self.get_sukses_rate(),
            "browser_stats": self.browser_stats,
            "total_scroll": self.total_scroll,
            "total_click": self.total_click,
            "total_tab_baru": self.total_tab_baru,
            "total_errors": self.total_errors,
            "riwayat_kunjungan": self.riwayat_kunjungan[-50:],  # 50 terakhir
            "durasi_berjalan": self.get_durasi_berjalan()
        }

# ============== DASHBOARD SERVER ==============
class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    """Handler untuk dashboard HTTP"""
    
    def __init__(self, *args, bot_stats=None, **kwargs):
        self.bot_stats = bot_stats
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        if self.path == '/':
            self.path = '/dashboard.html'
            return http.server.SimpleHTTPRequestHandler.do_GET(self)
        
        elif self.path == '/api/stats':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            if self.bot_stats:
                stats = self.bot_stats.to_dict()
            else:
                stats = {
                    "total_kunjungan": 0,
                    "sukses_rate": 0,
                    "browser_stats": [],
                    "daily_stats": [["Mon",0],["Tue",0],["Wed",0],["Thu",0],["Fri",0],["Sat",0],["Sun",0]]
                }
            
            self.wfile.write(json.dumps(stats).encode())
            return
        
        elif self.path == '/api/visits':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            if self.bot_stats:
                visits = []
                for v in self.bot_stats.riwayat_kunjungan[-20:]:
                    visits.append({
                        "timestamp": datetime.fromisoformat(v["waktu"]).strftime("%H:%M:%S"),
                        "url": v["url"],
                        "browser": v["browser"].title(),
                        "success": v["berhasil"]
                    })
                self.wfile.write(json.dumps(visits).encode())
            else:
                self.wfile.write(json.dumps([]).encode())
            return
        
        elif self.path == '/api/control/start':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok", "message": "Bot started"}).encode())
            return
        
        elif self.path == '/api/control/stop':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok", "message": "Bot stopped"}).encode())
            return
        
        else:
            return http.server.SimpleHTTPRequestHandler.do_GET(self)

def start_dashboard(bot_stats, port=8000):
    """Jalankan dashboard server"""
    handler = lambda *args, **kwargs: DashboardHandler(*args, bot_stats=bot_stats, **kwargs)
    
    try:
        server = socketserver.TCPServer(("", port), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        return f"http://localhost:{port}"
    except Exception as e:
        return None

# ============== UTILITY FUNCTIONS ==============
def clear_screen():
    """Bersihkan layar console"""
    os.system('cls' if os.name == 'nt' else 'clear')

def set_console_title(title: str):
    """Set judul console Windows"""
    if os.name == 'nt':
        try:
            ctypes.windll.kernel32.SetConsoleTitleW(title)
        except:
            pass

def set_console_size(width: int, height: int):
    """Set ukuran console Windows"""
    if os.name == 'nt':
        try:
            os.system(f'mode con: cols={width} lines={height}')
        except:
            pass

def get_keypress() -> Optional[str]:
    """Deteksi tombol keyboard (non-blocking)"""
    if os.name == 'nt':
        if msvcrt.kbhit():
            return msvcrt.getch().decode('utf-8', errors='ignore').lower()
    return None

def format_time(seconds: float) -> str:
    """Format detik ke HH:MM:SS"""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

def format_number(num: int) -> str:
    """Format angka dengan koma"""
    return f"{num:,}"

def simpan_log(statistik: BotStatistics):
    """Simpan log ke file"""
    try:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Format JSON
        if KONFIGURASI.get("log_format") == "json":
            filename = LOG_FOLDER / f"log_永恒之光里兹_{timestamp}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(statistik.to_dict(), f, indent=2, ensure_ascii=False)
        
        # Format TXT
        else:
            filename = LOG_FOLDER / f"log_永恒之光里兹_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("="*60 + "\n")
                f.write("永恒之光里兹 - ETERNAL LIGHT RIZ BOT\n")
                f.write("LOG FILE\n")
                f.write("="*60 + "\n\n")
                
                data = statistik.to_dict()
                f.write(f"Waktu Mulai : {data['waktu_mulai']}\n")
                f.write(f"Waktu Akhir : {data['waktu_akhir']}\n")
                f.write(f"Durasi      : {format_time(data['durasi_berjalan'])}\n")
                f.write(f"Total Kunjungan : {data['total_kunjungan']}\n")
                f.write(f"Berhasil    : {data['kunjungan_berhasil']}\n")
                f.write(f"Gagal       : {data['kunjungan_gagal']}\n")
                f.write(f"Sukses Rate : {data['sukses_rate']:.1f}%\n\n")
                
                f.write("Statistik Browser:\n")
                for browser, jumlah in data['browser_stats'].items():
                    f.write(f"  - {browser.title()}: {jumlah}\n")
        
        return filename
    except Exception as e:
        print(f"{Warna.MERAH}Gagal menyimpan log: {e}{Warna.RESET}")
        return None

# ============== BROWSER FUNCTIONS ==============
def cari_browser() -> List[Dict]:
    """Cari browser yang terinstall di Windows"""
    browsers = []
    
    for browser_name, paths in BROWSER_PATHS.items():
        for path in paths:
            if os.path.exists(path):
                browsers.append({
                    "nama": browser_name,
                    "path": path,
                    "tipe": browser_name
                })
                break
    
    return browsers

def buka_browser_manusiawi(url: str, incognito: bool = True, browser_pilihan: str = "auto") -> Tuple[str, bool]:
    """
    Buka browser dengan perilaku seperti manusia
    
    Returns:
        Tuple (nama_browser, berhasil)
    """
    try:
        # Cari browser
        browsers = cari_browser()
        
        if not browsers:
            # Fallback ke default browser
            webbrowser.open(url)
            return "default", True
        
        # Filter browser berdasarkan preferensi
        if browser_pilihan != "auto":
            browsers = [b for b in browsers if b["nama"] == browser_pilihan]
            if not browsers:
                browsers = cari_browser()
        
        # Pilih browser acak
        browser = random.choice(browsers)
        browser_name = browser["nama"]
        browser_path = browser["path"]
        
        # Pilih user agent acak
        ua = random.choice(USER_AGENTS)
        
        # Siapkan arguments
        args = [browser_path]
        
        # Tambah argumen incognito
        if incognito and browser_name in BROWSER_ARGS:
            args.extend(BROWSER_ARGS[browser_name].get("incognito", []))
        
        # Tambah argumen common
        if browser_name in BROWSER_ARGS:
            args.extend(BROWSER_ARGS[browser_name].get("common", []))
        
        # Tambah user agent untuk browser berbasis Chromium
        if browser_name in ["chrome", "edge", "brave", "vivaldi", "opera"]:
            args.append(f'--user-agent="{ua}"')
        
        # Tambah URL
        args.append(url)
        
        # Jalankan browser
        subprocess.Popen(args, shell=True)
        return browser_name, True
        
    except Exception as e:
        # Fallback
        try:
            webbrowser.open(url)
            return "default", True
        except:
            return "unknown", False

def buka_tab_baru(url: str) -> bool:
    """Buka tab baru di browser default"""
    try:
        webbrowser.open_new_tab(url)
        return True
    except:
        return False

# ============== PROGRESS BAR ==============
def tampilkan_progress(angka: float, total: float, lebar: int = 40) -> str:
    """Tampilkan progress bar"""
    if total == 0:
        return ""
    
    persen = angka / total
    terisi = int(lebar * persen)
    sisa = lebar - terisi
    
    # Pilih warna berdasarkan progress
    if persen < 0.3:
        warna = Warna.HIJAU
    elif persen < 0.7:
        warna = Warna.KUNING
    else:
        warna = Warna.MERAH
    
    bar = '█' * terisi + '▒' * sisa
    return f"{warna}{bar}{Warna.RESET} {persen*100:.1f}%"

# ============== SIMULASI HUMAN BEHAVIOR ==============
def simulasi_perilaku_manusia(statistik: BotStatistics):
    """Simulasi perilaku seperti manusia"""
    time.sleep(random.uniform(0.5, 2))
    
    # Simulasi scroll
    if random.random() < KONFIGURASI["scroll_chance"]:
        statistik.tambah_scroll()
        if KONFIGURASI.get("show_advanced", False):
            print(f"{Warna.CYAN}  ↻ Scroll halaman...{Warna.RESET}")
        time.sleep(random.uniform(0.3, 1.5))
    
    # Simulasi click
    if random.random() < KONFIGURASI["click_chance"]:
        statistik.tambah_click()
        if KONFIGURASI.get("show_advanced", False):
            print(f"{Warna.MAGENTA}  ↺ Klik elemen...{Warna.RESET}")
        time.sleep(random.uniform(0.5, 2))

# ============== LOGO ==============
def print_logo():
    """Tampilkan logo 永恒之光里兹"""
    logo = f"""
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
║              ██████╗ ██╗███████╗    ██████╗  ██████╗ ████████╗   ║
║              ██╔══██╗██║╚══███╔╝    ██╔══██╗██╔═══██╗╚══██╔══╝   ║
║              ██████╔╝██║  ███╔╝     ██████╔╝██║   ██║   ██║      ║
║              ██╔══██╗██║ ███╔╝      ██╔══██╗██║   ██║   ██║      ║
║              ██║  ██║██║███████╗    ██║  ██║╚██████╔╝   ██║      ║
║              ╚═╝  ╚═╝╚═╝╚══════╝    ╚═╝  ╚═╝ ╚═════╝    ╚═╝      ║
║                                                                   ║
║                   {Warna.KUNING}永恒之光里兹{Warna.CYAN} - {Warna.HIJAU}ETERNAL LIGHT RIZ{Warna.CYAN}                ║
║                     {Warna.PUTIH}Bot Traffic Web Premium{Warna.CYAN}                     ║
║                         {Warna.MAGENTA}Version 3.0.0{Warna.CYAN}                           ║
╚═══════════════════════════════════════════════════════════════════╝
{Warna.RESET}
    """
    print(logo)

# ============== MAIN FUNCTION ==============
def main():
    """Fungsi utama bot"""
    statistik = BotStatistics()
    dashboard_url = None
    
    try:
        # Setup Windows console
        set_console_title("永恒之光里兹 - Eternal Light Riz Bot v3.0")
        set_console_size(
            KONFIGURASI.get("console_width", 100),
            KONFIGURASI.get("console_height", 40)
        )
        clear_screen()
        
        # Tampilkan logo
        print_logo()
        
        # Info sistem
        print(f"{Warna.CYAN}{Warna.BOLD}⚡ SISTEM INFORMATION{Warna.RESET}")
        print(f"{Warna.PUTIH}├─ OS        : Windows {platform.release()} {platform.version()}")
        print(f"├─ Python    : {sys.version.split()[0]}")
        print(f"├─ User      : {os.getenv('USERNAME', 'Unknown')}")
        print(f"└─ Computer  : {platform.node()}{Warna.RESET}")
        print()
        
        # Info konfigurasi
        print(f"{Warna.MAGENTA}{Warna.BOLD}🎯 TARGET KONFIGURASI{Warna.RESET}")
        print(f"{Warna.PUTIH}├─ URL       : {KONFIGURASI['url']}")
        
        durasi = KONFIGURASI['durasi']
        jam = durasi // 3600
        menit = (durasi % 3600) // 60
        detik = durasi % 60
        
        if jam > 0:
            durasi_str = f"{jam} jam {menit} menit"
        elif menit > 0:
            durasi_str = f"{menit} menit {detik} detik"
        else:
            durasi_str = f"{detik} detik"
        
        print(f"├─ Durasi    : {durasi_str}")
        print(f"├─ Jeda      : {KONFIGURASI['min_jeda']}-{KONFIGURASI['max_jeda']} detik")
        print(f"├─ Lihat     : {KONFIGURASI.get('min_lihat',5)}-{KONFIGURASI.get('max_lihat',30)} detik")
        print(f"├─ Incognito : {'✓' if KONFIGURASI['incognito'] else '✗'}")
        print(f"└─ Multi Tab : {'✓' if KONFIGURASI['multi_tab'] else '✗'}{Warna.RESET}")
        print()
        
        # Cari browser
        browsers = cari_browser()
        print(f"{Warna.HIJAU}{Warna.BOLD}🌐 BROWSER TERDETEKSI{Warna.RESET}")
        if browsers:
            for i, browser in enumerate(browsers[:5], 1):
                print(f"{Warna.PUTIH}├─ [{i}] {browser['nama'].title()} : {os.path.basename(browser['path'])}{Warna.RESET}")
        else:
            print(f"{Warna.PUTIH}├─ Tidak ada browser terdeteksi, akan menggunakan default{Warna.RESET}")
        print()
        
        # Start dashboard
        if KONFIGURASI.get("auto_open_dashboard", True) and DASHBOARD_FILE.exists():
            try:
                dashboard_url = start_dashboard(statistik)
                if dashboard_url:
                    print(f"{Warna.HIJAU}📊 Dashboard tersedia di: {dashboard_url}{Warna.RESET}")
                    webbrowser.open(dashboard_url)
            except Exception as e:
                print(f"{Warna.KUNING}⚠️  Dashboard tidak bisa dijalankan: {e}{Warna.RESET}")
            print()
        
        # Konfirmasi mulai
        print(f"{Warna.KUNING}Tekan ENTER untuk memulai bot... (atau 'q' untuk keluar){Warna.RESET}")
        user_input = input().strip().lower()
        if user_input == 'q':
            print(f"{Warna.MERAH}Bot dibatalkan.{Warna.RESET}")
            return
        
        clear_screen()
        print_logo()
        
        # Variabel
        waktu_mulai = time.time()
        target_durasi = KONFIGURASI["durasi"]
        running = True
        last_status_time = 0
        
        print(f"{Warna.CYAN}{Warna.BOLD}📊 LIVE TRAFFIC MONITOR{Warna.RESET}")
        print(f"{Warna.PUTIH}{'═'*70}{Warna.RESET}\n")
        
        # Loop utama
        while running and (time.time() - waktu_mulai) < target_durasi:
            try:
                # Cek keyboard
                key = get_keypress()
                if key == 'q':
                    print(f"\n{Warna.KUNING}⚠️  Bot dihentikan oleh user (tekan Q){Warna.RESET}")
                    running = False
                    break
                elif key == 'p':
                    # Pause toggle
                    print(f"\n{Warna.KUNING}⏸️  Bot dipause. Tekan ENTER untuk lanjut...{Warna.RESET}")
                    input()
                    clear_screen()
                    print_logo()
                    print(f"{Warna.CYAN}{Warna.BOLD}📊 LIVE TRAFFIC MONITOR{Warna.RESET}")
                    print(f"{Warna.PUTIH}{'═'*70}{Warna.RESET}\n")
                
                # Randomisasi waktu
                lama_melihat = random.randint(
                    KONFIGURASI.get("min_lihat", 5),
                    KONFIGURASI.get("max_lihat", 30)
                )
                jeda = random.randint(
                    KONFIGURASI["min_jeda"],
                    KONFIGURASI["max_jeda"]
                )
                
                # Buka browser
                waktu_sekarang = datetime.now()
                statistik.total_kunjungan += 1
                kunjungan_ke = statistik.total_kunjungan
                
                browser_dipakai, berhasil = buka_browser_manusiawi(
                    KONFIGURASI["url"],
                    KONFIGURASI["incognito"],
                    KONFIGURASI.get("prefer_browser", "auto")
                )
                
                # Update statistik
                statistik.tambah_kunjungan(
                    browser=browser_dipakai,
                    berhasil=berhasil,
                    url=KONFIGURASI["url"],
                    durasi=lama_melihat
                )
                
                # Hitung progress
                waktu_berjalan = time.time() - waktu_mulai
                sisa_waktu = max(0, target_durasi - waktu_berjalan)
                progress_bar = tampilkan_progress(waktu_berjalan, target_durasi)
                
                # Tampilkan informasi kunjungan
                print(f"{Warna.HIJAU}{Warna.BOLD}[{waktu_sekarang.strftime('%H:%M:%S')}] Kunjungan #{kunjungan_ke:03d}{Warna.RESET}")
                print(f"{Warna.PUTIH}├─ Browser   : {browser_dipakai.title()}")
                
                if KONFIGURASI.get("show_advanced", True):
                    ua_sample = random.choice(USER_AGENTS)[:40] + "..."
                    print(f"├─ User-Agent: {ua_sample}")
                
                print(f"├─ Melihat   : {lama_melihat} detik")
                print(f"├─ Jeda      : {jeda} detik")
                print(f"├─ Progress  : {progress_bar}")
                print(f"├─ Waktu     : {format_time(waktu_berjalan)} / {format_time(target_durasi)}")
                print(f"└─ Sisa      : {format_time(sisa_waktu)}")
                
                # Hitung perkiraan selesai
                if kunjungan_ke > 0:
                    rata_jeda = waktu_berjalan / kunjungan_ke
                    sisa_kunjungan = int(sisa_waktu / rata_jeda) if rata_jeda > 0 else 0
                    print(f"   Estimasi  : ~{sisa_kunjungan} kunjungan lagi")
                
                print()
                
                # Simulasi melihat website
                for _ in range(lama_melihat // 2):
                    if not running:
                        break
                    time.sleep(2)
                    simulasi_perilaku_manusia(statistik)
                
                # Sisa waktu lihat
                if lama_melihat % 2 != 0:
                    time.sleep(1)
                
                # Kadang buka tab baru
                if (KONFIGURASI["multi_tab"] and 
                    random.random() < KONFIGURASI.get("new_tab_chance", 0.1)):
                    print(f"{Warna.KUNING}  ⚡ Membuka tab baru...{Warna.RESET}")
                    if buka_tab_baru(KONFIGURASI["url"]):
                        statistik.tambah_tab_baru()
                    time.sleep(random.randint(2, 5))
                
                # Jeda antar kunjungan
                for i in range(jeda):
                    if not running:
                        break
                    if i % 5 == 0 and i > 0:
                        print(f"{Warna.CYAN}  ⏳ Menunggu {jeda-i} detik lagi...{Warna.RESET}")
                    time.sleep(1)
                
                # Tampilkan statistik singkat setiap 5 kunjungan
                if kunjungan_ke % 5 == 0:
                    sukses_rate = statistik.get_sukses_rate()
                    print(f"{Warna.MAGENTA}  📈 Statistik: {kunjungan_ke} kunjungan | "
                          f"Sukses: {sukses_rate:.1f}% | "
                          f"Scroll: {statistik.total_scroll} | "
                          f"Click: {statistik.total_click}{Warna.RESET}\n")
                
            except KeyboardInterrupt:
                print(f"\n{Warna.KUNING}⚠️  Bot dihentikan oleh user (Ctrl+C){Warna.RESET}")
                running = False
                break
            except Exception as e:
                statistik.tambah_error()
                print(f"{Warna.MERAH}⚠️  Error: {e}{Warna.RESET}")
                time.sleep(2)
        
        # Selesai
        statistik.waktu_akhir = time.time()
        
        # Tampilkan statistik akhir
        print(f"\n{Warna.CYAN}{Warna.BOLD}{'═'*70}{Warna.RESET}")
        print(f"{Warna.MAGENTA}{Warna.BOLD}📈 STATISTIK BOT 永恒之光里兹{Warna.RESET}")
        print(f"{Warna.CYAN}{'═'*70}{Warna.RESET}\n")
        
        total_durasi = statistik.get_durasi_berjalan()
        
        print(f"{Warna.PUTIH}Total Kunjungan   : {Warna.HIJAU}{statistik.total_kunjungan} kali{Warna.RESET}")
        print(f"{Warna.PUTIH}Berhasil          : {Warna.HIJAU}{statistik.kunjungan_berhasil} kali{Warna.RESET}")
        print(f"{Warna.PUTIH}Gagal             : {Warna.MERAH}{statistik.kunjungan_gagal} kali{Warna.RESET}")
        print(f"{Warna.PUTIH}Sukses Rate       : {Warna.HIJAU}{statistik.get_sukses_rate():.1f}%{Warna.RESET}")
        print(f"{Warna.PUTIH}Total Waktu       : {Warna.HIJAU}{format_time(total_durasi)} ({total_durasi:.0f} detik){Warna.RESET}")
        
        if statistik.total_kunjungan > 0:
            rata_jeda = total_durasi / statistik.total_kunjungan
            print(f"{Warna.PUTIH}Rata-rata Jeda    : {Warna.HIJAU}{rata_jeda:.1f} detik/kunjungan{Warna.RESET}")
        
        print()
        print(f"{Warna.PUTIH}Total Scroll      : {Warna.HIJAU}{statistik.total_scroll}{Warna.RESET}")
        print(f"{Warna.PUTIH}Total Click       : {Warna.HIJAU}{statistik.total_click}{Warna.RESET}")
        print(f"{Warna.PUTIH}Total Tab Baru    : {Warna.HIJAU}{statistik.total_tab_baru}{Warna.RESET}")
        print(f"{Warna.PUTIH}Total Error       : {Warna.MERAH}{statistik.total_errors}{Warna.RESET}")
        print()
        
        print(f"{Warna.KUNING}Statistik Browser:{Warna.RESET}")
        if statistik.browser_stats:
            for browser, jumlah in sorted(statistik.browser_stats.items(), 
                                          key=lambda x: x[1], reverse=True):
                persen = (jumlah / statistik.total_kunjungan) * 100
                bar = '█' * int(persen / 5) + '▒' * (20 - int(persen / 5))
                print(f"  ├─ {browser.title():10}: {jumlah:3d} kali ({persen:.1f}%) {bar}")
        else:
            print("  ├─ Tidak ada data browser")
        
        print(f"\n{Warna.HIJAU}✨ Bot selesai bekerja! Terima kasih menggunakan 永恒之光里兹{Warna.RESET}")
        print(f"{Warna.CYAN}{'═'*70}{Warna.RESET}\n")
        
        # Simpan log
        if KONFIGURASI.get("save_log", True):
            response = input(f"{Warna.KUNING}Simpan log ke file? (y/n): {Warna.RESET}").lower()
            if response == 'y':
                filename = simpan_log(statistik)
                if filename:
                    print(f"{Warna.HIJAU}✓ Log disimpan ke: {filename}{Warna.RESET}")
        
        # Tanya apakah mau lihat detail
        response = input(f"\n{Warna.KUNING}Lihat detail kunjungan? (y/n): {Warna.RESET}").lower()
        if response == 'y' and statistik.riwayat_kunjungan:
            print(f"\n{Warna.CYAN}10 Kunjungan Terakhir:{Warna.RESET}")
            print(f"{Warna.PUTIH}{'-'*60}{Warna.RESET}")
            for i, k in enumerate(statistik.riwayat_kunjungan[-10:]):
                status = f"{Warna.HIJAU}✓{Warna.RESET}" if k['berhasil'] else f"{Warna.MERAH}✗{Warna.RESET}"
                waktu = datetime.fromisoformat(k['waktu']).strftime('%H:%M:%S')
                print(f"  {status} [{waktu}] {k['browser'].title()} - {k['durasi']} detik")
        
        # Tunggu sebelum keluar
        print(f"\n{Warna.KUNING}Tekan ENTER untuk keluar...{Warna.RESET}")
        input()
        
    except Exception as e:
        print(f"{Warna.MERAH}Error fatal: {e}{Warna.RESET}")
        import traceback
        traceback.print_exc()
        print(f"\n{Warna.KUNING}Tekan ENTER untuk keluar...{Warna.RESET}")
        input()

if __name__ == "__main__":
    main()