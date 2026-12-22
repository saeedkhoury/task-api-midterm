# Engineering decisions

Each section: Goal -> Choice -> Reason -> Risk -> Verification -> Best practice.

## Dockerfile
- Goal: Build a reproducible image that runs the API.
- Choice: python:3.12-slim; copy requirements.txt, run pip install, then copy the app; uvicorn on 0.0.0.0:8000.
- Reason: Dependencies change rarely, so this order reuses the build cache. 0.0.0.0 makes the API reachable from outside the container.
- Risk: If pip install runs before COPY requirements.txt, the build fails (F2).
- Verification: docker build, docker run and GET /health return 200; the CI Docker build is green.
- Best practice: Small base image, .dockerignore, no secrets in the image.

## Compose
- Goal: Start the API and PostgreSQL together with one command.
- Choice: compose.yaml with services db and api, settings from a local .env, api waits for db with condition: service_healthy.
- Reason: Services on the Compose network find each other by service name, and the whole setup is in one file.
- Risk: A wrong host in DATABASE_URL makes the API exit at startup (F4: dbx instead of db).
- Verification: docker compose ps shows db healthy and api Up; POST and GET /tasks work.
- Best practice: Service names as hosts, healthchecks for dependencies, secrets outside git.

## PostgreSQL
- Goal: Use a real database service instead of the default SQLite file.
- Choice: Official postgres:16 image, credentials from environment variables, pg_isready healthcheck.
- Reason: A separate database service behaves more like production.
- Risk: /health does not check the database, so it can answer ok while the database is unreachable.
- Verification: POST /tasks and then GET /tasks through the API.
- Best practice: Wait for readiness and never hardcode passwords.

## Volume
- Goal: Keep database data after the containers are removed.
- Choice: Named volume pgdata mounted at /var/lib/postgresql/data.
- Reason: Container filesystems are temporary; a named volume is managed by Docker and survives.
- Risk: docker compose down -v deletes the volume and all data.
- Verification: Created a task, ran docker compose down and up again, and the task was still there.
- Best practice: Named volumes for databases, and no -v in a persistence check.
