# app/routers/vision_router.py
from fastapi import APIRouter, UploadFile, File
from app.Services.vision_service import predict_image

router = APIRouter(prefix="/vision", tags=["Vision"])

@router.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    predictions = predict_image(image_bytes)
    return {"predictions": predictions}
