import json
import numpy as np
import tensorflow as tf

from pathlib import Path
from functools import lru_cache

# Lokasi model dan class names
BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = BASE_DIR / "models" / "mobilenetv2_best.keras"
CLASS_NAMES_PATH = BASE_DIR / "models" / "class_names.json"

@lru_cache(maxsize=1)
def load_classifier():
    """Load model dan class names satu kali."""

    model = tf.keras.models.load_model(MODEL_PATH)

    with open(CLASS_NAMES_PATH, "r") as file:
        class_names = json.load(file)

    return model, class_names


def classify_image(image_array: np.ndarray) -> dict:
    """Melakukan klasifikasi gambar jeruk."""

    model, class_names = load_classifier()

    # Prediksi
    predictions = model.predict(image_array, verbose=0)[0]

    predicted_index = int(np.argmax(predictions))
    predicted_class = class_names[str(predicted_index)]
    confidence = float(predictions[predicted_index])

    return {
        "label": predicted_class,
        "confidence": confidence
    }
