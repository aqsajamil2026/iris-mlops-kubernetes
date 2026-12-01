
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --default-timeout=300 --retries=10 -r requirements.txt

COPY app.py .
COPY mlflow.db .

RUN mkdir -p /home/st/k8s-cluster-deployment
COPY mlruns /home/st/k8s-cluster-deployment/mlruns

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
