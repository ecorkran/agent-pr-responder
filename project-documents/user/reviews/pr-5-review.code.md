---
docType: review
layer: project
reviewType: code
pr:
  host: github.com
  owner: ecorkran
  repository: agent-pr-responder
  number: 5
  url: https://github.com/ecorkran/agent-pr-responder/pull/5
targetKind: pr
rulesSource: project
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: https://github.com/ecorkran/agent-pr-responder/pull/5
aiModel: sonnet-high-behavior
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261231
dateUpdated: 20261231
reviewedSha: 3140b02c575009aa75625b2dc5c15f286d86ab2a
injected: []
filesRead:
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/round/run_round.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/round/review_request.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/watch/watcher.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/host/gh_runner.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/host/gh_calls.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/round/answer_in_worktree.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/round/write_round.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/config/repository_config.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/docs/work-config.example.toml"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src/agent_pr_responder/host/credentials.py"
  - "/Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/tests/support/recording_host.py"
searches:
  - "grep run_round\\(|pushes_bring_review|needs_rules_read|decide_review_request|request_review\\(|COPILOT_REVIEWER|HostPort|HostError in /Users/manta/.config/squadron/worktrees/github.com-ecorkran-agent-pr-responder-5-9a2f6885/src"
  - "list_files src/agent_pr_responder/host/**/*.py in ."
  - "grep 2\\.88|gh version|gh --version|request_review_from|copilot in ."
  - "grep GH_VERSION|gh_\\d|gh version|cli/cli/releases in ."
turns: 16
promptTokens: 177538
cachedTokens: 120041
cacheWriteTokens: 57489
completionTokens: 6301
durationSeconds: 40.5
costUsd: 0.305753
squadronVersion: 0.26.17
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "The suggested fix breaks the config when `request_review = true`"
    location: "src/agent_pr_responder/host/gh_version.py:32-42"
  - id: F002
    severity: note
    category: documentation-drift
    summary: "The `run_round` docstring doesn't list the new failure"
    location: "src/agent_pr_responder/round/run_round.py:69-75"
  - id: F003
    severity: pass
    category: error-handling-observability
    summary: "The check runs before the round is recorded"
    location: "src/agent_pr_responder/round/run_round.py:125-128"
---

# Review: code — PR #5

**Verdict:** CONCERNS
**Model:** sonnet-high-behavior

## Recipe

Recipe `sonnet-high-behavior`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review sonnet-high | review | sonnet-high | claude-sonnet-5-6 | ok | 3 findings | $0.3058 |

## Findings

### [CONCERN] The suggested fix breaks the config when `request_review = true`

Both errors tell the operator to "remove `request_review_from` from the repository's section". This also applies to sections with `request_review = true`, because `may_request_copilot` is true for them (`tests/test_review_request.py:147` covers this). Removing only that key there fails config validation with `request_review = true needs request_review_from` (`src/agent_pr_responder/config/repository_config.py:76-77`). The operator then has a second error to fix.

Suggest telling them to set `request_review = false` instead. That makes `may_request_copilot` false in every case and always loads.

The same remedy text is written twice, at `gh_version.py:34-35` and `gh_version.py:40-41`. Define it once so the wording only needs changing in one place. The `"request_review_from" in message` assertions at `tests/test_gh_version.py:45` and `:54` would need updating to match.

Reviewer: sonnet-high

### [NOTE] The `run_round` docstring doesn't list the new failure

The `Raises, with nothing recorded` list covers "the host and command errors of the reads". It doesn't mention the `HostError` from `check_can_request_copilot`, which also leaves nothing recorded and can be raised in a dry run.

Reviewer: sonnet-high

### [PASS] The check runs before the round is recorded

- **Ordering:** the check comes before both `_preview` and `answer_in_worktree`, so an old `gh` can't become a hand-off. The earlier paths that do write (crashed round, unreadable finding, nothing to answer) all return without requesting a review.
- **Watcher:** `Watcher._attend` (`src/agent_pr_responder/watch/watcher.py:125-129`) catches and logs the `HostError`. Since nothing is recorded, the round is tried again on a later poll, and the error is logged each time until `gh` or the config is fixed.
- **Tests:** they cover the version boundary (2.87.9 and 2.88.0), unreadable output, a non-zero exit, real and dry runs, and a reviewer other than Copilot.
- **Version pin:** the `Dockerfile` pins `gh` 2.102.0, which meets the minimum.

The refusal where a branch rule already has Copilot review every push is the known limit stated in the PR, so I haven't raised it as a finding.

Reviewer: sonnet-high

### Run Digest

- Response length: 2556 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 16
- Tokens — prompt / cached / cache write / completion / reasoning: 177538 / 120041 / 57489 / 6301 / not computed
- Duration: 40.5 s
- Cost: $0.31
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
