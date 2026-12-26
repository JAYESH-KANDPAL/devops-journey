# Stage 7: CI/CD with GitHub Actions

## Mini project: auto-build pipeline

The workflow lives at the root of the repo: [../.github/workflows/ci-cd.yml](../.github/workflows/ci-cd.yml).

What it does:

- On every pull request to `main`: installs dev dependencies and runs `pytest` in `quote-api/`
- On every push to `main`: runs `pytest`, then builds and pushes:
  - `ghcr.io/<owner>/quote-api:<sha>` and `:latest`
  - `ghcr.io/<owner>/portfolio-frontend:<sha>` and `:latest`

## Extra setup on GitHub

1. Go to **Settings -> Branches -> Add branch protection rule** for `main`.
2. Enable **Require a pull request before merging** and **Require status checks to pass before merging**.
3. Select the `test` job as a required check.
4. Test with a PR that breaks a test to confirm the red cross blocks merging.

## Done when

- [ ] A PR with a broken test shows a red cross and cannot be merged
- [ ] Merging to `main` creates a new image in GHCR tagged with the commit ID
- [ ] The main README shows a green pipeline badge

## Explain it

- **What triggers each of your workflows?**
  `on.pull_request` (targeting `main`) triggers tests on PRs. `on.push` (to `main`) runs tests and then the `build-and-push` job.
- **Where does your workflow get permission to push to GHCR?**
  From the built-in `GITHUB_TOKEN` secret, combined with `permissions: packages: write` declared in the workflow job.
- **Why tag images with the commit ID instead of `latest`?**
  `latest` moves every time you push, so it is hard to know what version is running or roll back cleanly. Tagging with `github.sha` ties each image to one exact commit.
