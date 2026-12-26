# Quote API

A small Flask API used from Stage 4 to the final project.

| Route | Returns |
| --- | --- |
| `/` | A random quote as JSON |
| `/health` | `OK` |
| `/visits` | Incremented visitor count from Redis (returns `503` if Redis is down) |

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python app.py
```

Run tests with:

```bash
pytest
```

## Environment variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `PORT` | `8080` | Port Flask listens on |
| `REDIS_HOST` | `localhost` | Redis hostname |
| `REDIS_PORT` | `6379` | Redis port |
| `REDIS_PASSWORD` | empty | Redis password (optional for local dev) |

## Run with Docker

```bash
docker build -t quote-api .
docker run -p 8080:8080 quote-api
```
