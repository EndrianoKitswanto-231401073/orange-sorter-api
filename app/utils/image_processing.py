import io
import numpy as np
from PIL import Image
import tensorflow as tf

IMG_SIZE = (224, 224)

def preprocess_image(image_bytes: bytes) -> np.ndarray:
    """
    Decode dan preprocess gambar agar sesuai dengan input MobileNetV2.
    """

    # Decode image
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    
    # Resize image
    image = image.resize(IMG_SIZE)

    # Convert to NumPy array
    img_array = np.array(image, dtype=np.float32)

    # MobileNetV2 preprocessing: skala pixel ke rentang [-1, 1]
    img_array = tf.keras.applications.mobilenet_v2.preprocess_input(
        img_array
    )

    # Add batch dimension: (1, 224, 224, 3)
    img_array = np.expand_dims(img_array, axis=0)

    return img_array
