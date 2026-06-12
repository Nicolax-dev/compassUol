FROM python:3.10-slim

WORKDIR /app

COPY job.py .
COPY requeriments.txt .

RUN pip install pandas matplotlib

CMD ["python", "job.py"]
