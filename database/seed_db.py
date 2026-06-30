import sqlite3
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config import DB_PATH
from database.init_db import init_db

# ─────────────────────────────────────────────────────────────
# DATA RESEP LENGKAP — 14 MAKANAN
# ─────────────────────────────────────────────────────────────

RESEP = [
    {
        "nama_kelas": "ayam_goreng",
        "nama_display": "Ayam Goreng",
        "asal_daerah": "Jawa, Indonesia",
        "deskripsi_singkat": "Potongan ayam yang dimarinasi bumbu rempah kemudian digoreng hingga keemasan dan renyah. Salah satu hidangan paling populer di seluruh Indonesia.",
        "bahan_utama": [
            ("1 ekor ayam", "potong 8-12 bagian"),
            ("5 siung bawang putih", "haluskan"),
            ("3 siung bawang merah", "haluskan"),
            ("2 cm kunyit", "bakar lalu haluskan"),
            ("2 cm jahe", "haluskan"),
            ("2 batang serai", "memarkan"),
            ("3 lembar daun salam", ""),
            ("1 sdm garam", ""),
            ("1 sdt merica bubuk", ""),
            ("Minyak goreng secukupnya", "untuk menggoreng"),
        ],
        "bahan_opsional": [
            ("2 sdm air asam jawa", "untuk marinasi"),
            ("1 sdt ketumbar bubuk", "tambahan aroma"),
            ("2 lembar daun jeruk", "rebus bersama"),
            ("1 sdt gula merah serut", "keseimbangan rasa"),
        ],
        "langkah": [
            "Haluskan bawang putih, bawang merah, kunyit bakar, dan jahe hingga menjadi pasta bumbu yang halus.",
            "Campur ayam dengan bumbu halus, tambahkan serai memarkan, daun salam, garam, dan merica. Aduk hingga seluruh permukaan ayam terbalut rata.",
            "Diamkan ayam dalam bumbu minimal 30 menit di lemari es, atau semalam untuk hasil yang lebih meresap.",
            "Rebus ayam berbumbu dengan sedikit air (200 ml) hingga setengah matang dan air menyusut. Proses ini membuat bumbu meresap ke dalam daging.",
            "Panaskan minyak goreng dalam jumlah banyak di wajan. Goreng ayam dengan api sedang hingga berwarna kuning keemasan dan tekstur kulit renyah.",
            "Angkat dan tiriskan di atas kertas minyak untuk menyerap minyak berlebih.",
            "Sajikan dengan nasi hangat, lalapan segar, dan sambal.",
        ],
        "video": ("Ayam Goreng Renyah Bumbu Kuning | Dapur Masakin", "https://www.youtube.com/watch?v=IxwZ0ZMqFXc", "https://img.youtube.com/vi/IxwZ0ZMqFXc/hqdefault.jpg"),
    },
    {
        "nama_kelas": "bakso",
        "nama_display": "Bakso",
        "asal_daerah": "Jawa Tengah / Jawa Timur",
        "deskripsi_singkat": "Bola daging sapi kenyal yang disajikan dalam kuah kaldu bening beraroma, biasanya dilengkapi mie, bihun, tahu, dan pelengkap lainnya.",
        "bahan_utama": [
            ("500 gram daging sapi giling", "pilih yang segar"),
            ("100 gram tepung tapioka", ""),
            ("3 siung bawang putih", "goreng lalu haluskan"),
            ("1 butir putih telur", ""),
            ("1 sdt garam", ""),
            ("1 sdt merica bubuk", ""),
            ("1/2 sdt baking powder", "agar bakso mengembang"),
            ("Es batu secukupnya", "untuk menjaga adonan dingin"),
        ],
        "bahan_opsional": [
            ("100 gram tulang sapi", "untuk kaldu lebih gurih"),
            ("1 batang seledri", "taburan kuah"),
            ("Bawang goreng secukupnya", "taburan"),
            ("Kecap manis / sambal", "pelengkap"),
        ],
        "langkah": [
            "Pastikan daging sapi dan semua bahan dalam keadaan dingin. Proses penggilingan daging dilakukan dua kali agar tekstur halus dan bakso menjadi kenyal.",
            "Campur daging giling dengan bawang putih goreng halus, garam, merica, dan baking powder dalam wadah. Aduk rata.",
            "Masukkan putih telur, aduk kembali. Tambahkan es batu serut sedikit demi sedikit sambil terus diuleni hingga adonan kalis, elastis, dan tidak lengket.",
            "Masukkan tepung tapioka, uleni kembali hingga tercampur sempurna.",
            "Didihkan air dalam panci besar. Bentuk bakso dengan cara menggenggam adonan di tangan lalu remas-pijit hingga keluar bulatan dari jempol dan telunjuk, ambil dengan sendok.",
            "Masukkan bakso ke dalam air panas (bukan mendidih, sekitar 80 derajat). Rebus hingga bakso mengapung, tanda sudah matang.",
            "Buat kaldu dari tulang sapi rebus dengan bawang putih goreng dan garam. Sajikan bakso dalam kuah kaldu panas bersama mie, tahu, dan taburan bawang goreng.",
        ],
        "video": ("Cara Membuat Bakso Sapi Kenyal Sempurna | Chef Arnold", "https://www.youtube.com/watch?v=OQXMPTRuSJ0", "https://img.youtube.com/vi/OQXMPTRuSJ0/hqdefault.jpg"),
    },
    {
        "nama_kelas": "bebek_betutu",
        "nama_display": "Bebek Betutu",
        "asal_daerah": "Bali",
        "deskripsi_singkat": "Bebek utuh yang dimarinasi bumbu base genep Bali yang kaya rempah, lalu dibungkus daun pisang dan dipanggang atau dikukus berjam-jam hingga dagingnya sangat lunak.",
        "bahan_utama": [
            ("1 ekor bebek muda", "bersihkan, tusuk-tusuk permukaannya"),
            ("10 siung bawang merah", ""),
            ("8 siung bawang putih", ""),
            ("4 cm kunyit", "bakar"),
            ("3 cm jahe", ""),
            ("3 cm lengkuas", ""),
            ("2 cm kencur", ""),
            ("5 buah cabai merah keriting", ""),
            ("3 batang serai", "memarkan"),
            ("4 lembar daun jeruk", ""),
            ("2 lembar daun salam", ""),
            ("2 sdt garam", ""),
            ("1 sdm minyak kelapa", "untuk menumis bumbu"),
        ],
        "bahan_opsional": [
            ("3 lembar daun pisang besar", "untuk membungkus"),
            ("1 sdt terasi bakar", "penguat rasa"),
            ("3 butir kemiri", "sangrai"),
            ("1/2 sdt merica hitam", ""),
        ],
        "langkah": [
            "Haluskan semua bumbu: bawang merah, bawang putih, kunyit bakar, jahe, lengkuas, kencur, kemiri sangrai, cabai, dan terasi bakar hingga menjadi pasta.",
            "Tumis bumbu halus bersama serai, daun jeruk, dan daun salam dengan minyak kelapa hingga harum dan matang (sekitar 10 menit api sedang).",
            "Beri garam dan sedikit gula merah, aduk rata. Dinginkan bumbu.",
            "Lumuri seluruh permukaan bebek dengan bumbu, tekan-tekan agar meresap. Isi juga rongga perut bebek dengan bumbu.",
            "Bungkus bebek dengan daun pisang berlapis-lapis, ikat rapat. Diamkan minimal 2 jam (idealnya semalam di lemari es).",
            "Kukus bebek berbungkus daun pisang selama 2-3 jam hingga daging sangat lunak dan hampir lepas dari tulang.",
            "Setelah dikukus, bakar atau panggang sebentar (15-20 menit) agar kulit kecokelatan dan harum. Sajikan dengan nasi putih dan sambal matah.",
        ],
        "video": ("Bebek Betutu Bali Asli | Kuliner Nusantara", "https://www.youtube.com/watch?v=Gf5t3ZeHpNY", "https://img.youtube.com/vi/Gf5t3ZeHpNY/hqdefault.jpg"),
    },
    {
        "nama_kelas": "gado_gado",
        "nama_display": "Gado-Gado",
        "asal_daerah": "Jakarta / Jawa Barat",
        "deskripsi_singkat": "Salad sayuran rebus dan lauk-pauk yang disiram saus kacang gurih manis. Hidangan sehat yang kaya protein dan serat, sangat populer di seluruh Indonesia.",
        "bahan_utama": [
            ("200 gram kacang tanah", "goreng"),
            ("3 buah cabai merah", "goreng"),
            ("4 siung bawang putih", "goreng"),
            ("1 sdt terasi bakar", ""),
            ("2 sdm gula merah serut", ""),
            ("1 sdt garam", ""),
            ("200 ml air matang", "untuk mengencerkan saus"),
            ("2 sdm air asam jawa", "dari 1 sdt asam + air"),
        ],
        "bahan_opsional": [
            ("Kangkung rebus", "secukupnya"),
            ("Tauge rebus", "100 gram"),
            ("Tempe goreng", "100 gram"),
            ("Tahu goreng", "2 buah"),
            ("Telur rebus", "2 butir"),
            ("Lontong", "2 buah"),
            ("Kerupuk", "pelengkap"),
            ("Bawang goreng", "taburan"),
        ],
        "langkah": [
            "Haluskan kacang tanah goreng, cabai goreng, bawang putih goreng, dan terasi bakar menggunakan cobek atau blender.",
            "Tambahkan gula merah, garam, dan air asam jawa ke dalam kacang halus. Aduk rata.",
            "Tuangkan air panas sedikit demi sedikit sambil terus diaduk hingga saus mencapai kekentalan yang diinginkan. Cicipi dan sesuaikan rasa.",
            "Rebus sayuran secara terpisah: kangkung, tauge, bayam, buncis hingga matang tapi masih segar (jangan terlalu lembek).",
            "Goreng tahu dan tempe hingga kecokelatan, tiriskan.",
            "Tata semua bahan di atas piring: lontong/kentang, sayuran rebus, tahu, tempe, telur rebus belah.",
            "Siramkan saus kacang hangat di atas semua bahan. Taburi bawang goreng dan sajikan dengan kerupuk.",
        ],
        "video": ("Gado-Gado Jakarta Saus Kacang Spesial | Masak Apa Hari Ini", "https://www.youtube.com/watch?v=BUoVsGKEo5c", "https://img.youtube.com/vi/BUoVsGKEo5c/hqdefault.jpg"),
    },
    {
        "nama_kelas": "gudeg",
        "nama_display": "Gudeg",
        "asal_daerah": "Yogyakarta",
        "deskripsi_singkat": "Masakan dari nangka muda yang dimasak berjam-jam dengan santan dan rempah hingga berwarna cokelat kemerahan dan bercita rasa manis gurih. Ikon kuliner Kota Gudeg.",
        "bahan_utama": [
            ("1 kg nangka muda", "potong kotak 3 cm"),
            ("500 ml santan kental", "dari 1 butir kelapa"),
            ("500 ml santan encer", ""),
            ("200 gram gula merah", "serut halus"),
            ("5 lembar daun salam", ""),
            ("3 lembar daun jati kering", "untuk warna cokelat alami"),
            ("2 batang serai", "memarkan"),
            ("1 sdt garam", ""),
        ],
        "bahan_opsional": [
            ("8 butir telur rebus", "kupas, masak bersama gudeg"),
            ("Opor ayam", "pelengkap wajib"),
            ("Sambal krecek", "pelengkap pedas"),
            ("1 sdt ketumbar sangrai", "ditambahkan ke bumbu"),
        ],
        "langkah": [
            "Rebus nangka muda yang sudah dipotong dalam air mendidih selama 20 menit untuk menghilangkan getah. Tiriskan.",
            "Haluskan bawang merah, bawang putih, kemiri sangrai, dan ketumbar. Tumis dengan minyak hingga harum.",
            "Masukkan nangka muda ke dalam wajan atau panci besar. Tambahkan bumbu halus, serai, daun salam, daun jati, dan gula merah.",
            "Tuangkan santan encer, masak dengan api sedang sambil sesekali diaduk agar santan tidak pecah.",
            "Setelah santan encer menyusut, tambahkan santan kental. Masak terus dengan api kecil selama 3-4 jam hingga nangka lunak dan berwarna cokelat kemerahan.",
            "Masukkan telur rebus kupas ke dalam gudeg, biarkan meresap 30 menit sebelum api dimatikan.",
            "Sajikan gudeg dengan nasi putih, opor ayam, sambal krecek, dan telur gudeg.",
        ],
        "video": ("Resep Gudeg Jogja Asli Anti Gagal | Dapur Umami", "https://www.youtube.com/watch?v=k5g5VfZqVXw", "https://img.youtube.com/vi/k5g5VfZqVXw/hqdefault.jpg"),
    },
    {
        "nama_kelas": "ikan_goreng",
        "nama_display": "Ikan Goreng",
        "asal_daerah": "Indonesia (Nasional)",
        "deskripsi_singkat": "Ikan segar yang dimarinasi bumbu kuning sederhana lalu digoreng hingga garing di luar namun tetap lembut di dalam. Lauk favorit di semua meja makan Indonesia.",
        "bahan_utama": [
            ("2 ekor ikan (gurame/nila/lele)", "bersihkan, beri sayatan"),
            ("4 siung bawang putih", "haluskan"),
            ("2 cm kunyit", "haluskan"),
            ("1 cm jahe", "haluskan"),
            ("1 sdt garam", ""),
            ("1/2 sdt merica bubuk", ""),
            ("1 sdm air jeruk nipis", "untuk menghilangkan amis"),
            ("Minyak goreng", "untuk menggoreng"),
        ],
        "bahan_opsional": [
            ("1 sdt ketumbar bubuk", ""),
            ("2 lembar daun jeruk", "rebus bersama ikan"),
            ("1 sdt gula pasir", "keseimbangan rasa"),
            ("Tepung beras", "untuk lapisan renyah"),
        ],
        "langkah": [
            "Bersihkan ikan, buang sisik, insang, dan isi perut. Buat sayatan diagonal di kedua sisi agar bumbu meresap dan matang merata.",
            "Lumuri ikan dengan air jeruk nipis dan garam, diamkan 10 menit, bilas kembali. Ini menghilangkan bau amis.",
            "Haluskan bawang putih, kunyit, jahe, garam, dan merica menjadi pasta bumbu.",
            "Lumuri seluruh permukaan ikan dan bagian dalam sayatan dengan bumbu halus secara merata.",
            "Diamkan minimal 15-30 menit agar bumbu meresap. Untuk hasil terbaik, marinasi 1 jam.",
            "Panaskan minyak goreng dalam jumlah cukup banyak. Goreng ikan dengan api sedang-besar. Jangan dibalik terlalu cepat agar tidak hancur.",
            "Goreng masing-masing sisi selama 5-7 menit hingga berwarna kuning keemasan dan renyah. Angkat dan tiriskan. Sajikan segera.",
        ],
        "video": ("Ikan Goreng Crispy Bumbu Kuning | Nyam Nyam Kitchen", "https://www.youtube.com/watch?v=8kIgTnjO-YQ", "https://img.youtube.com/vi/8kIgTnjO-YQ/hqdefault.jpg"),
    },
    {
        "nama_kelas": "mie_goreng",
        "nama_display": "Mie Goreng",
        "asal_daerah": "Indonesia (Nasional)",
        "deskripsi_singkat": "Mie kuning yang ditumis dengan bumbu kecap manis, sayuran, dan pilihan protein. Sajian sarapan atau makan malam yang cepat, lezat, dan bisa dikustomisasi.",
        "bahan_utama": [
            ("200 gram mie kuning basah", "atau 150 gram mie kering, rebus terlebih dahulu"),
            ("3 siung bawang putih", "cincang halus"),
            ("3 siung bawang merah", "iris tipis"),
            ("2 sdm kecap manis", ""),
            ("1 sdm saus tiram", ""),
            ("1 sdt kecap asin", ""),
            ("1 sdt garam", ""),
            ("1/2 sdt merica bubuk", ""),
            ("2 sdm minyak goreng", "untuk menumis"),
        ],
        "bahan_opsional": [
            ("1 butir telur", "orak-arik"),
            ("100 gram ayam suwir / udang", ""),
            ("Sawi hijau / kol", "iris kasar"),
            ("Daun bawang", "iris"),
            ("Bakso / sosis", "iris"),
            ("Bawang goreng", "taburan"),
        ],
        "langkah": [
            "Jika menggunakan mie kering, rebus terlebih dahulu hingga setengah matang. Tiriskan dan siram air dingin agar tidak saling menempel.",
            "Panaskan minyak di wajan besar dengan api besar. Tumis bawang putih dan bawang merah hingga harum dan keemasan.",
            "Masukkan ayam atau udang (jika ada), tumis hingga berubah warna.",
            "Dorong bahan ke pinggir wajan, kocok telur di tengah, buat orak-arik setengah matang.",
            "Masukkan mie ke dalam wajan, aduk rata bersama semua bahan.",
            "Tambahkan kecap manis, saus tiram, kecap asin, garam, dan merica. Aduk cepat dengan api besar agar mie tidak lembek.",
            "Masukkan sayuran, tumis sebentar hingga layu. Koreksi rasa, angkat dan taburi bawang goreng.",
        ],
        "video": ("Mie Goreng Spesial Warung Kaki Lima | Masakan Rumahan", "https://www.youtube.com/watch?v=9YbA3TLQZGM", "https://img.youtube.com/vi/9YbA3TLQZGM/hqdefault.jpg"),
    },
    {
        "nama_kelas": "nasi_goreng",
        "nama_display": "Nasi Goreng",
        "asal_daerah": "Indonesia (Nasional)",
        "deskripsi_singkat": "Nasi matang yang ditumis dengan bumbu, kecap manis, dan berbagai pelengkap. Diakui CNN sebagai salah satu makanan terenak di dunia dan menjadi kebanggaan kuliner Indonesia.",
        "bahan_utama": [
            ("2 piring nasi putih", "sebaiknya nasi sisa kemarin, lebih kering"),
            ("3 siung bawang putih", "cincang"),
            ("4 siung bawang merah", "iris tipis"),
            ("3 buah cabai merah", "iris serong"),
            ("2 sdm kecap manis", ""),
            ("1 sdt garam", ""),
            ("1/2 sdt merica bubuk", ""),
            ("1 sdt saus tiram", ""),
            ("2 sdm minyak goreng", ""),
        ],
        "bahan_opsional": [
            ("1 butir telur", "ceplok atau orak-arik"),
            ("Ayam suwir / udang / bakso", "sesuai selera"),
            ("Daun bawang & seledri", "cincang untuk taburan"),
            ("Kerupuk & acar", "pelengkap"),
            ("Tomat & mentimun", "lalapan"),
            ("Bawang goreng", "taburan"),
        ],
        "langkah": [
            "Siapkan nasi yang sudah dingin (nasi sisa lebih baik karena lebih kering dan tidak menggumpal saat digoreng).",
            "Panaskan minyak di wajan besar dengan api besar-sedang. Tumis bawang putih dan bawang merah hingga harum.",
            "Masukkan cabai merah iris, tumis sebentar hingga layu.",
            "Jika ingin orak-arik telur, kocok telur di sisi wajan kosong, aduk cepat setengah matang.",
            "Masukkan nasi, aduk dan tekan-tekan dengan spatula agar nasi tidak menggumpal dan tercampur rata dengan bumbu.",
            "Tambahkan kecap manis, saus tiram, garam, dan merica. Aduk terus dengan api besar agar nasi mengering dan berbumbu merata.",
            "Masukkan bahan pelengkap (ayam/udang/bakso), aduk rata. Koreksi rasa. Sajikan dengan telur ceplok di atas, taburan bawang goreng, kerupuk, dan lalapan.",
        ],
        "video": ("Nasi Goreng Spesial Hotel Berbintang | William Gozali", "https://www.youtube.com/watch?v=qP1_pOkqfes", "https://img.youtube.com/vi/qP1_pOkqfes/hqdefault.jpg"),
    },
    {
        "nama_kelas": "nasi_padang",
        "nama_display": "Nasi Padang",
        "asal_daerah": "Sumatera Barat",
        "deskripsi_singkat": "Nasi putih yang disajikan bersama berbagai lauk masakan Minang yang kaya rempah: rendang, gulai, dendeng balado, ayam pop, dan sambal hijau.",
        "bahan_utama": [
            ("2 piring nasi putih", ""),
            ("200 gram daging sapi", "untuk rendang mini"),
            ("1 potong ayam", "untuk gulai"),
            ("400 ml santan kental", ""),
            ("5 siung bawang merah", "haluskan"),
            ("4 siung bawang putih", "haluskan"),
            ("3 cm kunyit", "haluskan"),
            ("2 batang serai", "memarkan"),
            ("3 lembar daun jeruk", ""),
            ("Garam dan gula secukupnya", ""),
        ],
        "bahan_opsional": [
            ("Sambal hijau segar", "cabe hijau + bawang goreng"),
            ("Perkedel kentang", ""),
            ("Dadar gulung isi daging", ""),
            ("Sayur nangka / daun singkong", "dimasak gulai"),
            ("Kerupuk merah", "pelengkap wajib"),
        ],
        "langkah": [
            "Haluskan bawang merah, bawang putih, kunyit, lengkuas, jahe, dan kemiri untuk membuat bumbu dasar masakan Padang.",
            "Untuk gulai ayam: tumis bumbu halus bersama serai, daun jeruk, daun kunyit hingga harum dan matang.",
            "Masukkan potongan ayam, aduk rata dengan bumbu hingga berubah warna.",
            "Tuangkan santan encer, masak hingga mendidih. Tambahkan santan kental, kecilkan api, masak hingga ayam matang dan kuah mengental.",
            "Untuk sambal hijau: goreng cabai hijau besar dan cabai rawit hijau sebentar, haluskan kasar bersama bawang merah goreng dan garam.",
            "Buat perkedel: haluskan kentang rebus, campur dengan cincangan bawang merah goreng, seledri, telur, dan garam. Bentuk bulat gepeng, goreng hingga keemasan.",
            "Sajikan nasi putih dengan semua lauk ditata di sekitarnya. Cara makan khas Padang: ambil sendiri lauk yang diinginkan.",
        ],
        "video": ("Memasak Nasi Padang Lengkap di Rumah | Devina Hermawan", "https://www.youtube.com/watch?v=g8X3PkCVLVA", "https://img.youtube.com/vi/g8X3PkCVLVA/hqdefault.jpg"),
    },
    {
        "nama_kelas": "pempek",
        "nama_display": "Pempek",
        "asal_daerah": "Palembang, Sumatera Selatan",
        "deskripsi_singkat": "Olahan ikan tenggiri dan sagu yang kenyal, disajikan dengan cuko — kuah hitam asam pedas manis yang menjadi jiwa dari pempek. Salah satu kuliner terpopuler dari Sumatera.",
        "bahan_utama": [
            ("500 gram ikan tenggiri", "haluskan, buang duri"),
            ("250 gram tepung sagu", ""),
            ("1 butir telur", ""),
            ("1 sdt garam", ""),
            ("1/2 sdt merica bubuk", ""),
            ("100 ml air es", "sedikit demi sedikit"),
        ],
        "bahan_opsional": [
            ("3 sdm gula merah serut", "untuk cuko"),
            ("5 buah cabai rawit", "untuk cuko pedas"),
            ("3 sdm cuka / air asam jawa", "untuk cuko"),
            ("2 siung bawang putih", "untuk cuko"),
            ("Timun serut", "pelengkap"),
            ("Ebi / udang kering", "isian pempek kapal selam"),
        ],
        "langkah": [
            "Haluskan daging ikan tenggiri yang sudah bersih dari duri menggunakan blender atau ulekan hingga menjadi pasta halus.",
            "Campur ikan halus dengan garam, merica, dan telur. Aduk rata.",
            "Tambahkan tepung sagu sedikit demi sedikit, uleni dengan tangan sambil tambahkan air es hingga adonan kalis, tidak lengket, dan bisa dibentuk.",
            "Bentuk adonan sesuai jenis yang diinginkan: bulat panjang (lenjer), gepeng (adaan), atau isi telur (kapal selam yang diisi telur mentah).",
            "Rebus pempek dalam air mendidih hingga mengapung dan matang. Angkat dan tiriskan.",
            "Buat cuko: rebus gula merah, air, bawang putih, dan cabai rawit. Saring, tambahkan cuka dan garam. Cicipi, seimbangkan rasa asam-pedas-manis.",
            "Goreng pempek rebus hingga kuning keemasan. Sajikan dengan cuko, timun serut, dan mi kuning.",
        ],
        "video": ("Pempek Palembang Asli + Resep Cuko | Halo Sobat Masak", "https://www.youtube.com/watch?v=O9VvhTzlVFo", "https://img.youtube.com/vi/O9VvhTzlVFo/hqdefault.jpg"),
    },
    {
        "nama_kelas": "rawon",
        "nama_display": "Rawon",
        "asal_daerah": "Jawa Timur",
        "deskripsi_singkat": "Sup daging sapi berkuah hitam pekat yang warna dan aroma khasnya berasal dari kluwek. Hidangan berkuah terkaya rempah dari Jawa Timur dengan cita rasa dalam dan kompleks.",
        "bahan_utama": [
            ("500 gram daging sandung lamur", "potong kotak 2 cm"),
            ("5 buah kluwek", "ambil isinya, rendam air panas"),
            ("8 siung bawang merah", ""),
            ("5 siung bawang putih", ""),
            ("3 cm lengkuas", "memarkan"),
            ("2 batang serai", "memarkan"),
            ("4 lembar daun jeruk", ""),
            ("2 lembar daun salam", ""),
            ("1 sdt ketumbar sangrai", "haluskan"),
            ("1 sdt garam", ""),
            ("1,5 liter air", "untuk kuah"),
        ],
        "bahan_opsional": [
            ("Tauge pendek", "pelengkap segar"),
            ("Telur asin belah", "pelengkap"),
            ("Sambal terasi segar", "bagi yang suka pedas"),
            ("Tempe goreng", "pelengkap"),
            ("Bawang goreng", "taburan"),
        ],
        "langkah": [
            "Keluarkan isi kluwek, rendam dalam air panas 10 menit hingga lunak. Haluskan isi kluwek bersama sedikit air.",
            "Haluskan bawang merah, bawang putih, ketumbar, dan kunyit. Campurkan dengan kluwek halus, aduk rata.",
            "Tumis bumbu halus bersama lengkuas, serai, daun jeruk, dan daun salam dengan sedikit minyak hingga harum dan matang sempurna (10-15 menit).",
            "Masukkan potongan daging sapi, aduk rata bersama bumbu hingga seluruh permukaan daging berubah warna.",
            "Tuangkan air, didihkan, kecilkan api, dan masak sekitar 60-90 menit hingga daging empuk dan kuah berwarna hitam pekat.",
            "Koreksi rasa dengan garam dan gula. Kuah rawon yang baik berwarna hitam pekat mengkilat dengan aroma kluwek yang kuat.",
            "Sajikan dalam mangkuk panas bersama nasi, tauge, telur asin, dan bawang goreng. Sambal terasi di sisi.",
        ],
        "video": ("Rawon Setan Surabaya Asli | Resep Daging Kluwek", "https://www.youtube.com/watch?v=9T67g0Fznl8", "https://img.youtube.com/vi/9T67g0Fznl8/hqdefault.jpg"),
    },
    {
        "nama_kelas": "rendang",
        "nama_display": "Rendang",
        "asal_daerah": "Sumatera Barat",
        "deskripsi_singkat": "Daging sapi yang dimasak perlahan dalam santan dan rempah selama 4-6 jam hingga seluruh cairan terserap dan mengering. Dinobatkan CNN sebagai makanan terlezat di dunia.",
        "bahan_utama": [
            ("1 kg daging sapi paha belakang", "potong kotak 4 cm"),
            ("1,5 liter santan kental", "dari 2 butir kelapa"),
            ("6 batang serai", "memarkan bagian putihnya"),
            ("8 lembar daun jeruk", ""),
            ("4 lembar daun kunyit", ""),
            ("2 lembar daun salam", ""),
            ("100 gram kelapa parut", "sangrai hingga kecokelatan, haluskan"),
        ],
        "bahan_opsional": [
            ("Cabai rawit merah", "tambahan pedas"),
            ("3 buah asam kandis", "pengasam alami khas Minang"),
            ("1 sdt gula merah", "sedikit untuk keseimbangan"),
        ],
        "langkah": [
            "Haluskan bumbu: 12 bawang merah, 6 bawang putih, 8 cabai merah keriting, 5 cabai rawit, 3 cm jahe, 3 cm kunyit, 3 cm lengkuas, 4 kemiri sangrai.",
            "Masukkan daging, bumbu halus, serai, daun jeruk, daun kunyit, dan daun salam ke dalam wajan besar atau kuali.",
            "Tuangkan santan kental, aduk rata. Nyalakan api besar, didihkan sambil terus diaduk agar santan tidak pecah di awal.",
            "Setelah mendidih, kecilkan api menjadi sedang. Masak sambil sesekali diaduk. Jangan ditinggal terlalu lama.",
            "Setelah sekitar 2 jam, cairan mulai menyusut dan berubah menjadi minyak. Tambahkan kelapa sangrai halus.",
            "Kecilkan api ke paling kecil. Terus aduk lebih sering saat cairan hampir habis agar tidak gosong. Rendang matang saat berwarna cokelat tua kehitaman.",
            "Total waktu masak 4-6 jam. Rendang kering bisa tahan hingga 1 bulan di suhu ruang. Sajikan dengan nasi putih panas.",
        ],
        "video": ("Rendang Daging Asli Minang Anti Gagal | Chef Yuda Bustara", "https://www.youtube.com/watch?v=_vfhSWjxGjI", "https://img.youtube.com/vi/_vfhSWjxGjI/hqdefault.jpg"),
    },
    {
        "nama_kelas": "sate",
        "nama_display": "Sate",
        "asal_daerah": "Madura / Jawa",
        "deskripsi_singkat": "Potongan daging yang ditusuk bambu dan dibakar di atas bara arang, disajikan dengan bumbu kacang atau kecap. Makanan jalanan paling ikonik dan digemari di seluruh Indonesia.",
        "bahan_utama": [
            ("500 gram daging ayam / sapi / kambing", "potong kotak 2 cm"),
            ("200 gram kacang tanah goreng", "untuk bumbu kacang"),
            ("4 siung bawang putih", "haluskan"),
            ("4 buah cabai merah", "haluskan"),
            ("3 sdm kecap manis", ""),
            ("1 sdm minyak goreng", "untuk olesan"),
            ("Tusuk sate bambu", "rendam air dulu agar tidak terbakar"),
        ],
        "bahan_opsional": [
            ("1 sdm air jeruk nipis", "marinasi daging"),
            ("1 sdt ketumbar bubuk", ""),
            ("Lontong / nasi", "pelengkap"),
            ("Irisan bawang merah & cabai rawit", "pelengkap"),
        ],
        "langkah": [
            "Tusuk 4-5 potong daging ke setiap tusuk bambu yang sudah direndam air.",
            "Campur kecap manis dengan 1 sdm minyak, bawang putih halus, dan sedikit garam untuk olesan.",
            "Nyalakan arang hingga membara rata. Letakkan sate di atas bara, panggang sambil bolak-balik.",
            "Olesi sate dengan campuran kecap manis setiap kali dibalik agar mengkilat dan karamelisasi.",
            "Panggang selama 10-15 menit hingga daging matang dengan sedikit gosong di pinggirnya (efek bakar arang).",
            "Buat bumbu kacang: haluskan kacang tanah goreng, campurkan dengan bawang putih dan cabai halus, kecap manis, air panas. Masak sebentar hingga mengental.",
            "Sajikan sate panas dengan bumbu kacang di sisi, lontong atau nasi, irisan bawang merah, dan cabai rawit segar.",
        ],
        "video": ("Sate Madura Bumbu Kacang Spesial | Masak dengan Yuda", "https://www.youtube.com/watch?v=kOfCVZOExvA", "https://img.youtube.com/vi/kOfCVZOExvA/hqdefault.jpg"),
    },
    {
        "nama_kelas": "soto",
        "nama_display": "Soto Ayam",
        "asal_daerah": "Indonesia (Nasional)",
        "deskripsi_singkat": "Sup ayam berkuah kuning bening dengan rempah harum. Setiap daerah punya versinya sendiri — soto Betawi, soto Lamongan, coto Makassar — menjadikannya ikon kuliner nusantara.",
        "bahan_utama": [
            ("1 ekor ayam kampung", "potong 4 bagian"),
            ("2 liter air", "untuk merebus"),
            ("5 siung bawang merah", ""),
            ("4 siung bawang putih", ""),
            ("3 cm kunyit", "bakar"),
            ("2 cm jahe", "memarkan"),
            ("2 batang serai", "memarkan"),
            ("4 lembar daun jeruk", ""),
            ("2 lembar daun salam", ""),
            ("1 sdt ketumbar", "sangrai"),
            ("Garam dan merica secukupnya", ""),
        ],
        "bahan_opsional": [
            ("Mie bihun / soun", "rebus, pelengkap"),
            ("Tauge", "blanch sebentar"),
            ("Telur rebus", "belah dua"),
            ("Daun bawang & seledri", "iris halus"),
            ("Perkedel kentang", ""),
            ("Sambal rawit & jeruk nipis", "pelengkap"),
        ],
        "langkah": [
            "Rebus ayam dalam 2 liter air dengan jahe, serai, dan daun salam. Buang busa yang muncul agar kaldu jernih. Rebus 45 menit hingga ayam matang.",
            "Angkat ayam, suwir-suwir dagingnya. Sisihkan. Saring kaldu, sisihkan.",
            "Haluskan bawang merah, bawang putih, kunyit bakar, ketumbar sangrai, dan kemiri.",
            "Tumis bumbu halus dengan sedikit minyak hingga harum dan matang. Masukkan ke dalam kaldu.",
            "Masak kembali kaldu berbumbu dengan api sedang. Tambahkan daun jeruk, serai, garam, dan merica. Cicipi rasa.",
            "Panaskan kuah soto hingga mendidih. Tata bihun rebus, tauge, dan suwiran ayam dalam mangkuk.",
            "Tuang kuah panas di atas isian mangkuk. Taburi daun bawang, seledri, dan bawang goreng. Sajikan dengan perkedel, sambal, dan jeruk nipis.",
        ],
        "video": ("Soto Ayam Lamongan Asli Bening Gurih | Resep Dapur Uti", "https://www.youtube.com/watch?v=qLKBxkVTB4A", "https://img.youtube.com/vi/qLKBxkVTB4A/hqdefault.jpg"),
    },
]


def seed_db():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("DELETE FROM video_referensi")
    c.execute("DELETE FROM langkah_masak")
    c.execute("DELETE FROM bahan")
    c.execute("DELETE FROM makanan")

    for r in RESEP:
        c.execute(
            "INSERT INTO makanan (nama_kelas, nama_display, asal_daerah, deskripsi_singkat) VALUES (?,?,?,?)",
            (r["nama_kelas"], r["nama_display"], r["asal_daerah"], r["deskripsi_singkat"]),
        )
        mid = c.lastrowid

        for urutan, (nama, jumlah) in enumerate(r["bahan_utama"], 1):
            c.execute(
                "INSERT INTO bahan (makanan_id, nama_bahan, jumlah, jenis, urutan) VALUES (?,?,?,?,?)",
                (mid, nama, jumlah, "utama", urutan),
            )
        for urutan, (nama, jumlah) in enumerate(r["bahan_opsional"], 1):
            c.execute(
                "INSERT INTO bahan (makanan_id, nama_bahan, jumlah, jenis, urutan) VALUES (?,?,?,?,?)",
                (mid, nama, jumlah, "opsional", urutan),
            )

        for no, instruksi in enumerate(r["langkah"], 1):
            c.execute(
                "INSERT INTO langkah_masak (makanan_id, nomor_langkah, instruksi) VALUES (?,?,?)",
                (mid, no, instruksi),
            )

        judul, url, thumb = r["video"]
        c.execute(
            "INSERT INTO video_referensi (makanan_id, judul_video, url_youtube, thumbnail_url) VALUES (?,?,?,?)",
            (mid, judul, url, thumb),
        )

        print(f"  [OK] {r['nama_display']}")

    conn.commit()
    conn.close()
    print(f"\n[SELESAI] {len(RESEP)} makanan berhasil ditambahkan ke database.")


if __name__ == "__main__":
    seed_db()
