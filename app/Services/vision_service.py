# app/services/vision_service.py
import os
import requests
from dotenv import load_dotenv

# Carrega variáveis do .env
load_dotenv()

CUSTOM_VISION_ENDPOINT = os.getenv("AZURE_VISION_ENDPOINT")
CUSTOM_VISION_KEY = os.getenv("AZURE_VISION_KEY")

def predict_image(image_bytes: bytes):
    """
    Envia a imagem para o Custom Vision e retorna as predições em porcentagem.
    """
    if not CUSTOM_VISION_ENDPOINT or not CUSTOM_VISION_KEY:
        raise ValueError("Azure Custom Vision endpoint ou key não configurados no .env")

    headers = {
        "Prediction-Key": CUSTOM_VISION_KEY,
        "Content-Type": "application/octet-stream"
    }

    response = requests.post(CUSTOM_VISION_ENDPOINT, headers=headers, data=image_bytes)

    # DEBUG: caso algo dê errado
    print("Status:", response.status_code)
    print("Body:", response.text)

    response.raise_for_status()
    data = response.json()

    results = []
    for prediction in data.get("predictions", []):
        results.append({
            "tag": prediction["tagName"],
            "probability_percent": round(prediction["probability"] * 100, 2)
        })

    return results
