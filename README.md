🚀 Installation & Setup
Option 1: Local Setup

Clone the repository

git clone https://github.com/Joel-glitch-alt/FastApi_Test.git
cd image-analysis-api

2. Create a virtual environment

python -m venv venv

# On Linux/Mac

source venv/bin/activate

# On Windows

venv\Scripts\activate

3.Install dependencies

pip install -r requirements.txt

4.Run the application

uvicorn main:app --reload --host 0.0.0.0 --port 8000

Access the API

API Base URL: http://localhost:8000

# Docker Setup

# Build the Docker image

docker build -t image-analysis-api .

# Run the container

docker run -p 8000:8000 image-analysis-api

# Access the API

API: http://localhost:8000

# API Endpoints

1. Root Endpoint
   GET /

# Returns API information and available endpoints.

# Response:

{
"message": "Image Analysis API",
"version": "1.0.0",
"endpoints": {
"upload": "POST /upload",
"analyze": "POST /analyze"
}
}

# 2 Upload Image

POST /upload

# Upload an image for analysis.

# Request:

Content-Type: multipart/form-data
Body Parameter: file (image file, JPEG or PNG, max 5MB)

Success Response (200):
{
"image_id": "abc123-def456-ghi789",
"filename": "skin_photo.jpg",
"message": "Image uploaded successfully"
}

# Error Responses:

400 Bad Request - Invalid file type, size, or content

# json

{
"detail": "Invalid file type. Allowed types: .jpg, .jpeg, .png"
}

# 400 Bad Request - File too large

json  
{
"detail": "File too large. Maximum size is 5.0MB"
}

# Using Postman

# Upload:

Method: POST
URL: http://localhost:8000/upload
Body: form-data
Key: file (type: File)
Value: Select your image file

# Analyze:

Method: POST
URL: http://localhost:8000/analyze
Body: raw (JSON)
Content: {"image_id": "paste-id-here"}
