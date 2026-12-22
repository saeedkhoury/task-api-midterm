# AI usage log

## Tools
- Claude (AI assistant), used by Lozan.
- A generated step-by-step follow-along guide for the assignment.

## What AI helped with (Lozan)
- Explaining the guide, commands and error messages.
- Drafting the review comments on PR #4 and PR #6 and the reply on PR #5.
- Drafting the Dockerfile, Compose, PostgreSQL and Volume sections of docs/ENGINEERING_DECISIONS.md.
- Drafting evidence/MIDTERM_EVIDENCE.md and naming and cropping screenshots.
- Drafting README.md and this log.

## What Lozan verified herself
- Ran the F2 and F4 experiments and saw each one fail and then work again.
- Ran docker compose up, created a task, ran down and up, and saw the task was still there.
- Ran pytest (13 passed), ruff (clean), docker build and GET /health (200).

## Errors found in AI drafts
- The drafted evidence file listed PR #2 as the Dockerfile PR. PR #2 was closed without merging; the correct one is PR #3. Fixed after checking on GitHub.
- The guide expected [Errno -2] for F4; the real error was [Errno -5]. The real one is recorded.

## Saeed
- TODO (Saeed): tools used, what they helped with, and what was verified.
