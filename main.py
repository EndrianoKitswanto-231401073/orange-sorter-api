from uuid import uuid4
from datetime import datetime
from fastapi import FastAPI, Request, HTTPException, Header

from app.services.classifier import classify_image
from app.services.blynk import update_blynk
from app.services.database import save_result
from app.services.storage import upload_image
from app.utils.validators import validate_image
from app.utils.image_processing import preprocess_image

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
        image_array = preprocess_image(image_bytes)

        # 4. Classification
        prediction = classify_image(image_array)
        label = prediction["label"]
        confidence = prediction["confidence"]

        # 5. Upload original image
        image_data = upload_image(image_bytes)

        # 6. Save classification result
        response_data = save_result(device_id, image_data["image_url"], label, confidence)
        classified_at = datetime.now().astimezone().isoformat()

        # 7. Update Blynk
        blynk_result = await update_blynk(
            device_id=device_id,
            image_url=image_data["image_url"],
            label=label,
            confidence=confidence,
            classified_at=classified_at
        )

        # 8. Return response
        return {
            "success": True,
            "message": "Classification successful",
            "data": {
                "device_id": response_data["device_id"],
                "image_url": response_data["image_url"],
                "label": response_data["label"],
                "confidence": response_data["confidence"],
                "classified_at": response_data["classified_at"]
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
