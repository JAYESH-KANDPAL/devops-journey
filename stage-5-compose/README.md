# Stage 5: Docker Compose

## Mini project: visitor counter

`compose.yaml` runs two services:

- `api`: the Flask app from `../quote-api/` with the `/visits` route
- `redis`: `redis:7-alpine` with password auth and a named volume (`redis-data`)

Only the API port (`8080`) is published to the host. Redis stays on the internal Compose network.

## Run it

```bash
cp .env.example .env
# edit .env and pick your own local password
docker compose up --build
```

Test it:

```bash
curl http://localhost:8080/visits
curl http://localhost:8080/visits
```

Stop and start again to confirm the count persists:

```bash
docker compose down
docker compose up
curl http://localhost:8080/visits
```

## Done when

- [ ] One `docker compose up` starts everything
- [ ] The visit count keeps growing across restarts
- [ ] The database port is unreachable from your laptop, but the API still reaches it

## Explain it

- **Why does the API connect to the database by service name and not `localhost`?**
  Inside a container, `localhost` means that container itself. Docker Compose sets up internal DNS so containers can reach each other using the service name (`redis`).
- **What happens to your data with `down`, and with `down -v`? Why?**
  `docker compose down` stops and removes containers and networks, but keeps named volumes (`redis-data`), so data survives. `docker compose down -v` also deletes the volumes, wiping the saved data.
- **Why must `.env` never be pushed to GitHub?**
  It holds secrets like passwords and API keys. Anyone with access to the repo (and git history) would be able to read them.
