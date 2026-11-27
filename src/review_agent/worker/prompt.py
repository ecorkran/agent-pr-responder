"""The worker's instructions and the prompts of a round (design D5)."""

from __future__ import annotations

WORKER_INSTRUCTIONS = (
    "You are working in a git worktree that holds a pull request's branch; your "
    "current directory is that worktree. Each finding in the prompt is a review "
    "comment on the pull request. For each one, decide whether it is correct. "
    "When it is correct, edit the files in this worktree to fix it. When it is "
    "not correct, change nothing for it. When only a person can decide, say so. "
    "Do not run `git commit`, `git push` or `git checkout`, do not create "
    "branches, and do not change anything outside this directory. When you have "
    "finished, end your final message with the one JSON document the prompt "
    "describes, using exactly the thread ids the prompt lists."
)
