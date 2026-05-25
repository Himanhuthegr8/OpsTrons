# OpsTronic Faulty Test App

This is a tiny Dockerized test app for checking OpsTronic's GitHub webhook and Docker agent flow.

It is intentionally faulty. Do not use real secrets in this repository.

## What Is Included

- A minimal FastAPI backend.
- A `Dockerfile` for the app.
- A `docker-compose.yml` with:
  - `faulty-app`, labeled with `opstronic.monitor: "true"`.
  - `opstronic-agent`, configured with placeholder OpsTronic values.
- A `/boom` endpoint that raises a clear runtime exception.
- A `/handled-error` endpoint that returns an intentional HTTP 500.

## Run Locally

From this project folder, run:

```bash
docker compose up --build
```

The app will be available at:

```text
http://localhost:8000
```

## Trigger The Intentional Error

Open this URL in your browser:

```text
http://localhost:8000/boom
```

Or use curl:

```bash
curl http://localhost:8000/boom
```

The app will log useful error messages and FastAPI will return a `500 Internal Server Error`.

You can also trigger a handled 500 response:

```bash
curl http://localhost:8000/handled-error
```

## Configure The OpsTronic Agent

Before using this for a real test, edit `docker-compose.yml` and replace:

```yaml
OPSTRONIC_API_KEY: "PASTE_MY_OPSTRONIC_API_KEY_HERE"
```

Keep the backend URL as:

```yaml
OPSTRONIC_BACKEND_URL: "https://opstronic.onrender.com"
```

The agent mounts the Docker socket in read-only mode:

```yaml
/var/run/docker.sock:/var/run/docker.sock:ro
```

This lets the agent inspect Docker containers without putting secrets in the test app.

## Verify The OpsTronic Agent Connected

Start the stack:

```bash
docker compose up --build
```

Then check the agent logs:

```bash
docker compose logs -f opstronic-agent
```

Look for log messages that show the agent started, reached the OpsTronic backend, and discovered the `faulty-app` service with the `opstronic.monitor: "true"` label.

You can also confirm the containers are running:

```bash
docker compose ps
```

## Push A Commit To GitHub

If this folder is not already connected to a GitHub repository, create a new empty repository on GitHub first.

Then run:

```bash
git init
git add .
git commit -m "Add intentionally faulty OpsTronic test app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

After pushing, check that your OpsTronic GitHub webhook receives the push or deployment event. Then run the Docker stack and trigger `/boom` so the agent can report the failing app behavior.

## Notes

- This repository is only for testing.
- The app is supposed to fail when `/boom` is requested.
- The API key in `docker-compose.yml` is a placeholder.
- Do not commit real OpsTronic secrets.
