import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

MODEL_PATH     = os.path.join(BASE_DIR, 'model', 'food_classifier.h5')
DB_PATH        = os.path.join(BASE_DIR, 'database', 'citrarasa.db')
UPLOAD_FOLDER  = os.path.join(BASE_DIR, 'static', 'uploads')
SAMPLE_FOLDER  = os.path.join(BASE_DIR, 'static', 'sample')
LOG_PATH       = os.path.join(BASE_DIR, 'logs', 'app.log')

IMAGE_SIZE = (224, 224)

CLASSES = [
    'ayam_goreng', 'bakso', 'bebek_betutu', 'gado_gado',
    'gudeg', 'ikan_goreng', 'mie_goreng', 'nasi_goreng',
    'nasi_padang', 'pempek', 'rawon', 'rendang', 'sate', 'soto'
]

CLASS_DISPLAY = {
    'ayam_goreng':  'Ayam Goreng',
    'bakso':        'Bakso',
    'bebek_betutu': 'Bebek Betutu',
    'gado_gado':    'Gado-Gado',
    'gudeg':        'Gudeg',
    'ikan_goreng':  'Ikan Goreng',
    'mie_goreng':   'Mie Goreng',
    'nasi_goreng':  'Nasi Goreng',
    'nasi_padang':  'Nasi Padang',
    'pempek':       'Pempek',
    'rawon':        'Rawon',
    'rendang':      'Rendang',
    'sate':         'Sate',
    'soto':         'Soto',
}

CONFIDENCE_THRESHOLD = 0.55
MAX_CONTENT_LENGTH   = 16 * 1024 * 1024   # 16 MB
ALLOWED_EXTENSIONS   = {'png', 'jpg', 'jpeg', 'webp'}
SECRET_KEY           = os.environ.get('SECRET_KEY', 'citrarasa-dev-secret-2025')
FLASK_DEBUG          = os.environ.get('FLASK_DEBUG', 'True') == 'True'
