# Midterm evidence

Screenshots are in evidence/screenshots/.

| Evidence | Link / screenshot | Date | Student | What does it prove? |
|---|---|---|---|---|
| E1 PR + review | PR #1, #3, #4, #5, #6; screenshots E1_* | 2026-12-22 | both | Changes go through pull requests and partner review |
| E2 Local tests | screenshots/E2_pytest_ruff.png | 2026-12-22 | Lozan | 13 tests pass and ruff is clean |
| E3 Failed CI | F1 and F2 red runs (below) | 2026-12-22 | both | CI catches a behaviour bug and a broken Docker build |
| E4 Fixed green CI | F1 and F2 green runs (below) | 2026-12-22 | both | Each failure was fixed and verified |
| E5 Docker build + health | screenshots/E5_docker.png | 2026-12-22 | Lozan | The image builds and /health returns 200 |
| E6 Compose API + PostgreSQL | screenshots/E6_compose_ok.png | 2026-12-22 | Lozan | API and database run together and data is read back |

## Division of responsibility
| Student | Branch / PR | Main contribution | Partner's component I can explain |
|---|---|---|---|
| Saeed | feature/api-tests-and-ci (#1), feature/compose-postgres (#6), F1, F3 | Tests, CI, Compose | Dockerfile |
| Lozan | feature/dockerfile (#3), docs/final-documentation, F2, F4 | Dockerfile, documentation | Compose |

## Detailed entries

### E1 - Pull requests and review (2026-12-22, both)
- PR #1 tests and CI: https://github.com/saeedkhoury/task-api-midterm/pull/1
- PR #3 Dockerfile, reviewed and merged by Saeed: https://github.com/saeedkhoury/task-api-midterm/pull/3
- PR #6 Compose, reviewed and merged by Lozan: https://github.com/saeedkhoury/task-api-midterm/pull/6
- Experiment PRs #4 and #5 were closed without merging.

### E2 - Local tests and lint (2026-12-22, Lozan)
- Commands: python -m pytest -v ; python -m ruff check .
- Result: 13 passed, 1 deprecation warning; All checks passed.

### E3/E4 - F1 failing test (2026-12-22, Saeed)
- Break: commit 7fdf91d changed the default task status to done.
- Red run: https://github.com/saeedkhoury/task-api-midterm/actions/runs/51081740958/job/157728369943
- Result: test_create_task_starts_as_todo failed (assert 'done' == 'todo'), 1 failed, 12 passed.
- Root cause: the default status no longer matched the specification.
- Fix: revert commit fb71c0f.
- Verification: https://github.com/saeedkhoury/task-api-midterm/actions/runs/51082214191/job/157730041308

### E3/E4 - F2 Docker build fails (2026-12-22, Lozan)
- Break: commit 6624551 ran pip install before COPY requirements.txt.
- Red run: https://github.com/saeedkhoury/task-api-midterm/actions/runs/51083963738
- Result: Could not open requirements file: [Errno 2] No such file or directory: 'requirements.txt'
- Root cause: a RUN step only sees files that were already copied into the image.
- Fix: revert commit 8e1d6fc.
- Verification: https://github.com/saeedkhoury/task-api-midterm/actions/runs/51084479774

### F3 - Container fails at run time, local only (2026-12-22, Saeed)
- Commands: docker build -t task-api:f3 . ; docker run -d --name f3 -p 8000:8000 task-api:f3
- Result: container Exited (3); Could not import module "app.mainx".
- Root cause: wrong module name in the Dockerfile CMD. The build still succeeded.
- Fix: git checkout -- Dockerfile
- Verification: rebuilt and ran; GET /health returned 200.

### E5 - Docker build and health (2026-12-22, Lozan)
- Commands: docker build -t task-api:local . ; docker run -d --name task-api -p 8000:8000 task-api:local ; curl /health
- Result: HTTP 200.

### E6 - Compose with PostgreSQL, and F4 (2026-12-22, Lozan)
- Commands: docker compose up -d --build ; docker compose ps ; GET /tasks
- Result: db healthy, api Up, tasks "Lozan review" and "After F4 fix" returned.
- F4 break (local only): DATABASE_URL host changed from db to dbx.
- F4 result: api Exited (3), db healthy; failed to resolve host 'dbx': [Errno -5] No address associated with hostname
- Root cause: services are reached by their service name, and dbx does not exist.
- Fix: git checkout -- compose.yaml ; docker compose up -d --build
- Verification: POST /tasks and GET /tasks work again. The volume was not deleted.

### Saeed's screenshots (2026-12-22, Saeed)
- E1_PR3_review.png: PR #3 with my review question, my approval, the merge, and my post-merge note.
- E2_pytest_ruff_saeed.png: 13 passed and ruff clean on my machine.
- E5_F3_exited3.png: F3, container Exited (3) and the log "Could not import module".
- E5_F3_fixed_200.png: F3 fixed, /health returns 200.
- E6_compose_persist_saeed.png: Compose on my machine, the task is still there after down and up.
- E_branch_protection.png: ruleset protect-main (1 approval, build-and-test required, no force push, empty bypass list).

### Saeed's screenshots (2026-12-22, Saeed)
- E1_PR3_review.png: PR #3 with my review question, my approval, the merge, and my post-merge note.
- E2_pytest_ruff_saeed.png: 13 passed and ruff clean on my machine.
- E5_F3_exited3.png: F3, container Exited (3) and the log "Could not import module".
- E5_F3_fixed_200.png: F3 fixed, /health returns 200.
- E6_compose_persist_saeed.png: Compose on my machine, the task is still there after down and up.
- E_branch_protection.png: ruleset protect-main (1 approval, build-and-test required, no force push, empty bypass list).
