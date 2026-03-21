# 1. Define a imagem base (Python)
FROM python:3.11-slim

# 2. Define variáveis de ambiente para o Python não criar arquivos .pyc e rodar sem buffer
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# 3. Define a pasta de trabalho dentro do container
WORKDIR /app_projeto

# 4. Instala dependências do sistema (necessárias para o banco de dados e bibliotecas)
RUN apt-get update && apt-get install -y \
    python3-dev \
    build-essential \
    libpq-dev \
    gcc \
    --no-install-recommends && \
    rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip setuptools wheel
# 5. Copia o arquivo de requisitos e instala as bibliotecas do Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copia todo o restante do seu projeto para dentro do container
COPY . .

# 7. Informa qual porta o container vai usar (o padrão do Django é 8000)
EXPOSE 8000

# 8. Comando para rodar o servidor (pode ser o runserver ou o Gunicorn)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]