# Follow-ups

Leftovers from moving the site from `uskudnik/website` to
`uskudnik/uskudnik.github.io` (2026-11-29). None of these block the site.

- [ ] **Delete the old `master` branch** in `uskudnik/uskudnik.github.io`.
  It holds the auto-generated 2014 GitHub page. `main` is now the default
  branch, and Pages deploys from Actions, so nothing uses `master`.
  - Delete it with `git push origin --delete master`.
  - Remove `master` from the `github-pages` environment's deployment
    branch policy (Settings → Environments → github-pages).
- [ ] **Retire `uskudnik/website`.** Pages is still on there, and it serves a
  stale copy at `https://uskudnik.github.io/website/`. Turn off Pages
  (Settings → Pages), then archive the repository.
- [ ] **Enforce HTTPS.** On 2026-11-29 GitHub hadn't issued the certificate
  yet, so `http://` doesn't redirect. Once it has, tick "Enforce HTTPS" in
  Settings → Pages.
- [ ] **Bump the GitHub Actions versions** in `.github/workflows/deploy.yml`.
  `actions/checkout@v4`, `actions/configure-pages@v5`,
  `actions/upload-pages-artifact@v3` and `astral-sh/setup-uv@v5` target
  Node 20, which is deprecated. They still run because GitHub forces them
  onto Node 24.
