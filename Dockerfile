FROM python:3.8-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

RUN mkdir -p /app/reports \
    && useradd --create-home appuser \
    && chown -R appuser:appuser /app

USER appuser

CMD ["python", "-m", "src.monitor_red"]
