from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.image_service import ImageService
from app.utils.validators import validate_image
import logging

router = APIRouter()
logger = logging.getLogger(__name__)
image_service = ImageService()

@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    """
    Upload an image for analysis.
    
    Parameters:
    - file: Image file (JPEG or PNG, max 5MB)
    
    Returns:
    - image_id: Unique identifier for the uploaded image
    """
    try:
        logger.info(f"Received upload request for file: {file.filename}")
        
        # Validate the uploaded file
        await validate_image(file)
        
        # Save the image and get the image_id
        image_id = await image_service.save_image(file)
        
        logger.info(f"Image uploaded successfully with ID: {image_id}")
        
        return {
            "image_id": image_id,
            "filename": file.filename,
            "message": "Image uploaded successfully"
        }
        
    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error during upload: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during image upload")