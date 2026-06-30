#!/usr/bin/env python3
"""
CitraRasa — Setup Otomatis
Jalankan: python setup.py
"""
import subprocess, sys, os

def run(cmd, desc):
    print(f"\n>>> {desc}")
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"[GAGAL] {desc}")
        sys.exit(1)
    print(f"[OK] {desc}")

print("=" * 50)
print(" CitraRasa — Setup")
print("=" * 50)

run("pip install -r requirements.txt", "Install dependencies")

os.makedirs("static/uploads", exist_ok=True)
os.makedirs("static/sample",  exist_ok=True)
os.makedirs("logs",            exist_ok=True)
os.makedirs("model",           exist_ok=True)
os.makedirs("database",        exist_ok=True)
print("[OK] Folder dibuat")

run("python database/init_db.py", "Inisialisasi database")
run("python database/seed_db.py", "Mengisi data resep")

print("\n" + "=" * 50)
print(" Setup selesai!")
print(" Jalankan aplikasi: python app.py")
print(" Buka browser:      http://localhost:5000")
print("=" * 50)
