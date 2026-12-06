# Imagen de la API: versión específica y base reducida (buena práctica DevSecOps)
FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ .

# Usuario sin privilegios administrativos (mínimo privilegio)
RUN useradd --create-home --uid 1000 appuser && mkdir -p /app/logs && chown -R appuser /app
USER appuser

EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--access-logfile", "/app/logs/access.log", "app:app"]
