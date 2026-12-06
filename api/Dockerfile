# Imagen base ligera de Python
FROM python:3.12-slim

# Evita archivos .pyc y salida con buffer (logs inmediatos)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# curl se usa solo para el healthcheck del contenedor
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# Instalar dependencias primero para aprovechar la caché de capas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código fuente
COPY src/ ./src/

# Ejecutar como usuario sin privilegios
RUN useradd --create-home appuser
USER appuser

# Puerto interno (no se publica al anfitrión)
EXPOSE 5000

# Servidor de producción gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--chdir", "src", "app:app"]
