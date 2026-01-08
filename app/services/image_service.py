import os
import uuid
from pathlib import Path
from fastapi import UploadFile
import aiofiles

class ImageService:
    def __init__(self):
        self.upload_dir = Path("uploads")
        self.upload_dir.mkdir(exist_ok=True)
        
    async def save_image(self, file: UploadFile) -> str:
        """
        Save uploaded image to local filesystem.
        
        Parameters:
        - file: UploadFile object
        
        Returns:
        - image_id: Unique identifier for the saved image
        """
        # Generate unique image ID
        image_id = str(uuid.uuid4())
        
        # Get file extension
        file_extension = os.path.splitext(file.filename)[1]
        
        # Create full file path
        file_path = self.upload_dir / f"{image_id}{file_extension}"
        
        # Save file asynchronously
        async with aiofiles.open(file_path, 'wb') as out_file:
            content = await file.read()
            await out_file.write(content)
        
        return image_id
    
    def get_image_path(self, image_id: str) -> Path:
        """
        Get the full path for an image by ID.
        
        Parameters:
        - image_id: Unique identifier
        
        Returns:
        - Path object for the image file
        
        Raises:
        - FileNotFoundError if image doesn't exist
        """
        # Search for files with this image_id (any extension)
        matching_files = list(self.upload_dir.glob(f"{image_id}.*"))
        
        if not matching_files:
            raise FileNotFoundError(f"No image found with ID: {image_id}")
        
        return matching_files[0]
    
    def image_exists(self, image_id: str) -> bool:
        """Check if an image exists."""
        try:
            self.get_image_path(image_id)
            return True
        except FileNotFoundError:
            return False