from fastapi import HTTPException

MAX_FILE_SIZE = 2 * 1024 * 1024  # 2 MB

def validate_image(image_bytes: bytes) -> None:
    # Check empty image
    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="Gambar tidak boleh kosong."
        )

    # Check file size
    if len(image_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Ukuran gambar maksimal 2 MB."
        )

    # Check JPEG signature
    if not (
        image_bytes.startswith(b"\xff\xd8\xff")
        and image_bytes.endswith(b"\xff\xd9")
    ):
        raise HTTPException(
            status_code=400,
            detail="Format gambar harus JPG atau JPEG."
        )

    return True
