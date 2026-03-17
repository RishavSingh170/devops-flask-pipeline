# DevOps Flask Starter

![CI](https://github.com/maithilmishra/devops-flask-pipeline/actions/workflows/ci.yml/badge.svg)
![GHCR](https://img.shields.io/badge/GHCR-ready-blue)

A minimal Flask app that demonstrates a complete DevOps flow:
- Health and time endpoints
- Dockerized runtime
- GitHub Actions CI (tests + Docker build + GHCR push)
- Kubernetes manifests
- Optional CD to Kubernetes from GitHub Actions

## Endpoints
- `/` -> running message
- `/health` -> health status
- `/time` -> current server time (UTC)

## Local setup

1) Create venv and install deps

```
python -m venv .venv
. .venv/Scripts/activate
pip install -r requirements.txt
```

2) Run the app

```
python app/main.py
```

3) Test endpoints

```
curl http://localhost:8080/
curl http://localhost:8080/health
curl http://localhost:8080/time
```

## Tests

```
pytest -q
```

## Architecture

1. Developer pushes code to GitHub
2. GitHub Actions installs deps and runs tests
3. Docker image is built and pushed to GHCR
4. Optional CD deploys to Kubernetes using `k8s.yaml`

## Docker

```
docker build -t devops-flask:dev .
docker run -p 8080:8080 devops-flask:dev
```

Or with docker-compose:

```
docker-compose up --build
```

## Container Registry (GHCR)

CI pushes images to GitHub Container Registry:

- `ghcr.io/<owner>/<repo>:latest`
- `ghcr.io/<owner>/<repo>:<git-sha>`

For this repo:
- `ghcr.io/maithilmishra/devops-flask-pipeline:latest`
- `ghcr.io/maithilmishra/devops-flask-pipeline:<git-sha>`

This happens automatically on pushes to the repository (not on PRs).

## Kubernetes

Edit the image name in `k8s.yaml` if you deploy manually, or let CI set it during CD.

```
kubectl apply -f k8s.yaml
kubectl get pods,svc
```

## CD (Optional)

The workflow includes an optional CD job that deploys to Kubernetes **only** if the
`KUBE_CONFIG_DATA` secret is set in GitHub.

### Add the secret

Windows (PowerShell):

```
[Convert]::ToBase64String([IO.File]::ReadAllBytes("$env:USERPROFILE\\.kube\\config"))
```

Linux/macOS:

```
cat ~/.kube/config | base64 -w 0
```

Then add it in GitHub:
- Repo Settings -> Secrets and variables -> Actions -> New repository secret
- Name: `KUBE_CONFIG_DATA`
- Value: base64 output

When `KUBE_CONFIG_DATA` exists, pushes to `main` will deploy automatically.

## CI

GitHub Actions runs on every push/PR:
- Install dependencies
- Run tests
- Build Docker image
- Push image to GHCR (push only)
- Deploy to Kubernetes if `KUBE_CONFIG_DATA` is set
