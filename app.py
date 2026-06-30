# CitraRasa — Klasifikasi Makanan Indonesia Berbasis CNN
# Penulisan Ilmiah, Program Studi Informatika, Universitas Gunadarma 2025

import os, uuid, logging, time
from flask import Flask, request, render_template, jsonify, redirect, url_for
from werkzeug.utils import secure_filename

# ── path setup ──────────────────────────────────────────────────────────────
import sys
sys.path.insert(0, os.path.dirname(__file__))

from config import (DB_PATH, UPLOAD_FOLDER, ALLOWED_EXTENSIONS,
                    MAX_CONTENT_LENGTH, SECRET_KEY, FLASK_DEBUG, CLASSES, CLASS_DISPLAY)
from utils.db_helper import get_resep_lengkap, get_all_makanan
from utils.predict   import predict_food

# ── logging ─────────────────────────────────────────────────────────────────
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(name)s — %(message)s",
    handlers=[
        logging.FileHandler("logs/app.log"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

# ── app init ─────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.config["SECRET_KEY"]           = SECRET_KEY
app.config["MAX_CONTENT_LENGTH"]   = MAX_CONTENT_LENGTH
app.config["UPLOAD_FOLDER"]        = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ── helpers ──────────────────────────────────────────────────────────────────
def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def cleanup_upload(path: str):
    try:
        if path and os.path.exists(path):
            os.remove(path)
    except Exception:
        pass


# ── routes ───────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    makanan_list = [CLASS_DISPLAY[k] for k in CLASSES]
    return render_template("index.html", makanan_list=makanan_list)


@app.route("/predict", methods=["POST"])
def predict():
    save_path = None
    t0 = time.time()

    # — validasi request —
    if "image" not in request.files:
        return render_template("index.html",
                               makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                               error="Tidak ada file yang dipilih.")

    file = request.files["image"]
    if file.filename == "":
        return render_template("index.html",
                               makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                               error="Nama file kosong, pilih gambar terlebih dahulu.")

    if not allowed_file(file.filename):
        return render_template("index.html",
                               makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                               error="Format file tidak didukung. Gunakan JPG, PNG, atau WEBP.")

    # — simpan file sementara —
    ext       = file.filename.rsplit(".", 1)[1].lower()
    filename  = f"{uuid.uuid4().hex}.{ext}"
    save_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(save_path)

    # — prediksi —
    try:
        result = predict_food(save_path)
    except FileNotFoundError as e:
        cleanup_upload(save_path)
        return render_template("index.html",
                               makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                               error="Model AI belum tersedia. Latih model terlebih dahulu.")
    except Exception as e:
        cleanup_upload(save_path)
        logger.exception("Prediksi gagal")
        return render_template("index.html",
                               makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                               error="Terjadi kesalahan pada server. Silakan coba lagi.")

    elapsed = round((time.time() - t0) * 1000)

    if result is None:
        cleanup_upload(save_path)
        return render_template("index.html",
                               makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                               error="Maaf, kami tidak dapat mengenali makanan dalam foto ini. "
                                     "Coba foto yang lebih terang, jelas, dan fokus pada makanan.")

    if "error" in result:
        cleanup_upload(save_path)
        return render_template("index.html",
                               makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                               error=f"Prediksi gagal: {result['error']}")

    # — ambil resep —
    resep = get_resep_lengkap(result["class_name"])
    if not resep:
        cleanup_upload(save_path)
        return render_template("index.html",
                               makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                               error="Data resep belum tersedia untuk makanan ini.")

    logger.info(
        f"Prediksi: {result['class_name']} ({result['confidence_pct']}) "
        f"— file: {filename} — {elapsed}ms"
    )

    image_url = f"/static/uploads/{filename}"
    return render_template(
        "result.html",
        prediction=result,
        makanan=resep["makanan"],
        bahan=resep["bahan"],
        langkah_masak=resep["langkah_masak"],
        video=resep["video"],
        image_url=image_url,
        elapsed_ms=elapsed,
    )


@app.route("/api/makanan")
def api_makanan():
    return jsonify(get_all_makanan())


@app.route("/demo/<nama_kelas>")
def demo(nama_kelas):
    resep = get_resep_lengkap(nama_kelas)
    if not resep:
        return redirect(url_for("index"))
    fake_result = {
        "class_name": nama_kelas,
        "display":    CLASS_DISPLAY.get(nama_kelas, nama_kelas),
        "confidence": 0.98,
        "confidence_pct": "98.0%",
        "top3": [
            {"class_name": nama_kelas, "display": CLASS_DISPLAY.get(nama_kelas, nama_kelas),
             "confidence": 0.98, "confidence_pct": "98.0%"},
        ],
    }
    return render_template(
        "result.html",
        prediction=fake_result,
        makanan=resep["makanan"],
        bahan=resep["bahan"],
        langkah_masak=resep["langkah_masak"],
        video=resep["video"],
        image_url="/static/sample/sample_food.jpg",
        elapsed_ms=0,
    )


# ── error handlers ────────────────────────────────────────────────────────────
@app.errorhandler(413)
def too_large(e):
    return render_template("index.html",
                           makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                           error="Ukuran file terlalu besar. Maksimum 16 MB."), 413


@app.errorhandler(500)
def server_error(e):
    logger.exception("Server error")
    return render_template("index.html",
                           makanan_list=[CLASS_DISPLAY[k] for k in CLASSES],
                           error="Terjadi kesalahan internal. Silakan coba beberapa saat lagi."), 500


if __name__ == "__main__":
    app.run(debug=FLASK_DEBUG, host="0.0.0.0", port=5000)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)