# Built from the repo root so the content file is available.
FROM python:3.11-slim
WORKDIR /app/python
COPY python/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY python/*.py ./
COPY content /app/content
RUN useradd --create-home app
USER app
CMD ["uvicorn", "hint_service:app", "--host", "0.0.0.0", "--port", "8001"]
