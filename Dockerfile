FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py autoscaler.py train_model.py ./
USER 10001
CMD ["python","autoscaler.py"]
