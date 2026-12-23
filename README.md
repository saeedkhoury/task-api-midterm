# task-api-midterm

Task API (FastAPI + SQLAlchemy) with tests, GitHub Actions CI, Docker and Docker Compose with PostgreSQL.
Team: saeedkhoury and Lozan-Amer. DevOps midterm 2.0.

## Prerequisites
- Git, Python 3.12 or newer (CI uses 3.12; also run on 3.14), Docker Desktop (running).
- Windows: Ubuntu on WSL2 with Docker Desktop WSL integration enabled. Run all commands in Ubuntu.

## Get the code
```bash
git clone https://github.com/saeedkhoury/task-api-midterm.git
cd task-api-midterm
```

## Run locally (SQLite)
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs and http://127.0.0.1:8000/health (expect {"status":"ok"}). Stop with Ctrl+C.

Optional seed data, in a second terminal with the venv active: `python -m app.seed`

## Tests and lint
```bash
python -m pytest -v
python -m ruff check .
```

## Docker build and run
```bash
docker ps    # nothing else may use port 8000
docker build -t task-api:local .
docker run -d --name task-api -p 8000:8000 task-api:local
for i in $(seq 1 15); do curl -fs -o /dev/null http://127.0.0.1:8000/health && break; sleep 1; done
curl -fsS -i http://127.0.0.1:8000/health
docker rm -f task-api
```

## Docker Compose with PostgreSQL
```bash
cp .env.example .env    # then edit .env and choose a password (letters and digits)
docker compose up -d --build
for i in $(seq 1 30); do curl -fs -o /dev/null http://127.0.0.1:8000/health && break; sleep 2; done
docker compose ps    # db healthy, api Up
curl -fsS -i -X POST http://127.0.0.1:8000/tasks -H 'Content-Type: application/json' -d '{"title":"Persist me"}'
docker compose down    # do NOT add -v, it deletes the data
docker compose up -d
for i in $(seq 1 30); do curl -fs -o /dev/null http://127.0.0.1:8000/health && break; sleep 2; done
curl -fsS -i http://127.0.0.1:8000/tasks    # the task is still there
docker compose down
```
Never commit `.env`.

## CI
GitHub Actions (`.github/workflows/ci.yml`) runs ruff, pytest and a Docker build on pull requests and on pushes to main.

## Working agreement
Work on branches and open pull requests. The partner reviews and merges. No merge while CI is red and no force push.

## Troubleshooting
- ModuleNotFoundError: activate the venv, install requirements, run from the project root.
- Port 8000 busy: run `docker ps`, then `docker compose down` or `docker rm -f NAME`.
- Container exits: `docker ps -a` and `docker logs NAME`.
- API cannot reach the database in Compose: the host in DATABASE_URL must be `db`, not localhost.
- Data missing after restart: the volume was removed with `docker compose down -v`.

## Replay from a clean clone
```bash
git clone https://github.com/saeedkhoury/task-api-midterm.git "replay-$(date +%s)"
```
Enter the new folder and follow this README only.

## More documentation
docs/API_SPEC.md, docs/ENGINEERING_DECISIONS.md, evidence/MIDTERM_EVIDENCE.md, AI_USAGE.md
