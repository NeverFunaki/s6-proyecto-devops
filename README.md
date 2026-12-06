# Catálogo de documentos de consulta — DevOps S6

Solución web local para una unidad administrativa: un **frontend** (Nginx) que muestra un catálogo simulado de documentos y el estado del servicio, y una **API** (Python Flask) que entrega los datos. Se ejecuta con Docker Compose, está versionada en GitHub y cuenta con un pipeline de GitHub Actions (build, test, validación de compose y deploy simulado).

## Arquitectura

```
Navegador ──► frontend (Nginx, 8080:80) ──► api (Flask, 5000 interno)
                         red interna "red-catalogo"
```

| Servicio | Tecnología | Puerto | Exposición |
|----------|-----------|--------|------------|
| frontend | nginx:alpine | 8080 → 80 | Publicado en el equipo |
| api | Python Flask + gunicorn | 5000 | Solo red interna (no publicado) |

Endpoints de la API: `GET /health` y `GET /api/documentos` (filtro opcional `?categoria=Normativa`). El navegador los consume a través de Nginx.

## Requisitos

Git, Docker Desktop con Docker Compose, navegador web y una terminal (PowerShell, CMD o Git Bash).

## Instalación y configuración

```bash
git clone https://github.com/NeverFunaki/s6-proyecto-devops.git
cd s6-proyecto-devops
cp .env.example .env        # En PowerShell: Copy-Item .env.example .env
```

Editar `.env` de ser necesario (los valores de `.env.example` son ficticios).

## Ejecución

```bash
docker compose config            # valida la configuración
docker compose up -d --build     # construye y levanta ambos servicios
docker compose ps                # estado y healthchecks (deben aparecer "healthy")
```

Abrir <http://localhost:8080>.

## Pruebas y verificación

```bash
# Pruebas unitarias de la API (requiere Python 3.12+)
pip install -r api/requirements-dev.txt
pytest api/tests -v

# Verificación con la solución en ejecución
curl http://localhost:8080/health
curl http://localhost:8080/api/documentos
docker compose logs api
docker compose logs frontend
```

Comprobar que la API no está expuesta al anfitrión: `curl http://localhost:5000/health` debe fallar.

## Detención ordenada

```bash
docker compose down        # detiene y elimina contenedores y red
docker compose down -v     # además elimina el volumen de logs
```

## Pipeline (GitHub Actions)

Archivo `.github/workflows/ci-pipeline.yml`, activado con `push` y `pull_request` hacia `main`:

1. **build**: `docker compose build`.
2. **test**: pruebas `pytest`, levantamiento de servicios y verificación de `/health` y `/api/documentos`.
3. **validate-compose**: `docker compose config`.
4. **deploy**: simulado; solo imprime el comando que se usaría, sin publicar en servidores externos.

## Seguridad: evitar la publicación de credenciales

- `.env.example` contiene únicamente valores ficticios y sí se versiona.
- `.env` (con valores reales) está excluido mediante `.gitignore` y nunca se sube al repositorio.
- Las variables se inyectan en los contenedores desde `compose.yaml` (`${VARIABLE:-valor}`).
- La API se ejecuta con usuario sin privilegios y no se publica fuera de la red interna.

## Estructura del repositorio

```
s6-proyecto-devops/
├── frontend/ (Dockerfile, nginx.conf, src/)
├── api/ (Dockerfile, requirements*.txt, src/, tests/)
├── config/
├── .github/workflows/ci-pipeline.yml
├── compose.yaml
├── .env.example
├── .gitignore
├── README.md
└── evidencias/   # capturas obtenidas 
```
