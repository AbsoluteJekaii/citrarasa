import sqlite3
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config import DB_PATH


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def get_makanan_by_kelas(nama_kelas: str):
    conn = get_db_connection()
    row = conn.execute(
        "SELECT * FROM makanan WHERE nama_kelas = ?", (nama_kelas,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def get_bahan(makanan_id: int):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT nama_bahan, jumlah, jenis FROM bahan WHERE makanan_id = ? ORDER BY jenis, urutan",
        (makanan_id,)
    ).fetchall()
    conn.close()
    result = {"utama": [], "opsional": []}
    for r in rows:
        result[r["jenis"]].append({"nama_bahan": r["nama_bahan"], "jumlah": r["jumlah"]})
    return result


def get_langkah_masak(makanan_id: int):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT nomor_langkah, instruksi FROM langkah_masak WHERE makanan_id = ? ORDER BY nomor_langkah",
        (makanan_id,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_video_referensi(makanan_id: int):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT judul_video, url_youtube, thumbnail_url FROM video_referensi WHERE makanan_id = ?",
        (makanan_id,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_resep_lengkap(nama_kelas: str):
    makanan = get_makanan_by_kelas(nama_kelas)
    if not makanan:
        return None
    mid = makanan["id"]
    return {
        "makanan":      makanan,
        "bahan":        get_bahan(mid),
        "langkah_masak": get_langkah_masak(mid),
        "video":        get_video_referensi(mid),
    }


def get_all_makanan():
    conn = get_db_connection()
    rows = conn.execute("SELECT nama_kelas, nama_display, asal_daerah FROM makanan ORDER BY nama_display").fetchall()
    conn.close()
    return [dict(r) for r in rows]
