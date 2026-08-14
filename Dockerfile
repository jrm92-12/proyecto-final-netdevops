FROM python:3.8-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY reports/ ./reports/

RUN useradd --create-home appuser

RUN chown -R appuser:appuser /app

USER appuser

CMD ["python", "-m", "src.monitor_red"]