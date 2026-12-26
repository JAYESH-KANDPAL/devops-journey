# Stage 4: Docker

## Mini project: containerize the quote API

The `Dockerfile` and `.dockerignore` are in [../quote-api/](../quote-api/).

- Uses `python:3.12-slim` to keep the image small (under 150 MB)
- Uses a `.dockerignore` to exclude `.venv`, tests, cache files, and `.env`
- Creates and runs as a non-root user (`appuser`)

## Commands

```bash
cd ../quote-api

# Build the image
docker build -t ghcr.io/jayesh-kandpal/quote-api:v1 .

# Check image size
docker images ghcr.io/jayesh-kandpal/quote-api:v1

# Run the container
docker run -d --name quote-api -p 8080:8080 ghcr.io/jayesh-kandpal/quote-api:v1

# Verify it does not run as root
docker exec quote-api whoami

# Test endpoints
curl http://localhost:8080/health
curl http://localhost:8080/

# Push to GHCR (after logging in with a PAT that has write:packages)
docker push ghcr.io/jayesh-kandpal/quote-api:v1
```

## Done when

- [ ] `docker run -p 8080:8080 ghcr.io/jayesh-kandpal/quote-api:v1` works on another laptop
- [ ] `docker images` shows it under 150 MB
- [ ] `docker exec quote-api whoami` prints `appuser` (not `root`)

## Explain it

- **What is the difference between an image and a container?**
  An image is a read-only template with the app code and dependencies. A container is a running instance created from that image.
- **What does each line of your Dockerfile do?**
  `FROM` picks the base image, `ENV` sets environment variables, `WORKDIR` sets the working directory inside the image, `COPY` copies files in, `RUN` executes commands during build (installing packages, creating `appuser`), `USER` switches away from root, `EXPOSE` documents the port, and `CMD` defines the default command when the container starts.
- **Why did changing one line of code rebuild fast (or slow)? What would you reorder?**
  Docker caches layers. Copying `requirements.txt` and running `pip install` before copying `app.py` means code-only changes reuse the installed dependencies layer and rebuild fast.
- **What does `-p 8080:8080` actually connect?**
  It maps port `8080` on your host machine to port `8080` inside the container (`host:container`).
