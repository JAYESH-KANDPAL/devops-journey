# Stage 3: Git and GitHub

## Mini project: club FAQ site with a partner

This one lives in a separate shared repo. A starter `index.html` is included in this folder so you can copy it into the shared repo and work through the PRs and merge conflict with a partner.

1. One person creates the repo with an `index.html` and adds the other as a collaborator
2. Each of you adds 3 questions on your own branch and opens a PR
3. Review each other's PR with at least one comment before merging
4. Edit the same line on two branches, on purpose, and resolve the conflict
5. Publish the page with GitHub Pages

## Done when

- [ ] The FAQ page is live on GitHub Pages
- [ ] History shows 2+ merged PRs and one resolved conflict
- [ ] Every commit message says what changed

## Explain it

- **What is the difference between `git add` and `git commit`?**
  `git add` stages changes so they are selected for the next snapshot. `git commit` saves those staged changes permanently into the local repo history with a message.
- **What exactly happened in your merge conflict, and how did you decide what to keep?**
  A conflict happens when two branches edit the same lines differently, so Git cannot automatically pick one. You open the file, remove the `<<<<<<<`, `=======`, `>>>>>>>` markers, keep the combined or right version, then stage and commit.
- **Why do teams use PRs instead of pushing straight to `main`?**
  PRs let someone else review the diff, run automated checks (tests/linting), and discuss changes before they land on the main branch.

## Links

- Shared repo: _add link after creating with partner_
- Live page: _add GitHub Pages URL_
