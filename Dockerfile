FROM python:3.11-slim

WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends git curl && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV MIKO_HOST=0.0.0.0
ENV MIKO_PORT=14500
ENV MIKO_STATE_DIR=/data
ENV MIKO_LOCAL_WORKER=0

EXPOSE 14500
VOLUME ["/data"]

CMD ["python3", "-m", "miko", "--host", "0.0.0.0", "--port", "14500", "--no-local-worker"]
