import requests
from app.Core.Config import settings

def identificar_prato(image_url: str):
    headers = {
        "Ocp-Apim-Subscription-Key": settings.AZURE_VISION_KEY,
        "Content-Type": "application/json"
    }
    params = {"visualFeatures": "Description,Tags"}
    body = {"url": image_url}

    response = requests.post(
        f"{settings.AZURE_VISION_ENDPOINT}/vision/v3.2/analyze",
        headers=headers,
        params=params,
        json=body
    )

    if response.status_code == 200:
        return response.json()
    else:
        return {"erro": response.text}
