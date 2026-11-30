FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
RUN useradd --create-home --uid 10001 appuser
USER appuser
EXPOSE 8000
# Agent is configured entirely through NEW_RELIC_* env vars (no newrelic.ini needed)
CMD ["newrelic-admin", "run-program", "gunicorn", "-b", "0.0.0.0:8000", "-w", "2", "app:app"]
