from uuid import uuid4
from datetime import datetime, timezone

from app.config import supabase, SUPABASE_BUCKET_NAME

def upload_image(image_bytes: bytes) -> dict:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{uuid4().hex[:8]}.jpg"
    file_path = f"oranges/{filename}"

    supabase.storage.from_(SUPABASE_BUCKET_NAME).upload(
        path=file_path,
        file=image_bytes,
        file_options={
            "content-type": "image/jpeg",
            "upsert": "false"
        }
    )

    image_url = supabase.storage.from_(
        SUPABASE_BUCKET_NAME
    ).get_public_url(file_path)

    return {
        "filename": filename,
        "path": file_path,
        "bucket": SUPABASE_BUCKET_NAME,
        "image_url": image_url,
        "size": len(image_bytes),
        "format": "JPEG"
    }