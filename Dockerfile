FROM python:3.12 AS construcao

WORKDIR /app

COPY requirements.txt .
RUN mkdir -p /instalado && pip install --no-cache-dir --prefix=/instalado -r requirements.txt

FROM python:3.12-slim

WORKDIR /app

COPY --from=construcao /instalado /usr/local
COPY api/ /app/api/
COPY src/ /app/src/
COPY scripts/ /app/scripts/
COPY data/amostra/ /app/data/amostra/
ENV PYTHONPATH=/app/src
CMD ["uvicorn", "api.principal:app", "--host", "0.0.0.0", "--port", "8000"]