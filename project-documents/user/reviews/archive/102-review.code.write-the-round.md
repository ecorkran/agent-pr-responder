---
docType: review
layer: project
reviewType: code
slice: write-the-round
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/102-slice.write-the-round.md
aiModel: haiku-line-pass
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: 652aabd6059343935b039d48db39917fbab428a8
reviewedBlob: e9246c52b003620503d615b701561a9944975d04
reviewedBlobCurrent: true
revision_number: 1
injected: []
filesRead:
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "src/review_agent/round/write_round.py"
  - "src/review_agent/round/answer_in_worktree.py"
  - "project-documents/user/slices/102-slice.write-the-round.md"
  - "src/review_agent/round/prepare_round.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/run_lock_token.py"
  - "CHANGELOG.md"
  - "src/review_agent/cli.py"
  - "src/review_agent/report_actions.py"
  - "src/review_agent/round/review_request.py"
  - "tests/load/test_github_paging_load.py"
  - "src/review_agent/host/github_rules.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/workspace/repository_env.py"
searches:
  - "grep NotBuiltYetError|run_dry_round|DryRound|dry_round\\b|paths\\.lock|before_findings|\\.round_record\\.error|state\\.repository|state\\.pull_request|state\\.operator in /Users/manta/source/repos/manta/agent-kit"
  - "grep PreparedRound\\(|Worktree\\(|RoundRecordLookup\\(|PullRequest\\(|capture_clone_snapshot\\(|end_run\\(|read_change\\(|Change\\( in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep snapshot_commit|remove_file|def remove_tree|def remove_file in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep D9|branch rules|pushes_bring_review|brings a review in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "grep command_timeout_seconds|crashed_round_age_seconds|request_review_from in /Users/manta/source/repos/manta/agent-kit"
  - "grep respond|command_timeout_seconds|Unreleased|^##  in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep ### D6|### D3|### D8|no allowed review|no review|answered review in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "list_files tests/load/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep . in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep NotBuiltYetError|run_dry_round|DryRound|before_findings|paths\\.lock\\b|from review_agent\\.host\\.github import .*(MAX_PAGES|GH_TIMEOUT_SECONDS|build_argv|gh_env|read_pages|read_response) in /Users/manta/source/repos/manta/agent-kit"
turns: 34
promptTokens: 5788097
cachedTokens: 5353484
cacheWriteTokens: 434565
completionTokens: 136325
durationSeconds: 583.5
costUsd: 1.194565
runId: run-20261130-p6-b50d659d
squadronVersion: 0.24.43
findings:
  - id: F001
    severity: concern
    category: consistency-rot
    summary: "Dry run reports completed actions under \"Would do\""
    location: "src/review_agent/report_actions.py:42"
  - id: F002
    severity: concern
    category: type-contract-debt
    summary: "The run-lock token can be forged, and its \"held\" claim is not enforced"
    location: "src/review_agent/workspace/run_lock_token.py:9-13"
  - id: F003
    severity: note
    category: correctness
    summary: "Branch rules are read before the decision can depend on them"
    location: "src/review_agent/round/answer_in_worktree.py:56"
  - id: F004
    severity: note
    category: error-handling-observability
    summary: "A failed branch-head read replaces the push's own error"
    location: "src/review_agent/round/write_round.py:132-135"
  - id: F005
    severity: note
    category: architectural-decay
    summary: "The gh exit-error format is duplicated"
    location: "src/review_agent/host/github_rules.py:53-57"
  - id: F006
    severity: note
    category: architectural-decay
    summary: "The setup and worktree sequence is duplicated"
    location: "src/review_agent/round/run_round.py#_preview"
  - id: F007
    severity: note
    category: architectural-decay
    summary: "Two flags encode one mode, and `write_round` takes eleven arguments"
    location: "src/review_agent/round/run_round.py:70-84"
  - id: F008
    severity: note
    category: test-debt
    summary: "The GraphQL text test asserts exact counts"
    location: "tests/test_github_queries.py#test_both_modules_define_texts"
  - id: F009
    severity: pass
    category: security-hygiene
    summary: "Pushes are never forced, and the host's branch head is checked before recording"
    location: "src/review_agent/workspace/worktree.py:122-145"
  - id: F010
    severity: pass
    category: security-hygiene
    summary: "Git calls name their repository, so a rewritten `.git` or `commondir` is not read"
    location: "src/review_agent/workspace/worktree.py:158-171"
  - id: F011
    severity: pass
    category: error-handling-observability
    summary: "Exception handlers follow the project rule"
    location: "src/review_agent/round/answer_in_worktree.py:77-83"
  - id: F012
    severity: note
    category: other
    summary: "Removal of `NotBuiltYetError` may leave references elsewhere"
    location: "src/review_agent/errors.py"
---

# Review: code — slice 102

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 12 findings | $0.8680 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 2 findings | $0.3265 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | test-debt | CONCERN | tests/load/test_github_paging_load.py:18-36 | No load test for the new network and concurrency paths |
| haiku | test-debt | CONCERN | tests/test_round_helpers.py\#test_commit_message_lists_only_fixed_findings | Test passes lowercase thread keys to `answer()` while findings use uppercase ids |

## Findings

### [CONCERN] Dry run reports completed actions under "Would do"

`_short_run_line` returns past-tense text: "closed round N: handed to a person (crashed)" at line 42, and "wrote the round record: round N, finished, nothing to answer" at line 45. `actions_section` puts these under `Would do` whenever `run.written is None` (lines 27-28), which is every dry run. A dry run closes nothing and writes nothing. The sibling `_would_do` in the same module uses the imperative ("write the round record: round N, started"), so the two dry-run paths disagree.

The design also says the same text prints under `Would do` (slice 102, "Command output"). The design line and the code need to change together. Use an imperative form when `run.written is None`, and update `test_short_runs` in `tests/test_respond_report.py` and `test_nothing_to_answer` in `tests/test_cli_respond.py`.

Reviewer: haiku-xhigh

### [CONCERN] The run-lock token can be forged, and its "held" claim is not enforced

`RunLock` is a plain frozen dataclass holding only a `path`, and it is exported from `review_agent.workspace`. Its docstring says "only `Workspace.run_lock()` hands one out", but nothing enforces that. `Workspace.open_worktree` checks only that `lock.path` matches `lock_path(state_dir)` (`workspace.py:106-110`). It does not check that the lock is held now. Its docstring also admits that a token kept after its block is not detected (`workspace.py:99-101`).

The marker-based clone deletion in `end_run` depends on this guarantee (`end_run.py:38-43`). Make `RunLock` constructible only by `run_lock()`, and clear a `held` flag when the block exits. Have `open_worktree` check that flag.

Reviewer: haiku-xhigh

### [NOTE] Branch rules are read before the decision can depend on them

`read_brings_review` runs before the worktree opens whenever D9 rows 1 to 3 do not decide and the reviewer is `@copilot` (`answer_in_worktree.py:35-37`, `review_request.py:46-52`). Rows 4 and 5 (a verdict needs a person; nothing pushed) are unknown at that point. So a round that would request no review anyway still hands off if the rules read fails. `test_rules_read_failing_is_handed_off` covers this.

The early read matches D9's "read at step 8" wording, so this is a deliberate trade-off. Consider reading the rules just before `decide_review_request` in `write_round`, or record the trade-off in D9.

Reviewer: haiku-xhigh

### [NOTE] A failed branch-head read replaces the push's own error

In `_push`, `read_branch_head` runs after a caught `PushFailedError`. If that read raises `HostError`, it escapes and the push's message (for example, "rejected, non-fast-forward") appears only in the log. The hand-off reason then names the read failure. Chain the push error into the message, or raise the read error `from` the push error.

Reviewer: haiku-xhigh

### [NOTE] The gh exit-error format is duplicated

The non-zero-exit message repeats the format of `gh_calls.exit_error` (`gh_calls.py:73-79`). Reuse `exit_error(result, RULES_READ, READ_CALL)` and append `REMEDY`, so the format lives in one place. The project rules say not to duplicate logic.

Reviewer: haiku-xhigh

### [NOTE] The setup and worktree sequence is duplicated

`_preview` opens the worktree, runs setup, and calls `prepare_round`. That is the same sequence as `answer_in_worktree.py:57-59`. Extract one helper that both call. A change to setup or preparation would otherwise need to land in two places.

Reviewer: haiku-xhigh

### [NOTE] Two flags encode one mode, and `write_round` takes eleven arguments

`run_round` tracks dry-run mode twice: once with `dry_run`, and again with `identity is not None` and `real is None`. A real run always has an identity, so one flag is enough. `write_round` (`write_round.py:47-60`) takes eleven keyword arguments. Several of them, such as `pull_request`, `repository` and `identity`, are already on the `RealRun` and `RoundContext` values that `answer_in_worktree` holds. Pass those instead.

Reviewer: haiku-xhigh

### [NOTE] The GraphQL text test asserts exact counts

The test checks exact counts (`== 7` and `== 4`), so adding one query breaks an unrelated test. `SUFFIXES` is also defined after the `texts` helper that reads it. Assert that each list is non-empty instead, and move `SUFFIXES` above the helper.

Reviewer: haiku-xhigh

### [PASS] Pushes are never forced, and the host's branch head is checked before recording

`push` sends `commit:refs/heads/{branch}` with no `+` and no `--force`, and it checks the exit code. `write_round._push` (`write_round.py:132-135`) then reads the branch head back and refuses unless it equals the commit. The tests named `test_push_to_a_moved_branch_is_rejected` and `test_push_timing_out_after_arriving_goes_on` cover both the rejected push and the timed-out push that did arrive.

Reviewer: haiku-xhigh

### [PASS] Git calls name their repository, so a rewritten `.git` or `commondir` is not read

`Worktree._git` overlays `GIT_DIR`, `GIT_COMMON_DIR`, `GIT_WORK_TREE` and `GIT_INDEX_FILE` from `repository_env.py:30-39`. Git therefore never discovers its repository from a file the worker could write. Before any write, `write_round._check_clone_unchanged` (`write_round.py:106-113`) compares the clone's refs, config and watched files with a baseline taken before the worker ran.

Reviewer: haiku-xhigh

### [PASS] Exception handlers follow the project rule

The broad `except ReviewAgentError` is the documented exception to the re-raise rule (D8). The error is carried in `failure`, and the caller raises it after the report (`cli.py:126-132`). `end_run._attempt` (`end_run.py:51-62`) logs each failure, carries it, and lets the other end steps run. `write_round._answer_threads` re-raises as `HostWriteError` and names the thread.

Reviewer: haiku-xhigh

### [NOTE] Removal of `NotBuiltYetError` may leave references elsewhere

`NotBuiltYetError` is replaced by `PushFailedError`, and the `cli.py` import was updated. Any other module or test that still imports `NotBuiltYetError` would fail at import time. The diff does not show the whole tree, so this is unverified.

Reviewer: haiku

### Run Digest

- Response length: 6919 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 34
- Tokens — prompt / cached / cache write / completion / reasoning: 5788097 / 5353484 / 434565 / 136325 / not computed
- Duration: 583.5 s
- Cost: $1.19
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
