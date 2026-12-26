# DevOps Journey

![CI/CD](https://github.com/JAYESH-KANDPAL/devops-journey/actions/workflows/ci-cd.yml/badge.svg)

My hands-on DevOps learning repo, based on the [myselfkunal/devops-journey](https://github.com/myselfkunal/devops-journey) template. One folder per stage, starting from Linux basics up to Docker, Kubernetes, GitHub Actions, and cloud deployment.

## Stages

| Stage | Folder | What's inside |
| --- | --- | --- |
| 1 | `stage-1-linux` | `health.sh` server health report script with cron setup |
| 2 | `stage-2-networking` | Networking report template and test `index.html` |
| 3 | `stage-3-git` | Starter club FAQ page and Git workflow notes |
| 4 | `stage-4-docker` | Dockerizing `quote-api/` and pushing to GHCR |
| 5 | `stage-5-compose` | `quote-api` + Redis visitor counter with Docker Compose |
| 6 | `stage-6-kubernetes` | Deployment and Service YAML for `kind` |
| 7 | `stage-7-cicd` | GitHub Actions workflow (`.github/workflows/ci-cd.yml`) |
| 8 | `stage-8-cloud` | AWS & Azure VM setup steps, checklist, and notes |
| Final | `final-project` | Portfolio site + Quote/Visitor API + Redis (Compose & Kubernetes) |

## Quick start

To run the quote API locally:

```bash
cd quote-api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python app.py
```

Run the tests:

```bash
cd quote-api
pytest
```

To run the full stack (Nginx portfolio + API + Redis):

```bash
cd final-project
cp .env.example .env
# edit .env and set a local password
docker compose up --build
```

Then open `http://localhost` (or `http://localhost:8080/health` for the API).

## Notes

- Real problems I run into are logged in [LEARNINGS.md](LEARNINGS.md).
- Items that need real local/cloud runs (cron reports, phone tests, AWS/Azure VMs, GitHub Pages partner repo) have placeholders in their stage READMEs ready to fill in.
