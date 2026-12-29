---
docType: review
layer: project
reviewType: code
slice: judge-and-fix-dry
targetKind: slice
rulesSource: project
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/101-slice.judge-and-fix-dry.md
aiModel: haiku-line-pass
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261127
dateUpdated: 20261127
reviewedSha: c9dd0f9aa72f426c2cf9f915067ab259113b07a2
reviewedBlob: 103338b88d88daea4e43370585cc02c183f658b5
reviewedBlobCurrent: true
injected: []
filesRead:
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/round/prepare_round.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/target.py"
  - "src/review_agent/findings/select.py"
  - "src/review_agent/logins.py"
  - "project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "src/review_agent/respond_report.py"
  - "src/review_agent/round/round_commands.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/worker/child.py"
  - "src/review_agent/round/run_command.py"
searches:
  - "grep GH_ENV_OVERRIDES|PullRequest\\(|login_in|unanswered_findings|escape_control_characters in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep D4|D8|HOME|commondir|isolat in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "grep HOME|commondir|isolated|snapshot|D4|D8|credential in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "grep class Verdict|class RoundState|HANDED_TO_PERSON|NEEDS_PERSON|STARTED|FINISHED in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round_record"
  - "grep ^(\\*\\*)?D4|^(\\*\\*)?D8|^.*D4 |^.*D8 |HOME in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "grep D4|commondir|credential-free|HOME in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-arch.review-loop.md"
  - "grep dropped|not valid and was|keeps the earlier|earlier answer in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "grep encoding=\"utf-8\"|TEXT_ENCODING =|def _git|GIT_COMMON_DIR|commondir in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files tests/fixtures/**/* in /Users/manta/source/repos/manta/agent-kit"
turns: 27
promptTokens: 2843268
cachedTokens: 2477597
cacheWriteTokens: 365635
completionTokens: 142164
durationSeconds: 867.2
costUsd: 1.112504
squadronVersion: 0.24.38
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "An invalid mid-round answer's worktree edits stay in the change, but the report says the answer was dropped"
    location: "src/review_agent/round/prepare_round.py:173-183"
  - id: F002
    severity: concern
    category: security-hygiene
    summary: "The clone snapshot misses the worktree's administrative directory, so a worker can redirect the worktree's git calls"
    location: "src/review_agent/workspace/clone_snapshot.py:17"
  - id: F003
    severity: concern
    category: error-handling-observability
    summary: "`_kill_group` silently suppresses `PermissionError`, which the design does not allow"
    location: "src/review_agent/process/subprocess_runner.py:145-151"
  - id: F004
    severity: note
    category: correctness
    summary: "Own-review placeholders are substituted one after another, not in a single pass"
    location: "src/review_agent/round/round_commands.py:56-60"
  - id: F005
    severity: note
    category: correctness
    summary: "Check rows are matched to outcomes by argv, so duplicate checks show the first run on both rows"
    location: "src/review_agent/respond_report.py:127"
  - id: F006
    severity: note
    category: architectural-decay
    summary: "Round numbering and attempt numbers are defined in several places"
    location: "src/review_agent/respond_report.py#_header"
  - id: F007
    severity: note
    category: consistency-rot
    summary: "`write_file` hard-codes the encoding"
    location: "src/review_agent/workspace/file_operations.py:38"
  - id: F008
    severity: note
    category: architectural-decay
    summary: "The round layer imports a generic helper from the worker's prompt module"
    location: "src/review_agent/round/run_command.py#run_round_command"
  - id: F009
    severity: pass
    category: security-hygiene
    summary: "Untrusted text is escaped in the report and at the error boundary"
    location: "src/review_agent/respond_report.py"
  - id: F010
    severity: note
    category: consistency-rot
    summary: "Test name references a build slice instead of the behavior it checks"
    location: "tests/test_config.py#test_slice_100_section_names_every_missing_key"
  - id: F011
    severity: note
    category: architectural-decay
    summary: "Round number is computed in two places"
    location: "src/review_agent/respond_report.py#_would_do"
  - id: F012
    severity: note
    category: consistency-rot
    summary: "Pull-request state is rendered with two different expressions"
    location: "src/review_agent/respond_report.py#_header"
  - id: F013
    severity: note
    category: consistency-rot
    summary: "Page size is hard-coded in test support instead of imported"
    location: "tests/support/dry_round_setup.py#host_calls"
---

# Review: code — slice 101

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 11 findings | $0.6257 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 4 findings | $0.4868 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | architectural-decay | CONCERN | src/review_agent/respond_report.py:142-147 | `_result` duplicates `describe_result` |
| haiku-xhigh | architectural-decay | CONCERN | src/review_agent/worker/child.py\#run_agent | `run_agent` is past the function-length guideline |

## Findings

### [CONCERN] An invalid mid-round answer's worktree edits stay in the change, but the report says the answer was dropped

`_take_new_answer` calls the worker, and if the reply is invalid it appends a note and keeps the earlier answer. Nothing reverts the worktree edits that call made. The note says the answer "was dropped", which doesn't mention that its edits remain. The only later check, `validate_answer` at line 108, is aggregate: a changed tree with at least one `fixed` verdict passes. So a finding the in-use answer records as `rejected` can have its fix in `state.change`, and a reply that says "rejected" would contradict the diff. The slice doc's step 2 decides that an invalid answer is dropped, but it doesn't address its edits. `test_dropped_answer_after_own_review_keeps_the_earlier` uses a dropped call that makes no edit, so this path is untested. Suggested fix: record the tree id before the call; when the answer is dropped and the tree moved, reset to that tree or raise `WorkerError`. Add a test where the dropped call edits a file.

Reviewer: haiku-xhigh

### [CONCERN] The clone snapshot misses the worktree's administrative directory, so a worker can redirect the worktree's git calls

D8 excludes `clone/worktrees/<name>/` because it "is removed with the worktree". That argument covers the directory's lifetime, not what git reads from it during the run. A linked worktree resolves its common directory through `commondir` in that directory. The worker runs bash under `bypassPermissions` as the same OS user (slice 105 moves it later), so it can rewrite `commondir`. After that, every git call in the worktree (`add --all`, `write-tree`, `diff --cached`, `commit-tree`) reads config, filters and objects from another directory. None of the snapshot's inputs change: `config`, `hooks`, `info` and the refs are read from the real clone, and `HEAD` comes from the admin directory. So the per-step and end-of-run comparisons would not fire. I have not executed this. Suggested fix: set `GIT_COMMON_DIR` to the clone path in the environment used for worktree git calls (`Worktree.env`, used by `Worktree._git` and `capture_clone_snapshot`). That overrides the `commondir` file. Alternatively, watch the admin directory's `commondir`.

Reviewer: haiku-xhigh

### [CONCERN] `_kill_group` silently suppresses `PermissionError`, which the design does not allow

D10 (slice doc, around line 305) says only a missing group, `ProcessLookupError`, is expected and ignored. The code also suppresses `PermissionError`, on every path including the timeout path, and logs nothing. The comment attributes EPERM to macOS zombie members; I could not verify that here. The cost is that a group that is still alive but refuses the signal is left running with no log line, after the command has already been reported as timed out or finished. Suggested fix: narrow the suppression to the case the comment describes, and check whether the group is still alive (for example `os.killpg(pid, 0)`) and log at ERROR if it is. Or amend D10 if the EPERM handling is intended.

Reviewer: haiku-xhigh

### [NOTE] Own-review placeholders are substituted one after another, not in a single pass

Each placeholder is replaced with `str.replace` in turn, so text inserted for an earlier placeholder is scanned again for later ones. The owner, repository and host parts are restricted by `target.py`, so a literal `{change}` could only reach the path through the state directory's location. The config validator uses a regex (`PLACEHOLDER_PATTERN`), so validation and substitution use different parsers. A single `re.sub` pass over the same pattern would remove both issues.

Reviewer: haiku-xhigh

### [NOTE] Check rows are matched to outcomes by argv, so duplicate checks show the first run on both rows

`_check_lines` selects a check's runs by comparing `outcome.command` to the configured argv. `checks` accepts duplicates (it only requires `min_length=1`), so two identical rows both show the first copy's results, and the second copy's runs never appear. Matching by position in `run_checks` order, or rejecting duplicate checks at config load, would fix it.

Reviewer: haiku-xhigh

### [NOTE] Round numbering and attempt numbers are defined in several places

`1 + (0 if record is None else len(record.rounds))` appears in `_header` and again in `_would_do`, and `check_round_can_start` counts rounds separately. The attempt numbers are also defined three times: `FIRST_RUN`/`SECOND_RUN` in `respond_report.py`, `FIRST_CHECKS_RUN`/`SECOND_CHECKS_RUN` in `prepare_round.py`, and `SINGLE_RUN` in `round_commands.py`. `respond_report` compares against its own copies (`o.attempt == FIRST_RUN`), which the project rule against scattered comparison values forbids. One `next_round_number` helper and one set of attempt constants would fix both.

Reviewer: haiku-xhigh

### [NOTE] `write_file` hard-codes the encoding

`write_file` passes `encoding="utf-8"` as a literal, while `review_agent.encoding.TEXT_ENCODING` is the project's single definition and every other encode/decode in the diff uses it.

Reviewer: haiku-xhigh

### [NOTE] The round layer imports a generic helper from the worker's prompt module

`run_round_command` imports `cut_output` from `review_agent.worker.prompt`. `cut_output` is a generic truncation helper that happens to live in the worker's prompt module, and the round uses it for command output. Moving it to a neutral module would remove the round's dependency on the worker's prompt module.

Reviewer: haiku-xhigh

### [PASS] Untrusted text is escaped in the report and at the error boundary

Every value the report prints from the host or from command output goes through `escape_control_characters`: the URL, head ref and sha, operator, thread ids, paths, replies, the diff, check and setup commands, problems and notes. Error messages are escaped once at the process boundary in `src/review_agent/cli.py:69`, which covers setup, own-review and worker failures whose messages include command output. The tests cover ESC sequences in replies and diffs.

Reviewer: haiku-xhigh

### [NOTE] Test name references a build slice instead of the behavior it checks

The test asserts that a section missing its required keys names each missing key in the error. The name `slice_100` refers to a planning slice, so it does not say what is being tested. Renaming it to something like `test_missing_required_keys_are_all_named` would make it self-describing.

Reviewer: haiku

### [NOTE] Round number is computed in two places

`_header` and `_would_do` both compute `1 + (0 if record is None else len(record.rounds))`. A single helper, or a field on `DryRound`, would keep the two in step if the numbering rule changes.

Reviewer: haiku

### [NOTE] Pull-request state is rendered with two different expressions

`_header` uses `pull_request.state.lower()`, while `check_round_can_start` uses `pull_request.state.value.lower()`. Both work only if `PullRequestState` is a `StrEnum`, which I could not confirm from the diff. Using `.value` in both places would remove the dependency on that detail.

Reviewer: haiku

### [NOTE] Page size is hard-coded in test support instead of imported

`host_calls` sets `page = 100`, while `tests/test_cli_respond.py` imports `PAGE_SIZE` from `review_agent.host.github`. If the production constant changes, the test fixture will silently diverge. Importing `PAGE_SIZE` here would keep one source of truth.

Reviewer: haiku

### Run Digest

- Response length: 8209 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 27
- Tokens — prompt / cached / cache write / completion / reasoning: 2843268 / 2477597 / 365635 / 142164 / not computed
- Duration: 867.2 s
- Cost: $1.11
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
