# Final project: portfolio with live visitor counter

A simple personal portfolio site with a live visitor counter, built with three services:

- **Frontend (`frontend/`)**: static portfolio page served by Nginx, proxying `/api/` to the backend
- **Backend (`../quote-api/`)**: Flask API serving random quotes, `/health`, and `/visits`
- **Database**: Redis with password auth and persistent storage

## Architecture

```mermaid
flowchart LR
  Browser["Browser / Phone"] -->|"HTTP :80"| Nginx["Nginx Frontend"]
  Nginx -->|"proxy /api/"| API["Quote API (Flask :8080)"]
  API -->|"INCR visits"| Redis[("Redis :6379")]
```

## Run with Docker Compose

```bash
cd final-project
cp .env.example .env
# edit .env and set a local password
docker compose up --build
```

Open `http://localhost` in your browser. The page loads a quote from `/api/` and increments the visitor counter via `/api/visits`.

## Run on kind (Kubernetes)

```bash
kind create cluster

# Build or pull images first
docker build -t ghcr.io/jayesh-kandpal/quote-api:latest ../quote-api
docker build -t ghcr.io/jayesh-kandpal/portfolio-frontend:latest ./frontend
kind load docker-image ghcr.io/jayesh-kandpal/quote-api:latest
kind load docker-image ghcr.io/jayesh-kandpal/portfolio-frontend:latest

kubectl apply -f k8s/
kubectl get pods
kubectl port-forward svc/portfolio-frontend 8080:80
```

Open `http://localhost:8080`. Delete one `quote-api` pod and refresh to confirm the app keeps working:

```bash
kubectl delete pod -l app=quote-api --wait=false
```

## Requirements

- [x] All three parts run together with `docker compose up`
- [x] Kubernetes manifests for `kind` with Deployments and Services (2 replicas for the API)
- [x] GitHub Actions pipeline builds and pushes both images to GHCR on push to `main`
- [ ] Run on a cloud VM and open from your phone
- [x] README with architecture diagram and setup steps
- [ ] `LEARNINGS.md` has at least 10 real problems you solved

## Links

- Live site: _add URL after cloud deploy_
- Demo video: _add link after recording_
