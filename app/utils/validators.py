from fastapi import UploadFile
import magic
import os

# Maximum file size: 5MB
MAX_FILE_SIZE = 5 * 1024 * 1024

# Allowed MIME types
ALLOWED_MIME_TYPES = ["image/jpeg", "image/png"]
ALLOWED_EXTENSIONS = [".jpg", ".jpeg", ".png"]

async def validate_image(file: UploadFile) -> None:
    """
    Validate uploaded image file.
    
    Checks:
    - File extension
    - File size
    - Actual MIME type (not just extension)
    
    Parameters:
    - file: UploadFile object
    
    Raises:
    - ValueError: If validation fails
    """
    # Check if file has a filename
    if not file.filename:
        raise ValueError("No filename provided")
    
    # Check file extension
    file_extension = os.path.splitext(file.filename)[1].lower()
    if file_extension not in ALLOWED_EXTENSIONS:
        raise ValueError(
            f"Invalid file type. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    # Read file content
    content = await file.read()
    file_size = len(content)
    
    # Check file size
    if file_size == 0:
        raise ValueError("File is empty")
    
    if file_size > MAX_FILE_SIZE:
        raise ValueError(
            f"File too large. Maximum size is {MAX_FILE_SIZE / (1024 * 1024)}MB"
        )
    
    # Verify actual MIME type using python-magic
    try:
        mime = magic.from_buffer(content, mime=True)
        if mime not in ALLOWED_MIME_TYPES:
            raise ValueError(
                f"Invalid file content. File appears to be {mime}, but only JPEG and PNG images are allowed"
            )
    except Exception as e:
        # Fallback: If python-magic fails, use basic content check
        if content[:2] not in [b'\xff\xd8', b'\x89P']:  # JPEG and PNG magic numbers
            raise ValueError("File does not appear to be a valid image")
    
    # Reset file pointer for later reading
    await file.seek(0)