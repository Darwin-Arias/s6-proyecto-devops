# Catálogo de documentos – Proyecto DevOps Semana 6

Solución local compuesta por un **frontend** (Nginx) y una **API** (Python Flask) que muestra un catálogo simulado de documentos de una unidad administrativa, con su categoría y el estado del servicio. Se ejecuta con Docker Compose, está versionada en GitHub y tiene un pipeline de GitHub Actions.

Flujo: `Navegador → frontend (Nginx, puerto 8080) → api (Flask, puerto interno 5000)`

## Requisitos
- Git
- Docker Desktop con Docker Compose habilitado (debe estar iniciado)
- Navegador web
- Terminal (PowerShell, CMD o Git Bash)

## Reproducir desde cero
```bash
git clone https://github.com/<tu-usuario>/<nombre-del-repositorio>.git
cd <nombre-del-repositorio>

# 1. Crear tu archivo de variables (valores locales, no se sube a GitHub)
cp .env.example .env          # en PowerShell: Copy-Item .env.example .env

# 2. Validar la configuración
docker compose config

# 3. Construir e iniciar los servicios
docker compose up -d --build

# 4. Ver el estado
docker compose ps
```

## Verificación
| Qué | Cómo | Resultado esperado |
|---|---|---|
| Página web | Abrir http://localhost:8081 | Tabla con el catálogo y "API ok" |
| Estado de la API | http://localhost:8081/health | `{"status":"ok", ...}` |
| Documentos | http://localhost:8080/api/documentos | JSON con los documentos |
| Filtro por categoría | http://localhost:8081/api/documentos?categoria=Políticas | Solo esa categoría |
| API no expuesta | http://localhost:5000 | No responde (solo es accesible dentro de la red de Compose) |

Logs: `docker compose logs` · `docker compose logs -f api`

## Pruebas locales de la API (opcional)
```bash
pip install -r api/requirements-dev.txt
python -m pytest api/tests -v
```

## Detener el entorno
```bash
docker compose down        # detiene y elimina contenedores y red
docker compose down -v     # además elimina el volumen de logs
```

## Estructura
```
frontend/        Página web (src/) y Dockerfile de Nginx
api/             API Flask (src/), pruebas (tests/) y Dockerfile
config/          Configuración de Nginx (nginx.conf)
.github/workflows/ci-pipeline.yml   Pipeline: build, test, validación, escaneo opcional y deploy simulado
docker-compose.yml                  Servicios, red, volumen, variables y dependencias
.env.example     Variables de ejemplo (valores ficticios)
evidencias/      Capturas del funcionamiento local
```

## Seguridad
- Las credenciales van en `.env` (excluido con `.gitignore`); el repositorio solo incluye `.env.example` con valores ficticios.
- La API no se publica al equipo anfitrión; solo se expone el frontend (8080).
- Imágenes con versión específica, API con usuario sin privilegios y `no-new-privileges` en ambos servicios.
- El pipeline incluye un escaneo opcional de vulnerabilidades (Trivy) y un deploy solo simulado.
Prueba de pull request para validar el pipeline.