
from fastapi import FastAPI, Request, HTTPException, Header
from app.config import supabase, SUPABASE_BUCKET_NAME
from datetime import datetime
from uuid import uuid4

app = FastAPI(
    title="ESP32-CAM API",
    description="API untuk menerima dan menyimpan gambar dari ESP32-CAM",
    version="1.0.0"
)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@app.get("/")
def root():
    return {
        "success": True,
        "message": "ESP32-CAM API is running"
    }


@app.post("/hasil")
async def upload_hasil(
    request: Request,
    device_id: str = Header(default="unknown", alias="X-Device-ID"),
    captured_at: str = Header(default=None, alias="X-Captured-At")
):
    image_bytes = await request.body()

    if not image_bytes:
        raise HTTPException(status_code=400, detail="Gambar tidak boleh kosong.")

    if len(image_bytes) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="Ukuran gambar maksimal 10 MB.")

    if not (
        image_bytes.startswith(b"\xff\xd8")
        and image_bytes.endswith(b"\xff\xd9")
    ):
        raise HTTPException(status_code=400, detail="File bukan gambar JPEG valid.")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{uuid4().hex[:8]}.jpg"
    file_path = f"uploads/{filename}"

    try:
        supabase.storage.from_(SUPABASE_BUCKET_NAME).upload(
            path=file_path,
            file=image_bytes,
            file_options={
                "content-type": "image/jpeg",
                "upsert": "false"
            }
        )

        return {
            "success": True,
            "message": "Gambar berhasil disimpan.",
            "data": {
                "filename": filename,
                "path": file_path,
                "bucket": SUPABASE_BUCKET_NAME,
                "size": len(image_bytes),
                "format": "JPEG",
                "device_id": device_id,
                "captured_at": captured_at
            }
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Gagal menyimpan gambar ke Supabase Storage."
        )
