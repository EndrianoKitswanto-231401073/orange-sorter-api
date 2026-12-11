from uuid import uuid4
from datetime import datetime
from fastapi import FastAPI, Request, HTTPException, Header

from app.utils.validators import validate_image
from app.config import supabase, SUPABASE_BUCKET_NAME
from app.services.storage import upload_image

app = FastAPI(
    title="Orange Sorter API",
    description="API untuk tugas sortir jeruk",
    version="1.0.0"
)

MAX_FILE_SIZE = 2 * 1024 * 1024  # 2 MB

@app.get("/")
def root():
    return {
        "success": True,
        "message": "Orange sorter API is running"
    }

@app.post("/api/v1/classifications")
async def classify_orange(
    request: Request,
    device_id: str = Header(default="unknown", alias="X-Device-ID"),
):
    try:
        # 1. Receive image
        image_bytes = await request.body()

        # 2. Validate image
        validate_image(image_bytes)

        # 3. Image preprocessing
        # TODO: preprocess_image()

        # 4. Classification
        # TODO: label, confidence = classify_image()

        # 5. Upload original image
        image_data = upload_image(image_bytes)
        image_url = image_data["image_url"]

        # 6. Save classification result
        # TODO: classified_at = save_result()

        # 7. Update Blynk
        # TODO: update_blynk()

        # 8. Return response
        return {
            "success": True,
            "message": "Classification successful",
            "data": {
                "device_id": device_id,
                "image_url": image_url,
                "label": label,
                "confidence": confidence,
                "classified_at": classified_at
            }
        }

    except HTTPException:
        raise

    except Exception as e:
        print(f"Classification error: {e}")

        raise HTTPException(
            status_code=500,
            detail="Terjadi kesalahan saat memproses klasifikasi."
        )
