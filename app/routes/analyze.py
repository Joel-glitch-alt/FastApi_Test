from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.analysis_service import AnalysisService
import logging

router = APIRouter()
logger = logging.getLogger(__name__)
analysis_service = AnalysisService()

class AnalyzeRequest(BaseModel):
    image_id: str

@router.post("/analyze")
async def analyze_image(request: AnalyzeRequest):
    """
    Analyze an uploaded image.
    
    Parameters:
    - image_id: Unique identifier of the uploaded image
    
    Returns:
    - Analysis results including skin type, issues, and confidence score
    """
    try:
        logger.info(f"Received analysis request for image_id: {request.image_id}")
        
        # Perform analysis
        result = await analysis_service.analyze(request.image_id)
        
        logger.info(f"Analysis completed for image_id: {request.image_id}")
        
        return result
        
    except FileNotFoundError as e:
        logger.error(f"Image not found: {str(e)}")
        raise HTTPException(status_code=404, detail=f"Image with ID '{request.image_id}' not found")
    except Exception as e:
        logger.error(f"Unexpected error during analysis: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during image analysis")