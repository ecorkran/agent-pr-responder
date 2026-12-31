---
docType: review
layer: project
reviewType: code
slice: one-shared-instance-as-a-github-app
targetKind: slice
rulesSource: project
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md
aiModel: sonnet-high-behavior
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261231
dateUpdated: 20261231
reviewedSha: cf2d4a81ceacd1417473006620f7e429d3fa24fe
reviewedBlob: a5dd9f8b3183e8ddde47fa8b673a72ab142aa9f4
reviewedBlobCurrent: true
injected: []
filesRead:
  - "src/agent_pr_responder/shared_instance.py"
  - "src/agent_pr_responder/workspace/workspace.py"
  - "src/agent_pr_responder/round/round_commands.py"
  - "src/agent_pr_responder/round/run_round.py"
  - "src/agent_pr_responder/round/answer_in_worktree.py"
  - "src/agent_pr_responder/workspace/refresh_clone.py"
  - "src/agent_pr_responder/workspace/worktree.py"
  - "src/agent_pr_responder/worker/child.py"
  - ".venv/lib/python3.12/site-packages/squadron/providers/sdk/provider.py"
  - ".venv/lib/python3.12/site-packages/squadron/providers/sdk/tool_names.py"
  - ".venv/lib/python3.12/site-packages/squadron/providers/sdk/confinement.py"
  - "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
  - "src/agent_pr_responder/round/short_runs.py"
  - "src/agent_pr_responder/end/end_pull_request.py"
  - "src/agent_pr_responder/round/prepare_round.py"
  - "src/agent_pr_responder/worker_user/check_isolation.py"
  - "src/agent_pr_responder/workspace/state_dir.py"
  - "src/agent_pr_responder/watch/attend_shared.py"
  - "src/agent_pr_responder/listing/list_context.py"
  - "src/agent_pr_responder/round/answered_review.py"
  - "src/agent_pr_responder/findings/select.py"
  - "src/agent_pr_responder/watch/decide_watch.py"
  - "src/agent_pr_responder/end/check_loop_ended.py"
  - "src/agent_pr_responder/workspace/file_operations.py"
  - "docs/shared-instance.md"
  - "Dockerfile"
  - "src/agent_pr_responder/round/hand_off_reason.py"
  - "src/agent_pr_responder/config/repository_config.py"
  - "src/agent_pr_responder/config/command.py"
  - "src/agent_pr_responder/workspace/run_lock.py"
searches:
  - "list_files src/agent_pr_responder/**/*.py in ."
  - "grep read_commit_identity|_model_env|with_model_env|check_isolation|def run_lock|clear_jobs in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files **/site-packages/squadron/providers/sdk/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/site-packages/squadron/tools/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/*110* in ."
  - "grep allowed_tools|disallowed|read-only|read only|list mode|only read|cannot change|no shell|exfil|model key|model_env|per job|HOME in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
  - "grep author_is_bot|is_writer|is_owner|takes_part|login_in|author_login in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep clone_snapshot|def capture_clone_snapshot|def compare_clone_snapshots|def end_run|rmtree|def remove_tree|def give_tree|def make_directory in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/workspace"
  - "grep umask|chmod|0o7|0o6 in /Users/manta/source/repos/manta/agent-kit"
  - "grep trust|clone|read|team|repositor.*other|umask in /Users/manta/source/repos/manta/agent-kit/docs/shared-instance.md"
  - "grep GIT_NETWORK_TIMEOUT_SECONDS\\s*=|GH_TIMEOUT_SECONDS\\s*= in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep class WorkspaceError|class HostError|class CommandTimedOutError|class CommandStartError|class .*Error\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/errors.py"
  - "grep def respond|def end\\b|def findings|def report|def watch_command|def report_errors|except  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/cli.py"
  - "grep is_draft|isDraft in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep umask|USER |ENTRYPOINT|XDG_STATE_HOME|state in /Users/manta/source/repos/manta/agent-kit/Dockerfile"
  - "grep docker run|tmpfs|/tmp|--read-only|-v  in /Users/manta/source/repos/manta/agent-kit/docs"
  - "grep owner_record in /Users/manta/source/repos/manta/agent-kit"
  - "grep listing/|ROOM|def hand_off_reason in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/round"
  - "grep def judge|except WorkLimitError|except AgentPrResponderError|answer = self\\._ask|self\\._write\\(started\\) in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/listing/run_list.py"
  - "grep _check_host|removesuffix|enterprise in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/config/app_config.py"
turns: 51
promptTokens: 4783171
cachedTokens: 4422673
cacheWriteTokens: 360468
completionTokens: 29917
durationSeconds: 195.9
costUsd: 2.285042
squadronVersion: 0.26.15
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "The daily limit also holds back rounds that call no model"
    location: "src/agent_pr_responder/watch/attend_shared.py:163"
  - id: F002
    severity: concern
    category: security-hygiene
    summary: "One repository's code can read every other repository's clone"
    location: "src/agent_pr_responder/shared_instance.py:139-149"
  - id: F003
    severity: concern
    category: security-hygiene
    summary: "Files outside the job's home survive into later jobs"
    location: "src/agent_pr_responder/workspace/job_home.py:20-33"
  - id: F004
    severity: concern
    category: correctness
    summary: "A list run that fails before the model is called is never retried"
    location: "src/agent_pr_responder/listing/run_list.py:151-167"
  - id: F005
    severity: concern
    category: correctness
    summary: "`end` ignores that the owner's own instance has begun the pull request"
    location: "src/agent_pr_responder/shared_instance.py:176-195"
  - id: F006
    severity: note
    category: security-hygiene
    summary: "The host check accepts a value that sends the signed key elsewhere"
    location: "src/agent_pr_responder/config/app_config.py:28-37"
  - id: F007
    severity: pass
    category: security-hygiene
    summary: "The list mode's tool restriction holds"
    location: "src/agent_pr_responder/worker/child.py:108-129"
---

# Review: code — slice 110

**Verdict:** CONCERNS
**Model:** sonnet-high-behavior

## Recipe

Recipe `sonnet-high-behavior`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review sonnet-high | review | sonnet-high | claude-sonnet-5-6 | ok | 7 findings | $2.2850 |

## Findings

### [CONCERN] The daily limit also holds back rounds that call no model

`decide_watch` sets `is_job=True` for every due review (`src/agent_pr_responder/watch/decide_watch.py:54-58`), before any thread is read. A due review with no unanswered finding calls no model: `run_round` only records it with `record_nothing_to_answer`.

At the limit, `_attend_fix` still holds that record back. A common case is a clean re-review after a push. The loop then cannot end, so the pull request is not marked ready or merged for up to 24 hours. The design (D9) says only work that calls the model counts as a job.

The list path gets this right, because it gates only `ListStep.JUDGE`. The comment on `WatchDecision.is_job` (`watch_decision.py:14-16`) also overstates what the flag means.

One fix is to apply the limit where the job is counted, at the first model call, and treat a refusal there as "waiting". Add a test with a review that has no findings while the day is full.

Reviewer: sonnet-high

### [CONCERN] One repository's code can read every other repository's clone

All repositories share one state directory. The isolation check requires the worker user to be able to enter it (`workspace/workspace.py:127-134`). Nothing restricts the modes of the bare clones under it, or of `work-starts.json`, and neither the code nor the `Dockerfile` sets a umask. With Docker's usual umask they are world-readable.

So the setup command, the checks, or the `fix` worker's shell running for repository A can read the history of private repository B. Someone with push access to A does not need any access to B.

`docs/shared-instance.md:14` asks for trust only with the model key. The design's risk section says a job can read "that repository's checkout".

Either make the clones directory private and grant only the current job's clone, or state in the docs that everyone who can push to any listed repository can read all of them. A container test should cover whichever you choose.

Reviewer: sonnet-high

### [CONCERN] Files outside the job's home survive into later jobs

Only `HOME` and `TMPDIR` are redirected (`workspace/build_isolated_env.py`). The worker user can still write `/tmp`, `/var/tmp` and `/dev/shm`, and `docs/container.md:199` says so for `/tmp`. Those files last as long as the container, and `clear_jobs` does not remove them.

A job for one pull request, or one repository, can therefore leave a file at a fixed path that a later job's tools trust. `docs/shared-instance.md:153` and design D10 say one pull request's code cannot change how the next job runs. `test_nothing_a_job_leaves_is_there_in_the_next` only checks `HOME` and `mktemp`, which follows `TMPDIR`.

Either remove the worker user's files from the world-writable directories at job start and end, or narrow the claim.

Reviewer: sonnet-high

### [CONCERN] A list run that fails before the model is called is never retried

After the `started` comment is written, every `AgentPrResponderError` becomes the review's permanent `failed` result. This includes errors from `open_worktree`, such as a failed fetch or "the pull request's head moved ... run again" (`workspace/refresh_clone.py:67-71`).

The model was never called and nothing was counted, yet `is_review_due` is now false for that review. The author cannot retry. Only a new review, or an administrator running `respond`, gets a list.

D7 says failures are written into the comment. The design's data flow also says a failed read or write is tried again at the next poll. Treat failures before the first worker call like `WorkLimitError`: put the comment back and leave the review due. Add a test with a failing fetch.

Reviewer: sonnet-high

### [CONCERN] `end` ignores that the owner's own instance has begun the pull request

The watcher and `respond` check `context.owner_record` (`watch/attend_shared.py:140`, `:157`, `:192`). `SharedInstance.end` calls `end_pull_request` directly, and neither it nor `end_pull_request` looks at that field.

This applies when both the app and the owner's instance have a round record on the pull request. The watcher then says it is skipped, but `end` can still write an outcome or merge it. D4 says such a pull request is left alone. Refuse in `end` as `respond` does, and add a test.

Reviewer: sonnet-high

### [NOTE] The host check accepts a value that sends the signed key elsewhere

The check rejects only `/` in front of `.ghe.com`. A value such as `example.org#.ghe.com` or `example.org?.ghe.com` passes. `https://api.{host}/...` then goes to `api.example.org`, with the app's signed token in the header.

The value comes from the administrator's own file, so the risk is small. Matching a single DNS label, such as `[a-z0-9-]+\.ghe\.com`, closes it.

Reviewer: sonnet-high

### [PASS] The list mode's tool restriction holds

`allowed_tools` alone would not limit anything under `bypassPermissions`. I checked the installed Squadron provider (`squadron/providers/sdk/provider.py:110-126`). It also passes `tools` and `strict-mcp-config`, so a `list` call gets only `Read`, `Glob` and `Grep`.

Reviewer: sonnet-high

### Run Digest

- Response length: 5390 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 51
- Tokens — prompt / cached / cache write / completion / reasoning: 4783171 / 4422673 / 360468 / 29917 / not computed
- Duration: 195.9 s
- Cost: $2.29
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution (20261231)

All six findings were valid and are fixed, each with a test that names the case. The review was not run again.

- **F001:** at the limit, the threads of a due round are read, and a round with nothing to answer is recorded.
- **F002:** while a job runs, only its repository's clone can be entered by other users. `work-starts.json` is root's. Two container tests.
- **F003:** what the worker user left in `/tmp`, `/var/tmp`, `/dev/shm` and `/run/lock` is removed before each job, by a child that runs as that user. The guide says what remains: a tool that uses the account's own home instead of `HOME`.
- **F004:** the worktree is made before the comment says `started`, so a failed fetch writes nothing and the review stays due.
- **F005:** `end` refuses a pull request that its owner's own instance has begun.
- **F006:** an enterprise host is one name followed by `.ghe.com`.
