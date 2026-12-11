from app.config import supabase

TABLE_NAME = "classification_results"

def save_result(
    device_id: str,
    image_url: str,
    label: str,
    confidence: float
) -> dict:
    """Menyimpan hasil klasifikasi dan mengembalikan timestamp."""

    payload = {
        "device_id": device_id,
        "image_url": image_url,
        "label": label,
        "confidence": confidence
    }

    response = (
        supabase
        .table(TABLE_NAME)
        .insert(payload)
        .execute()
    )

    if not response.data:
        raise RuntimeError("Gagal menyimpan hasil klasifikasi.")

    return response.data[0]
