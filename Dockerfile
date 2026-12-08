# python:3.15-slim sigue el último parche de Python 3.15 publicado en Docker Hub
# (la imagen python:3.15.3-slim aún no estaba publicada al 2026-12-08;
# 3.15-slim hoy resuelve a 3.15.2 y pasará a 3.15.3 cuando se publique).
FROM python:3.15-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "-m", "src.pipeline", "--report"]

