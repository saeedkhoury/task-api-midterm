# Engineering decisions

Each section: Goal -> Choice -> Reason -> Risk -> Verification -> Best practice.

## Git / Review
- Goal: Keep main always working and make every change reviewed by the other student.
- Choice: Feature and experiment branches, pull requests into main, the partner reviews, and a GitHub ruleset
  ("protect-main", active) that requires 1 approval and the green `build-and-test` check, blocks force pushes
  and blocks deleting main. Nobody is on the bypass list.
- Reason: A second reader catches mistakes and creates accountability; the ruleset makes the rule technical,
  not just a promise, because the author cannot approve their own pull request.
- Risk: "LGTM" reviews, merging while CI is red, history rewritten by force push, and editing files in the GitHub
  web editor, which creates stray branches. This happened once: a browser edit created the branch
  Lozan-Amer-patch-1 and PR #2, which we closed without merging. My approval of PR #3 has no text of its
  own, but before approving I left a concrete question on the PR ("Why is requirements copied before app? What would
  break?"), and after the merge I added a review note (dated after the merge, not backdated).
- Verification: PR #1 (author Saeed, merged by Lozan before the protect-main ruleset existed, so it had no review at merge time; Lozan added a dated post-merge review comment on 2026-12-22),
  PR #3 (author Lozan, approved and merged by Saeed, with a review question before the approval and a review note after the merge), PR #6 (author Saeed, approved
  and merged by Lozan, review text recorded). Review texts and "merged by" are visible on each PR (E1).
- Best practice: Small pull requests with a description of what and why; review the diff, run the change locally,
  and leave a concrete comment on a specific line or behaviour.

## Testing
- Goal: Prove the API behaves as documented in docs/API_SPEC.md.
- Choice: pytest with the existing client fixture (isolated SQLite). 13 tests: 2 smoke tests and 11 new tests in
  tests/test_tasks_api.py covering creating a task (status starts as todo), title limits (120 accepted, 121 and
  empty rejected), list order, status update (done, in_progress, invalid value rejected), delete, and 404 for
  unknown ids.
- Reason: Tests derived from the specification, not from the code, so they fail when behaviour changes.
  Isolated tests are fast and repeatable.
- Risk: Tests that only copy the implementation; behaviour the spec does not define is not asserted.
- Verification: `python -m pytest -v` gives 13 passed locally and in CI. Experiment F1 (PR #4) changed the default
  status and the test suite failed, then passed again after the revert (E2, E3, E4).
- Best practice: One behaviour per test, clear names, tests derived from the specification.

## CI (GitHub Actions)
- Goal: Run the same checks automatically on every pull request and every push to main.
- Choice: One workflow `CI` with one job `build-and-test`: checkout, setup-python 3.12 with pip cache,
  install requirements-dev.txt, `ruff check`, `pytest`, and (added in PR #3) a Docker build smoke check.
- Reason: The workflow uses the same commands as local development, so "works on my machine" differences show up early.
  The required `build-and-test` check blocks a merge when it is red.
- Risk: CI only builds the image and never runs the container, so a wrong CMD is not caught (F3).
- Verification: Green run for PR #1 (https://github.com/saeedkhoury/task-api-midterm/actions/runs/51064615558);
  intentional red and fixed runs: F1 red .../runs/51081740958, green .../runs/51082214191;
  F2 red .../runs/51083963738, green .../runs/51084479774 (E3, E4).
- Best practice: Keep the workflow small, fail fast, never merge red.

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
- Choice: Official postgres:16 image, credentials from environment variables, pg_isready healthcheck over TCP (-h 127.0.0.1), so it passes only when the final server accepts network connections, not during the first-start initialisation.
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
