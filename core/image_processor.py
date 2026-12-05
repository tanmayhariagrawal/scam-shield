"""Image validation and preprocessing using Pillow."""

from io import BytesIO
from typing import Tuple
from PIL import Image, UnidentifiedImageError


class ImageValidationError(Exception):
    """Raised when an uploaded image is invalid, corrupt, or exceeds limits."""


def process_uploaded_image(
    file_bytes: bytes,
    max_size_mb: int = 10,
    max_dimension: int = 1600,
) -> Tuple[Image.Image, dict]:
    """Validate, normalize, and resize an uploaded screenshot image."""
    if not file_bytes:
        raise ImageValidationError("Uploaded file is empty.")

    size_mb = len(file_bytes) / (1024 * 1024)
    if size_mb > max_size_mb:
        raise ImageValidationError(
            f"Image size ({size_mb:.1f} MB) exceeds the {max_size_mb} MB limit."
        )

    try:
        with Image.open(BytesIO(file_bytes)) as img:
            img.verify()
        img = Image.open(BytesIO(file_bytes))
        img.load()
    except (UnidentifiedImageError, OSError, SyntaxError) as exc:
        raise ImageValidationError("Invalid or corrupted image file.") from exc

    original_format = img.format or "UNKNOWN"
    original_size = img.size

    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    elif img.mode == "L":
        img = img.convert("RGB")

    if max(img.size) > max_dimension:
        img.thumbnail((max_dimension, max_dimension), Image.Resampling.LANCZOS)

    metadata = {
        "original_format": original_format,
        "original_size": original_size,
        "processed_size": img.size,
        "size_mb": round(size_mb, 2),
    }
    return img, metadata
