
import os
import httpx

from dotenv import load_dotenv

load_dotenv()

BLYNK_AUTH_TOKEN = os.getenv("BLYNK_AUTH_TOKEN")
BLYNK_BASE_URL = os.getenv(
    "BLYNK_BASE_URL",
    "https://sgp1.blynk.cloud"
)


async def update_blynk(
    device_id: str,
    image_url: str,
    label: str = "NOT_CLASSIFIED",
    confidence: float = 0.0,
    classified_at: str = ""
):
    """
    Mengirim informasi hasil pemrosesan gambar ke Blynk.
    V0 = DEVICE_ID
    V1 = IMAGE_URL
    V2 = CLASSIFICATION_LABEL
    V3 = CONFIDENCE
    V4 = CLASSIFIED_AT
    """

    if not BLYNK_AUTH_TOKEN:
        raise ValueError("BLYNK_AUTH_TOKEN belum dikonfigurasi.")

    if label == "ripe_orange":
        label = "Ripe"
    elif label == "rotten_orange":
        label = "Rotten"
    else:
        label = "Unripe"

    payload = {
        "token": BLYNK_AUTH_TOKEN,
        "V0": device_id,
        "V1": image_url,
        "V2": label,
        "V3": confidence,
        "V4": classified_at
    }

    endpoint = f"{BLYNK_BASE_URL}/external/api/batch/update"

    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(
            endpoint,
            params=payload
        )

        response.raise_for_status()

    return {
        "success": True,
        "message": "Data berhasil dikirim ke Blynk."
    }
