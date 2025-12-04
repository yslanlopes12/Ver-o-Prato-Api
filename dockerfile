# ===== 1. Imagem base =====
FROM python:3.12-slim

# ===== 2. Pasta de trabalho =====
WORKDIR /app

# ===== 3. Instalar dependências do sistema =====
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# ===== 4. Copiar arquivos =====
COPY requirements.txt .

# ===== 5. Instalar dependências Python =====
RUN pip install --no-cache-dir -r requirements.txt

# ===== 6. Copiar o código da API =====
COPY . .

# ===== 7. Expor a porta usada pelo Cloud Run (não obrigatório, mas recomendado) =====
EXPOSE 8080

# ===== 8. Comando para rodar a API =====
CMD uvicorn main:app --host 0.0.0.0 --port 8080
