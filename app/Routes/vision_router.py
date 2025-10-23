# app/routers/vision_router.py

from fastapi import APIRouter, UploadFile, File, HTTPException
from app.Services.vision_service import predict_image 

router = APIRouter(
    prefix="/vision", 
    tags=["Análise de Imagem"]
)

@router.post(
    "/predict",
    summary="Analisa e classifica a imagem de um prato",
    description="Envia uma imagem para o serviço do Azure Custom Vision e retorna as possíveis classificações com suas probabilidades."
)
async def predict(file: UploadFile = File(..., description="Arquivo de imagem a ser classificado.")):
    """
    Endpoint para receber uma imagem, validá-la e passar para o serviço de predição.
    """
    # 1. Validação do Tipo de Arquivo: Garante que o arquivo enviado é uma imagem.
    if not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400, 
            detail=f"Tipo de arquivo inválido: {file.content_type}. Por favor, envie um arquivo de imagem (ex: JPG, PNG)."
        )

    try:
        # 2. Leitura dos Dados da Imagem
        image_bytes = await file.read()
        
        # 3. Chamada ao Serviço: A lógica de negócio fica no serviço.
        predictions = predict_image(image_bytes)
        
        # 4. Retorno de Sucesso
        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "predictions": predictions
        }

    # 5. Tratamento de Erros Específicos
    except ValueError as e:
        # Erro caso as variáveis de ambiente não estejam configuradas no serviço.
        raise HTTPException(status_code=500, detail=f"Erro de configuração do servidor: {e}")
    except Exception as e:
        # Captura outros erros (ex: falha de rede, API da Azure fora do ar).
        # Retorna um código 503 (Serviço Indisponível) que é mais apropriado.
        raise HTTPException(status_code=503, detail=f"O serviço de análise de imagem não está disponível no momento: {e}")