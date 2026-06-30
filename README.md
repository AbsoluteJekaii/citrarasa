# CitraRasa 🍽️
**Klasifikasi Makanan Indonesia Berbasis CNN**

Aplikasi web yang mengenali foto makanan Indonesia menggunakan Convolutional Neural Network (MobileNetV2), lalu menampilkan nama, asal daerah, bahan-bahan, cara memasak, dan video tutorial secara otomatis.

---

## Stack
- **Backend**: Python 3.10 + Flask 3.0
- **ML**: TensorFlow 2.13 + Keras (MobileNetV2, transfer learning)
- **Database**: SQLite
- **Frontend**: HTML + CSS + JavaScript (Vanilla)
- **Training**: Google Colab (GPU T4)

## 14 Kelas Makanan
Ayam Goreng · Bakso · Bebek Betutu · Gado-Gado · Gudeg · Ikan Goreng · Mie Goreng · Nasi Goreng · Nasi Padang · Pempek · Rawon · Rendang · Sate · Soto

## Dataset
- **Kaggle**: `rizkyyk/dataset-food-classification`
- **Mendeley**: `vtjd68bmwt` (Ashari, 2023)

---

## Instalasi

```bash
# 1. Clone / download proyek
cd citrarasa

# 2. Setup otomatis (install deps + init DB + seed resep)
python setup.py

# 3. Latih model di Google Colab (lihat model/train_model_colab.py)
#    Salin hasil food_classifier.h5 ke folder model/

# 4. Jalankan aplikasi
python app.py
# Buka: http://localhost:5000
```

## Struktur Proyek
```
citrarasa/
├── app.py                    # Flask app utama
├── config.py                 # Konfigurasi path & konstanta
├── setup.py                  # Script setup otomatis
├── requirements.txt
├── database/
│   ├── init_db.py            # Buat skema tabel
│   ├── seed_db.py            # Isi 14 resep makanan
│   └── citrarasa.db           # SQLite (auto-generated)
├── model/
│   ├── train_model_colab.py  # Script training Colab
│   └── food_classifier.h5   # Model hasil training
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   └── uploads/              # Gambar sementara
├── templates/
│   ├── index.html            # Halaman upload
│   └── result.html           # Halaman hasil
└── utils/
    ├── predict.py            # Preprocessing & inferensi
    └── db_helper.py          # Query SQLite
```

## API
| Method | Endpoint | Deskripsi |
|--------|----------|-----------|
| GET  | `/` | Halaman upload |
| POST | `/predict` | Upload gambar → hasil prediksi |
| GET  | `/api/makanan` | Daftar semua makanan (JSON) |
| GET  | `/demo/<kelas>` | Demo tanpa upload |

---

*Penulisan Ilmiah — Program Studi Informatika — Universitas Gunadarma 2025*
