# LEARNINGS

Every real problem I hit goes here, newest at the top.

## Entries

### Stage 7: Tagging Docker images properly in GitHub Actions

- **Error:** GHCR rejected image names when the GitHub username had uppercase letters (`JAYESH-KANDPAL`).
- **Commands I ran:** Checked the Docker build/push step logs in GitHub Actions.
- **Root cause:** Docker image references must be lowercase, but `${{ github.repository_owner }}` keeps the original casing.
- **Fix:** Lowercase the owner name in the workflow before tagging and pushing the image.

### Stage 5: App failing when Redis is not started yet

- **Error:** Calling `/visits` crashed with a connection error if Redis wasn't running locally during unit tests or standalone runs.
- **Commands I ran:** Checked `quote-api/app.py` and ran tests without a Redis server.
- **Root cause:** The Redis client tried to connect with no error handling.
- **Fix:** Added a `try/except redis.RedisError` on `/visits` to return a `503` JSON message when Redis is unreachable, so `/` and `/health` keep working.

## Template

### Stage N: short title of the problem

- **Error:** paste the exact error or symptom
- **Commands I ran:** what you ran to investigate
- **Root cause:** what was actually wrong
- **Fix:** what you changed
