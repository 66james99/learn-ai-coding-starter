---
description: Review changes, commit them with a message, then rebase on origin/main
---

Review the project changes before committing:

1. Run `git status` and review the diff with `git diff` (including staged changes, if any).
2. Stage the project changes and commit them with `$ARGUMENTS` as the commit message.
3. After the commit succeeds, run `git pull --rebase origin main`.

If the commit or rebase fails, stop and report the error instead of forcing anything.
