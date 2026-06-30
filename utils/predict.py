import os, sys, logging, threading
import numpy as np
from PIL import Image, ImageOps

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config import MODEL_PATH, IMAGE_SIZE, CLASSES, CLASS_DISPLAY, CONFIDENCE_THRESHOLD

logger = logging.getLogger(__name__)

_model      = None
_model_lock = threading.Lock()


def load_model_once():
    global _model
    if _model is not None:
        return _model
    with _model_lock:
        if _model is not None:
            return _model
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model tidak ditemukan: {MODEL_PATH}\n"
                "Latih model terlebih dahulu menggunakan notebook Google Colab."
            )
        try:
            import tensorflow as tf
            logger.info("Memuat model CNN ...")
            _model = tf.keras.models.load_model(MODEL_PATH)
            # warmup — cegah latensi prediksi pertama
            dummy = np.zeros((1, *IMAGE_SIZE, 3), dtype=np.float32)
            _model.predict(dummy, verbose=0)
            logger.info("Model berhasil dimuat.")
        except Exception as e:
            logger.exception("Gagal memuat model")
            raise
    return _model


def preprocess_image(image_path: str) -> np.ndarray:
    img = Image.open(image_path)
    img = ImageOps.exif_transpose(img)        # perbaiki rotasi EXIF
    img = img.convert("RGB")
    img = img.resize(IMAGE_SIZE, Image.LANCZOS)
    arr = np.array(img, dtype=np.float32) / 255.0
    return np.expand_dims(arr, axis=0)        # shape: (1, 224, 224, 3)


def predict_food(image_path: str) -> dict | None:
    try:
        model  = load_model_once()
        tensor = preprocess_image(image_path)
        preds  = model.predict(tensor, verbose=0)[0]   # shape: (num_classes,)

        top_idx        = int(np.argmax(preds))
        top_confidence = float(preds[top_idx])

        if top_confidence < CONFIDENCE_THRESHOLD:
            return None   # gambar tidak dikenali

        top3 = sorted(
            [{"class_name": CLASSES[i], "display": CLASS_DISPLAY.get(CLASSES[i], CLASSES[i]),
              "confidence": float(preds[i]), "confidence_pct": f"{preds[i]*100:.1f}%"}
             for i in range(len(CLASSES))],
            key=lambda x: x["confidence"], reverse=True
        )[:3]

        return {
            "class_name":      CLASSES[top_idx],
            "display":         CLASS_DISPLAY.get(CLASSES[top_idx], CLASSES[top_idx]),
            "confidence":      top_confidence,
            "confidence_pct":  f"{top_confidence*100:.1f}%",
            "top3":            top3,
        }
    except FileNotFoundError:
        raise
    except Exception as e:
        logger.exception("Error saat prediksi")
        return {"error": str(e)}
