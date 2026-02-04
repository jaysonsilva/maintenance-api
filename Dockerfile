# Usa uma imagem leve do Python
FROM python:3.12-slim

# Define diretório de trabalho
WORKDIR /app

# Copia e instala as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo o código do projeto para o container
COPY . .

# Garante que a pasta de outputs exista para o Mock Service escrever
RUN mkdir -p data/outputs

# Expõe a porta que o FastAPI usa
EXPOSE 8000

# Ajustado para 'main:app' conforme sua nova estrutura de portfólio
CMD ["gunicorn", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "main:app", "--bind", "0.0.0.0:8000"]