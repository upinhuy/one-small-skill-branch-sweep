# Branch Sweep

One small skill for a coding CLI agent (Claude Code, Codex, Gemini CLI,
Grok Build). It deletes local branches that are already merged into the
default branch, and nothing else.

## When to run it

After merging pull requests, or once a week: `branch-sweep`.

## Steps

1. `git fetch --prune` to drop remote-tracking branches that are gone.
2. Find the default branch: `git symbolic-ref refs/remotes/origin/HEAD`
   (fall back to `main`, then `master`).
3. List merged branches: `git branch --merged <default>`.
4. Remove from the list: the current branch, the default branch, and any
   branch named in `.git/protected-branches` (one name per line, if the
   file exists).
5. Show the remaining list and delete each with `git branch -d <name>` —
   the safe delete, which refuses any branch that is not fully merged.
6. Report one line: `N merged branches removed, M kept, 0 lost.`

## Rules

- Never use `git branch -D`. A branch that is not fully merged stays.
- Never delete the current branch or the default branch.
- Never touch a remote branch. Local branches only.
- If the list is empty, say `0 merged branches removed, 0 lost.` and stop.
