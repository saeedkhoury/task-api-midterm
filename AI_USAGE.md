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
Tools:
- Claude Code (AI assistant), used by Saeed in the terminal.
- A generated step-by-step follow-along guide (HTML page) for the assignment. A second AI model (Codex) reviewed that page.

What AI helped with (Saeed):
- Explaining the steps, commands and error messages (git, gh, Docker, Compose).
- Drafting my sections of docs/ENGINEERING_DECISIONS.md and my evidence entries.
- Drafting pull request descriptions and review comments. Two comments were posted to GitHub by the assistant from my account, at my request, after I saw the draft: the F2 review comment on PR #5 and the post-merge review note on PR #3 (posted after the merge and dated that way).
- This documentation-fix pull request and its audit were prepared with Claude Code and checked by a second AI model (Codex). The assistant created the branch and opened the pull request from my account at my request. Lozan reviews and merges it; I do not.

What Saeed verified himself:
- Ran pytest (13 passed) and ruff (clean).
- Ran the F1 and F3 experiments and saw each one fail and then work again.
- Ran docker compose up, created a task, ran down and up, and saw the task was still there.
- Created the protect-main ruleset in the GitHub settings.

Errors found in AI drafts:
- The step 0.3 collaborator command with permission=pull failed with a 422 error. The guide was fixed.
- The AI first said PR #1 was approved by Lozan. GitHub shows PR #1 had no review text, so the documents say that.
- gh pr edit fails on some gh versions (Projects classic error). We used the GitHub API for PR descriptions instead.
- A PR command without --head made gh ask where to push main. That prompt was cancelled and the commits were moved to the right branch.
