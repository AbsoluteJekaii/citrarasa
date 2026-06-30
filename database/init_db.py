import sqlite3
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config import DB_PATH

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.executescript('''
        CREATE TABLE IF NOT EXISTS makanan (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_kelas       TEXT UNIQUE NOT NULL,
            nama_display     TEXT NOT NULL,
            asal_daerah      TEXT NOT NULL,
            deskripsi_singkat TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS bahan (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            makanan_id INTEGER NOT NULL,
            nama_bahan TEXT NOT NULL,
            jumlah     TEXT NOT NULL,
            jenis      TEXT NOT NULL CHECK(jenis IN ('utama','opsional')),
            urutan     INTEGER NOT NULL,
            FOREIGN KEY (makanan_id) REFERENCES makanan(id)
        );

        CREATE TABLE IF NOT EXISTS langkah_masak (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            makanan_id    INTEGER NOT NULL,
            nomor_langkah INTEGER NOT NULL,
            instruksi     TEXT NOT NULL,
            FOREIGN KEY (makanan_id) REFERENCES makanan(id)
        );

        CREATE TABLE IF NOT EXISTS video_referensi (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            makanan_id    INTEGER NOT NULL,
            judul_video   TEXT NOT NULL,
            url_youtube   TEXT NOT NULL,
            thumbnail_url TEXT NOT NULL,
            FOREIGN KEY (makanan_id) REFERENCES makanan(id)
        );
    ''')

    conn.commit()
    conn.close()
    print(f"[OK] Database diinisialisasi: {DB_PATH}")

if __name__ == '__main__':
    init_db()
