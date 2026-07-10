# CI/CD Hands-On Demo (Python + GitHub Actions)

A tiny Flask calculator API, wired up to a full CI/CD pipeline. Use this to
watch a real pipeline run and to see where each concept lives.

## What's in here

```
cicd-demo/
├── app/
│   ├── calculator.py       # business logic
│   └── main.py              # Flask API wrapping it, with a /health endpoint
├── tests/
│   └── test_calculator.py   # unit tests + an integration test on the API
├── requirements.txt
├── Dockerfile                # how the app gets packaged into a deployable image
└── .github/workflows/ci-cd.yml   # the pipeline itself
```

## The pipeline: four stages

Open `.github/workflows/ci-cd.yml`. It has four jobs that run in order,
each depending on the last (`needs:`):

1. **lint** — runs `ruff check .`. Cheapest, fastest check, so it runs
   first and fails the pipeline early if the code doesn't even meet style
   rules.
2. **test** — runs `pytest` across two Python versions (a build matrix),
   catching version-specific bugs. This is the core of "Continuous
   Integration": every push gets automatically verified.
3. **build** — only runs on pushes to `main` (not on PRs). Packages the
   app into a Docker image and pushes it to GitHub Container Registry
   (`ghcr.io`), tagged with both `latest` and the commit SHA.
4. **deploy** — pulls that image onto a real target. In this demo it's a
   placeholder (`echo` commands) — swap in your actual deploy command
   (SSH, `kubectl`, `flyctl`, etc.). This job uses `environment: production`,
   which lets you require a human approval before it runs (see below).

PRs trigger only stages 1–2 (lint + test) — that's your safety net before
merging. Pushes to `main` run all four stages — that's the "CD" part.

## Try it yourself

1. Create a new empty GitHub repo.
2. Push this folder to it:
   ```
   cd cicd-demo
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/<you>/<repo>.git
   git push -u origin main
   ```
3. Go to the **Actions** tab on GitHub — you'll see the pipeline run
   automatically. Click into it to watch each job (lint → test → build → deploy)
   execute in real time, with logs.
4. Open a PR that changes a test or breaks a lint rule — watch the check
   fail and block the merge button.
5. To require manual approval before deploy: go to **Settings > Environments
   > New environment**, name it `production`, and add yourself as a
   required reviewer. Now the `deploy` job will pause and wait for a
   thumbs-up from you — this is the difference between Continuous
   *Deployment* (fully automatic) and Continuous *Delivery* (human gate).

## Secrets

`GITHUB_TOKEN` used for `ghcr.io` login is provided automatically by
GitHub Actions — no setup needed. If your real deploy target needs an API
key, add it under **Settings > Secrets and variables > Actions**, then
reference it as `${{ secrets.YOUR_SECRET_NAME }}` — never hardcode it in
the YAML.

## Run it locally first

```
pip install -r requirements.txt
pytest -v          # same command CI runs
ruff check .        # same command CI runs
python -m app.main  # starts the API on :8000
```

All 12 tests and the lint check pass as-is — confirmed locally before
you push.
