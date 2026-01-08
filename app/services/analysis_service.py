import random
from app.services.image_service import ImageService
from PIL import Image
import hashlib

class AnalysisService:
    def __init__(self):
        self.image_service = ImageService()
        self.skin_types = ["Oily", "Dry", "Combination", "Normal", "Sensitive"]
        self.possible_issues = [
            "Hyperpigmentation",
            "Acne",
            "Wrinkles",
            "Dark Spots",
            "Redness",
            "Uneven Tone",
            "Enlarged Pores",
            "Dryness"
        ]
    
    async def analyze(self, image_id: str) -> dict:
        """
        Perform mock analysis on an uploaded image.
        
        This simulates AI analysis by using image characteristics
        to generate consistent, deterministic results.
        
        Parameters:
        - image_id: Unique identifier of the image
        
        Returns:
        - Dictionary containing analysis results
        
        Raises:
        - FileNotFoundError if image doesn't exist
        """
        # Check if image exists
        image_path = self.image_service.get_image_path(image_id)
        
        # Open image to get some basic properties for "analysis"
        img = Image.open(image_path)
        width, height = img.size
        
        # Create a deterministic seed based on image properties
        # This ensures the same image always gets the same analysis
        seed_string = f"{image_id}{width}{height}"
        seed = int(hashlib.md5(seed_string.encode()).hexdigest(), 16) % (10 ** 8)
        random.seed(seed)
        
        # Generate mock analysis results
        skin_type = random.choice(self.skin_types)
        
        # Select 1-3 random issues
        num_issues = random.randint(1, 3)
        issues = random.sample(self.possible_issues, num_issues)
        
        # Generate confidence score between 0.70 and 0.98
        confidence = round(random.uniform(0.70, 0.98), 2)
        
        # Additional mock metrics
        skin_health_score = round(random.uniform(60, 95), 1)
        
        result = {
            "image_id": image_id,
            "skin_type": skin_type,
            "issues": issues,
            "confidence": confidence,
            "skin_health_score": skin_health_score,
            "recommendations": self._generate_recommendations(skin_type, issues),
            "analysis_timestamp": self._get_timestamp()
        }
        
        return result
    
    def _generate_recommendations(self, skin_type: str, issues: list) -> list:
        """Generate mock recommendations based on skin type and issues."""
        recommendations = []
        
        if skin_type == "Oily":
            recommendations.append("Use oil-free moisturizer")
        elif skin_type == "Dry":
            recommendations.append("Apply hydrating serum daily")
        elif skin_type == "Sensitive":
            recommendations.append("Use fragrance-free products")
        
        if "Hyperpigmentation" in issues:
            recommendations.append("Consider vitamin C serum")
        if "Acne" in issues:
            recommendations.append("Use salicylic acid cleanser")
        if "Wrinkles" in issues:
            recommendations.append("Apply retinol at night")
        
        return recommendations[:3]  # Return max 3 recommendations
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.utcnow().isoformat() + "Z"