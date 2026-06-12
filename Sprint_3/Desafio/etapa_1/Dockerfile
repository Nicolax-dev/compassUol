# Etapa 1 - Dockerfile (et1/Dockerfile)

FROM python:3.10-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia o arquivo etl.py (ou todos os arquivos se preferir)
COPY etl.py .

# Instala as dependências necessárias
RUN pip install pandas

# Executa o script
CMD ["python", "etl.py"]
