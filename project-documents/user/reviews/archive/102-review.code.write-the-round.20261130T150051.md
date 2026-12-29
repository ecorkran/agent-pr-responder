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
reviewedSha: ff987bff7f4adb5a39803fd9e5c880933a7b9cd6
reviewedBlob: 24fe434c82c9e0de2a2420eb83ac8cb5ac7eb5bf
reviewedBlobCurrent: true
injected: []
filesRead:
  - "src/review_agent/round/write_round.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/round/prepare_round.py"
  - "src/review_agent/round/answer_in_worktree.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/github_responses/comment_node.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/workspace/run_lock.py"
  - "src/review_agent/workspace/refresh_clone.py"
  - "src/review_agent/workspace/build_git_args.py"
  - "project-documents/user/slices/102-slice.write-the-round.md"
  - "src/review_agent/respond_report.py"
searches:
  - "grep \\block\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent/workspace/workspace.py"
  - "grep command_timeout_seconds|round_limit in /Users/manta/source/repos/manta/agent-kit"
  - "grep crashed_round_age_seconds|request_review_from in /Users/manta/source/repos/manta/agent-kit"
  - "grep command_timeout_seconds in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep \\b(DryRound|run_dry_round|NotBuiltYetError|before_findings|BeforeFindings|read_review_state\\(|MAX_PAGES|_exit_error|from review_agent\\.host\\.github import .*(build_argv|gh_env|read_pages|read_response|MAX_PAGES|GH_TIMEOUT)) in /Users/manta/source/repos/manta/agent-kit"
  - "grep (PullRequest|Change|Worktree|RoundRecordLookup|PreparedRound|CheckRoundCanStart|SubmittedReview|WrittenRound|RoundRun)\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep (run_git_result|run_git|capture_clone_snapshot|end_run|check_round_can_start|run_lock|open_worktree|read_commit_identity|read_admin_dir)\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep (state|dry|run)\\.(repository|pull_request|operator|round_record|ref)\\b|paths\\.lock\\b|read_change\\(\\)|\\.lock\\) in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep (state|dry|run)\\.(repository|pull_request|operator|round_record|ref)\\b|paths\\.lock\\b|read_change\\(\\) in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep (?i)(branch rules|rules read|rules are read|pushes_bring_review|D9|D4|D7|D8|D5|D3|D6) in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep (?i)(D9|decision table|first row|rules were not read|read before|before the worker) in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep class Verdict|= \"|RESOLVING_VERDICTS|NEEDS_PERSON\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round_record/verdict.py"
  - "grep tests/load|pytest.*load|load.*tests in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {.github/workflows/*,.pre-commit-config.yaml,.gitlab-ci.yml,Makefile,pyproject.toml} in /Users/manta/source/repos/manta/agent-kit"
  - "grep load|pytest|ruff|pyright in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep (?i)(untracked|add --all|gitignore|every file|whole worktree|artifact) in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep def respond\\(|def test_unconfigured|def test_each_refusal|respond\\(tmp_path, runner, URL|--dry-run|def failing_runner|class ReplayingCommandRunner|def run\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\.(snapshot_commit|changed_paths|tree_id|changed)\\(|\\bhome\\b in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep resolved = sum|def _would_do|RESOLVING_VERDICTS = |\\.format\\(|as git itself would read in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
turns: 42
promptTokens: 5091124
cachedTokens: 4618316
cacheWriteTokens: 472766
completionTokens: 162859
durationSeconds: 683.3
costUsd: 1.261888
runId: run-20261130-p6-b50d659d
squadronVersion: 0.24.43
findings:
  - id: F001
    severity: concern
    category: type-contract-debt
    summary: "`open_worktree` takes a `RunLock` it never reads"
    location: "src/review_agent/workspace/workspace.py:94-100"
  - id: F002
    severity: concern
    category: error-handling-observability
    summary: "`answer_in_worktree` catches the base error and carries it instead of re-raising"
    location: "src/review_agent/round/answer_in_worktree.py:77-83"
  - id: F003
    severity: note
    category: architectural-decay
    summary: "Resolving verdicts are defined twice"
    location: "src/review_agent/report_actions.py#_would_do"
  - id: F004
    severity: note
    category: consistency-rot
    summary: "`commit_message` uses `.format()`"
    location: "src/review_agent/round/commit_message.py#commit_message"
  - id: F005
    severity: note
    category: documentation-drift
    summary: "`read_commit_identity` docstring overstates what it reads"
    location: "src/review_agent/workspace/read_commit_identity.py:24"
  - id: F006
    severity: note
    category: architectural-decay
    summary: "`github.py` is near the file limit and mixes reads, writes and rules"
    location: "src/review_agent/host/github.py"
  - id: F007
    severity: note
    category: correctness
    summary: "Untracked files left by setup and checks are committed and pushed"
    location: "src/review_agent/workspace/worktree.py:79-88"
  - id: F008
    severity: note
    category: security-hygiene
    summary: "Known open exposure on the push, documented in the design"
    location: "src/review_agent/workspace/worktree.py:122"
  - id: F009
    severity: note
    category: correctness
    summary: "`_clone_git` rename may leave stale `_git` callers"
    location: "src/review_agent/workspace/workspace.py#Workspace"
  - id: F010
    severity: note
    category: correctness
    summary: "`remove_file` on possibly absent index files"
    location: "src/review_agent/workspace/worktree.py#tree_id"
  - id: F011
    severity: note
    category: correctness
    summary: "`baseline` name in `prepare_round` not visible in hunk"
    location: "src/review_agent/round/prepare_round.py"
  - id: F012
    severity: note
    category: correctness
    summary: "Removed `LIST_INDENT` in respond report"
    location: "src/review_agent/respond_report.py"
---

# Review: code — slice 102

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 9 findings | $0.8634 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 4 findings | $0.3984 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | test-debt | CONCERN | tests/load/test_github_paging_load.py | No load-tier test for the new network and concurrency paths |

## Findings

### [CONCERN] `open_worktree` takes a `RunLock` it never reads

`open_worktree(self, pull_request, lock: RunLock)` documents that `lock` shows the caller holds the run lock, and that a marker "makes this delete a clone, which is safe only under it". The body never references `lock`; grep finds it only in the signature and docstring. `RunLock` is a frozen dataclass with a public `path`, so any caller can build one. Today every caller gets its token from `workspace.run_lock()` (run_round.py:67, answer_in_worktree.py:57), so the behavior is correct. The guarantee the type claims is not enforced, though. Either compare `lock.path` with `lock_path(self._state_dir)` and raise `WorkspaceError` on mismatch, or drop the parameter and rely on the docstring.

Reviewer: haiku-xhigh

### [CONCERN] `answer_in_worktree` catches the base error and carries it instead of re-raising

The `except ReviewAgentError as error:` block logs with `logger.exception`, records the hand-off, and returns the error in `RoundRun.failure`. It does not re-raise. The project rule for `try/except` requires either a re-raise after logging or a specific exception with a justifying comment. This catch is the broad base class, and the comment justifies carrying rather than swallowing. The behavior is correct today: `cli.respond` raises `run.failure` after printing the report (cli.py:128-132), and the only other caller of `run_round` is the test suite. The risk is a future caller that reads `RoundRun` and ignores `failure`. That caller would exit 0 on a failed round, with the error logged and never handled. Narrow the catch to the errors the preparation and writes actually raise, or document the carry as an explicit exception to the rule and test that a caller must raise `failure`.

Reviewer: haiku-xhigh

### [NOTE] Resolving verdicts are defined twice

`_would_do` counts resolves as `verdict is not Verdict.NEEDS_PERSON` (line 97). `write_round.py:31` defines `RESOLVING_VERDICTS = {FIXED, REJECTED}` for the same question. With the three-value `Verdict` enum the two agree, but if a verdict is added the dry-run preview and the real round will disagree on the thread count. Define the set once and use it in both places.

Reviewer: haiku-xhigh

### [NOTE] `commit_message` uses `.format()`

Line 25 calls `COMMIT_MESSAGE_TEMPLATE.format(...)`. The project's Python rules say to prefer f-strings and avoid `.format()`. This is low-stakes, but it is an explicit rule and the fix is one line.

Reviewer: haiku-xhigh

### [NOTE] `read_commit_identity` docstring overstates what it reads

The docstring says the identity is read "as git itself would read them". The function reads only `git config --global`, as the module docstring says. Git would also consult the repository and system configuration, so the wording should name the global scope.

Reviewer: haiku-xhigh

### [NOTE] `github.py` is near the file limit and mixes reads, writes and rules

The file is about 290 lines, under the ~300 limit. One `GitHubHost` class now holds reads, GraphQL mutations, the branch-rules read and the review request. The next addition breaks the file rule. Moving the writes and `request_review` into a sibling module, the way `gh_calls.py` was split out, would keep the class focused.

Reviewer: haiku-xhigh

### [NOTE] Untracked files left by setup and checks are committed and pushed

`tree_id()` runs `git add --all` after setup, the own review and the checks have run. Any non-ignored file they leave behind is in the tree, and a real run commits and pushes it before the report is printed. The design accepts building the tree from the files, so this is a decision rather than a defect. It is worth confirming that the checks and setup in use never leave untracked, non-ignored output.

Reviewer: haiku-xhigh

### [NOTE] Known open exposure on the push, documented in the design

The slice design (line 238) records that the worker can write the operator's global git configuration. A `url.*.insteadOf` there can redirect `fetch` and `push`, and the `gh` credential helper runs on those calls. `fetch` already had this exposure. This slice adds the first credential-bearing write, so the open item now reaches a write as well as a read. The design lists it as open until slice 105, so I am noting it rather than reporting a new defect.

Reviewer: haiku-xhigh

### [NOTE] `_clone_git` rename may leave stale `_git` callers

The hunks rename `Workspace._git` to `_clone_git` and update the call sites in `_prepare` (`worktree prune`, `worktree add`). Any other `self._git(...)` call in `workspace.py` lies outside the shown hunks and would now raise `AttributeError`. Confirm with a search for `self._git(`.

Reviewer: haiku

### [NOTE] `remove_file` on possibly absent index files

`tree_id()` now calls `remove_file` on `index.lock` and `index` before every run. The first call of a run usually finds neither file. Whether this is safe depends on `remove_file` tolerating a missing path, which is defined in `file_operations` and not in this diff. If it raises on absence, every round fails at `tree_id()`. The test `test_index_lock_left_by_a_killed_git_does_not_block_the_next_run` covers only the case where the lock exists.

Reviewer: haiku

### [NOTE] `baseline` name in `prepare_round` not visible in hunk

The hunk adds `baseline=baseline` to the `PreparedRound(...)` return. The hunk does not show where `baseline` is bound in `prepare_round`. The existing `_read_change_after_failure(state, baseline)` suggests it exists, but the binding is outside the diff.

Reviewer: haiku

### [NOTE] Removed `LIST_INDENT` in respond report

`LIST_INDENT` was removed from `respond_report.py`, and its only visible use was in the deleted `_would_do`. Any remaining reference elsewhere in that module would fail at import time. The module's other functions are outside the hunks.

Reviewer: haiku

### Run Digest

- Response length: 6472 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 42
- Tokens — prompt / cached / cache write / completion / reasoning: 5091124 / 4618316 / 472766 / 162859 / not computed
- Duration: 683.3 s
- Cost: $1.26
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
