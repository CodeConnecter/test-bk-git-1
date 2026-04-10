# test-bk-git-1

> this is a test repo

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI 3.12 |
| Runtime | Python 3.12 |
| Database | postgresql |
| Auth | jwt |
| Container | Docker + Kubernetes |

## Getting Started

```bash
# 1. Clone & enter the project
git clone <repo-url>
cd test-bk-git-1

# 2. Create virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env with your values

# 5. Run the service
uvicorn main:app --reload
```

API docs available at: http://localhost:8000/docs

## Running with Docker

```bash
docker-compose up --build
```

## Running Tests

```bash
pytest tests/ --cov=app -v
```

## Project Structure

```
test-bk-git-1/
├── main.py               # Application entry point
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── app/
│   ├── config.py         # Settings (pydantic-settings)
│   ├── routers/
│   │   └── health.py     # Health check endpoints
│   └── schemas/
│       └── common.py     # Shared Pydantic schemas
├── tests/
│   └── test_health.py
└── k8s/
    └── deployment.yaml   # Kubernetes manifests
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Service health |
| GET | `/health/ready` | Readiness probe |
| GET | `/health/live` | Liveness probe |
| GET | `/docs` | Swagger UI |
| GET | `/redoc` | ReDoc UI |

## Kubernetes Deployment

```bash
kubectl apply -f k8s/deployment.yaml -n development
```
