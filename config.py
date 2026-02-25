# Konfigurasi Bot 永恒之光里兹
# -*- coding: utf-8 -*-

import os
from pathlib import Path

KONFIGURASI = {
    # URL Target - Ganti dengan URL Anda
    "url": "https://example.com",  # GANTI DENGAN URL ANDA
    
    # Durasi Bot Berjalan (dalam detik)
    # 1800 = 30 menit, 3600 = 1 jam, 7200 = 2 jam, 14400 = 4 jam
    "durasi": 3600,  # 1 jam default
    
    # Interval Kunjungan (dalam detik)
    "min_jeda": 8,    # Minimal jeda antar kunjungan
    "max_jeda": 25,   # Maksimal jeda antar kunjungan
    
    # Durasi melihat halaman (dalam detik)
    "min_lihat": 5,   # Minimal waktu melihat halaman
    "max_lihat": 30,  # Maksimal waktu melihat halaman
    
    # Mode Browser
    "incognito": True,        # Mode pribadi/incognito
    "multi_tab": True,        # Boleh buka banyak tab
    "headless": False,        # Mode tanpa tampilan (False agar terlihat)
    
    # Human-like Behavior (0.0 - 1.0)
    "scroll_chance": 0.7,      # 70% kemungkinan scroll
    "click_chance": 0.3,       # 30% kemungkinan klik random
    "new_tab_chance": 0.1,     # 10% kemungkinan buka tab baru
    "typing_chance": 0.2,      # 20% kemungkinan mengetik (simulasi)
    
    # Pengaturan Browser
    "prefer_browser": "auto",   # auto/chrome/firefox/edge/opera
    "max_browser_instance": 3,  # Maksimal browser yang dibuka bersamaan
    
    # Tampilan Console
    "console_width": 100,       # Lebar console
    "console_height": 40,       # Tinggi console
    "theme": "dark",            # dark/light
    "show_advanced": True,      # Tampilkan info detail
    
    # Bahasa
    "language": "id",           # id/en
    
    # Logging
    "save_log": True,           # Simpan log ke file
    "log_format": "json",       # json/txt
    "auto_open_dashboard": True # Buka dashboard otomatis
}

# JANGAN UBAH BAGIAN INI
PATH_BOT = Path(__file__).parent.absolute()
LOG_FOLDER = PATH_BOT / "logs"
DASHBOARD_FILE = PATH_BOT / "dashboard.html"

# Buat folder logs jika belum ada
if not LOG_FOLDER.exists():
    LOG_FOLDER.mkdir(parents=True, exist_ok=True)