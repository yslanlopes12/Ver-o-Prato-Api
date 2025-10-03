# app/services/vision_service.py

import os
import requests
from dotenv import load_dotenv
from typing import List, Dict, Any

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Obtém as credenciais do ambiente
CUSTOM_VISION_ENDPOINT = os.getenv("AZURE_VISION_ENDPOINT")
CUSTOM_VISION_KEY = os.getenv("AZURE_VISION_KEY")

def predict_image(image_bytes: bytes) -> List[Dict[str, Any]]:
    """
    Envia um array de bytes de uma imagem para a API do Azure Custom Vision
    e retorna uma lista de predições formatadas.

    Args:
        image_bytes: Os dados da imagem em formato de bytes.

    Raises:
        ValueError: Se as credenciais da Azure não estiverem configuradas no .env.
        requests.exceptions.HTTPError: Se a API da Azure retornar um erro.

    Returns:
        Uma lista de dicionários, cada um contendo a tag e a probabilidade em porcentagem.
    """
    if not CUSTOM_VISION_ENDPOINT or not CUSTOM_VISION_KEY:
        raise ValueError("As variáveis AZURE_VISION_ENDPOINT ou AZURE_VISION_KEY não estão configuradas no arquivo .env")

    # Configura os cabeçalhos da requisição
    headers = {
        "Prediction-Key": CUSTOM_VISION_KEY,
        "Content-Type": "application/octet-stream"
    }

    try:
        # Envia a requisição para o endpoint da Azure
        response = requests.post(CUSTOM_VISION_ENDPOINT, headers=headers, data=image_bytes)
        
        # Lança uma exceção se a resposta for um erro (ex: 400, 401, 500)
        response.raise_for_status()
        
        data = response.json()

        # Formata o resultado para ser mais legível
        results = []
        for prediction in data.get("predictions", []):
            results.append({
                "tag": prediction.get("tagName"),
                "probability_percent": round(prediction.get("probability", 0) * 100, 2)
            })
        
        return results

    except requests.exceptions.RequestException as e:
        # Captura erros de rede ou falhas na chamada da API
        print(f"Erro ao se comunicar com o Custom Vision: {e}")
        # Relança a exceção para que a camada da API possa tratá-la
        raise