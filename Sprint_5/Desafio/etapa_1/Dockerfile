FROM python:3.11-slim

WORKDIR /app

# Primeiro copia apenas requirements para cachear dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Depois copia o resto
COPY . .

CMD ["python", "uploader.py"]