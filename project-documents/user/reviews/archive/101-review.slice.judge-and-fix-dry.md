---
docType: review
layer: project
reviewType: slice
slice: judge-and-fix-dry
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: FAIL
verdictSource: stated
sourceDocument: project-documents/user/slices/101-slice.judge-and-fix-dry.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261124
dateUpdated: 20261124
reviewedSha: 8e27a3b8f42738754feaa07925d6232ba54a50ff
reviewedBlob: 560c726ab1c6f840be25a1b3d1ae5d5e8b1f9dfc
reviewedBlobCurrent: false
revision_number: 1
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 93
injected:
  - key: input
    path: "project-documents/user/slices/101-slice.judge-and-fix-dry.md"
    chars: 51718
    sha256: 868d25d81f33692b993f0296fb4412278726952f5496cdceea13eb29d4e2d117
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 10971
    sha256: 7959eb6c08e35d707d66f986a015f04a4122240d32040de5f2ec223a30016c4a
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "src/review_agent/process/command_runner.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/config/path.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/github_responses/pull_request_node.py"
  - "src/review_agent/host/github_mapping.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/host/port/operator.py"
  - "src/review_agent/host/github_responses/__init__.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/findings/__init__.py"
  - "src/review_agent/findings/finding.py"
  - "src/review_agent/findings/finding_selection.py"
  - "src/review_agent/findings/select.py"
  - "tests/support/replaying_runner.py"
  - "tests/load/test_subprocess_output_load.py"
  - "tests/test_findings_report.py"
  - "tests/test_imports.py"
  - "tests/test_config.py"
  - "tests/test_cli.py"
  - "tests/test_cli_smoke.py"
  - "tests/support/gh.py"
  - "tests/test_process.py"
  - "tests/test_replaying_runner.py"
  - "src/review_agent/process/__init__.py"
  - "src/review_agent/terminal_escape.py"
  - "src/review_agent/encoding.py"
  - "src/review_agent/__init__.py"
  - "src/review_agent/findings_report.py"
  - "src/review_agent/target.py"
  - "src/review_agent/round_record/find.py"
  - "project-documents/user/notes/100-squadron-interfaces.review-agent.md"
  - "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/pr/composer.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/providers/sdk/tool_names.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/review/git_utils.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/tools/effective.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/cli/commands/review.py"
  - "tests/test_github_host.py"
  - "tests/test_review_state.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/providers/sdk/agent.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/providers/sdk/provider.py"
  - "pyproject.toml"
  - "/Users/manta/source/repos/manta/squadron/pyproject.toml"
  - "src/review_agent/logins.py"
  - "src/review_agent/findings/finding_comment.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/cli/commands/cwd_resolution.py"
searches:
  - "list_files src/review_agent/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep PullRequest\\(|PullRequestNode\\(|PullRequestNode\\.|pull-request\\.json|ReviewState\\(|RepositoryConfig\\(|RoundRecordLookup\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep RepositoryConfig|reviewers\\s*=|\\[repositories|RecordedCall\\(|PullRequest\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files * in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/composer.py in /Users/manta/source/repos/manta"
  - "list_files **/tool_names.py in /Users/manta/source/repos/manta"
  - "list_files .venv/lib/python3.12/site-packages/squadron*/** in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^version\\s*=|^name\\s*= in /Users/manta/source/repos/manta/squadron/pyproject.toml"
  - "grep def profile_credentials|def resolve_effective_tools|def normalize_diff_spec|def ensure_provider_loaded|def get_provider\\b|def get_profile\\b in /Users/manta/source/repos/manta/squadron/src"
  - "grep class AgentConfig|use_default_system_prompt|instructions|setting_sources|permission_mode|credentials|allowed_tools|cwd in /Users/manta/source/repos/manta/squadron/src/squadron/core/models.py"
  - "grep no.save|\"--profile\"|\"--model\"|\"--diff\"|raise typer.Exit|Exit\\(|sys\\.exit in /Users/manta/source/repos/manta/squadron/src/squadron/cli/commands"
  - "list_files **/review*.py in /Users/manta/source/repos/manta/squadron/src/squadron/cli"
  - "grep no-save|--profile|--model|exit_code|Exit\\(2\\)|Exit\\(1\\)|return 2|return 1 in /Users/manta/source/repos/manta/squadron/src/squadron/cli/commands/review.py"
  - "grep review_app.command\\(\"code\"|def _exit_on|def review_code|exit_code|EXIT_ in /Users/manta/source/repos/manta/squadron/src/squadron/cli/commands"
  - "grep Verdict\\.UNKNOWN|def _run_review_command|raise typer\\.Exit|def _resolve_save_outcome|SaveOutcome\\. in /Users/manta/source/repos/manta/squadron/src/squadron/cli/commands/review.py"
  - "grep headRefOid|headRefName|isCrossRepository|headRepository in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep bypassPermissions|\\\"mode\\\"|'mode'|setting_sources|CLAUDE_CONFIG_DIR|XDG_CONFIG_HOME|providers\\.toml in /Users/manta/source/repos/manta/squadron/src/squadron"
  - "grep credentials\\.get\\(|credentials\\[|\\.get\\(\"mode\"|\"client\"|providers\\.toml|Path\\.home|expanduser|XDG in /Users/manta/source/repos/manta/squadron/src/squadron/providers"
  - "grep _DEFAULT_PERMISSION_MODE\\s*=|_TOOL_LESS_PERMISSION_MODE\\s*= in /Users/manta/source/repos/manta/squadron/src/squadron/providers/sdk"
  - "grep Ctrl-C|Ctrl\\+C|KeyboardInterrupt|setsid in /Users/manta/source/repos/manta/agent-kit/project-documents/user/reviews"
  - "grep ^tools:|^allowed_tools|^\\s*-\\s*(read_file|list_files|grep|write_file|edit_file|bash)\\b|^permission_mode|^model|^kind|^name: in /Users/manta/source/repos/manta/squadron/src/squadron/data/templates/code.yaml"
  - "grep _run_review_command|allowed_tools|no_tools|tools= in /Users/manta/source/repos/manta/squadron/src/squadron/cli/commands/review.py"
  - "grep def _resolve_review_cwd in /Users/manta/source/repos/manta/squadron/src/squadron/cli/commands"
  - "grep def resolve_repo_cwd in /Users/manta/source/repos/manta/squadron/src/squadron/cli/commands"
  - "grep def resolve_cwd in /Users/manta/source/repos/manta/squadron/src/squadron"
sectionsInDocument: 38
sectionsCovered: 36
sectionsNotCovered:
  - "D3 \u2014 Workspace: a bare clone and one worktree per pull request"
  - "D4 \u2014 One isolated environment for everything run in the worktree"
effort: xhigh
turns: 94
promptTokens: 4591633
cachedTokens: 4346718
cacheWriteTokens: 244851
completionTokens: 179303
durationSeconds: 1037.6
costUsd: 0.766781
costBasis: provider
runId: run-20261124-p4-ef355206
squadronVersion: 0.24.38
findings:
  - id: F001
    severity: fail
    category: state-sequence
    summary: "A clone config or hooks change survives an interrupted run, and the next run's fetch reads it"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:273"
  - id: F002
    severity: concern
    category: api-contract
    summary: "`open_worktree` cannot receive the parent environment, and its prose and signature disagree"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:130"
  - id: F003
    severity: concern
    category: error-handling
    summary: "Git reads and runner errors inside `prepare_round` escape the failure path"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:294"
  - id: F004
    severity: concern
    category: correctness
    summary: "\"The checks always run\" contradicts \"stops there\", and the report rule contradicts itself"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:294"
  - id: F005
    severity: concern
    category: process-lifecycle
    summary: "The process group is killed only on an exception, but success criterion 433 requires it gone after success"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:289"
  - id: F006
    severity: concern
    category: error-handling
    summary: "The interrupt path reuses an unbounded wait"
    location: "src/review_agent/process/subprocess_runner.py:84"
  - id: F007
    severity: concern
    category: correctness
    summary: "The own review runs in Squadron's configured cwd, not the worktree"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:164"
  - id: F008
    severity: concern
    category: correctness
    summary: "The worker's tool list depends on a capability decision the design leaves open"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:261"
  - id: F009
    severity: concern
    category: correctness
    summary: "The child's agent differs from the composer it claims to copy, and its stream handling is unspecified"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:261"
  - id: F010
    severity: concern
    category: correctness
    summary: "A shared `info/` directory can hide the worker's changes from the snapshot and the diff"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:270"
  - id: F011
    severity: concern
    category: documentation
    summary: "Walkthrough steps 2, 3 and 6 cannot run as written"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:479-487"
  - id: F012
    severity: concern
    category: testing
    summary: "Existing tests break on the new required keys, and the replaying runner cannot raise the third runner error"
    location: "tests/test_config.py:9-15"
  - id: F013
    severity: concern
    category: scope
    summary: "The new required keys make `findings` depend on keys it never reads, reversing slice 100's rule"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:180"
  - id: F014
    severity: concern
    category: integration
    summary: "Crashed-round closing and the nothing-to-answer write are not assigned to a slice, and the dry run omits step 12"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:67"
  - id: F015
    severity: concern
    category: error-handling
    summary: "Filesystem errors in the workspace are not mapped"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:208"
  - id: F016
    severity: concern
    category: error-handling
    summary: "Git's isolation needs git 2.32, and the prerequisites do not say so"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:78"
  - id: F017
    severity: concern
    category: proportionality
    summary: "The design lists more mechanism than the slice needs"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:84-94"
  - id: F018
    severity: note
    category: architecture
    summary: "The own-review snapshot commit conflicts with the architecture's wording"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:278"
  - id: F019
    severity: note
    category: architecture
    summary: "\"Rounds run one at a time\" is not enforced"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:525"
  - id: F020
    severity: note
    category: correctness
    summary: "Reading the change after `tree_id()` stages everything"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:361"
  - id: F021
    severity: note
    category: correctness
    summary: "The answer reader takes only the last fenced block"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:245"
  - id: F022
    severity: note
    category: error-handling
    summary: "Ctrl-C's outcome is not specified"
    location: "src/review_agent/cli.py:58-73"
  - id: F023
    severity: note
    category: specification
    summary: "Refusals 6 and 7 must handle a missing round record"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:191-192"
  - id: F024
    severity: note
    category: documentation
    summary: "The frontmatter omits slice 103 from `interfaces`"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:8-10"
  - id: F025
    severity: note
    category: architecture
    summary: "The denied-names list would put a dependency from `config/` onto `workspace/`"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:177"
---

# Review: slice — slice 101

**Verdict:** FAIL
**Model:** claude-haiku-5-5

## Findings

### [FAIL] A clone config or hooks change survives an interrupted run, and the next run's fetch reads it

D8 deletes a clone whose config or hooks changed, but only when the snapshot comparison after a worker call or command finds the change (lines 140, 271). The comparison never runs if the call is interrupted. Ctrl-C during the worker call (walkthrough step 7, line 510) goes through D10's kill and re-raise (line 289) and the worktree removal (line 207). No comparison runs, and a SIGKILL does the same. The next run's refresh is a `git fetch` with the parent's environment (line 203), so it reads the worker's clone config. The `-c` settings on line 204 override only `core.hooksPath` and `core.fsmonitor`. A worker-written `http.proxy` or `http.sslVerify=false` therefore stays in effect, and the `gh` credential goes through that proxy with certificate checks off. Success criterion line 427 ("gone when the command ends") does not hold for interrupts.

Line 273 also deletes only for config and hook changes. A branch, tag or moved ref the worker created stays in the clone, and line 272 counts it only as a failure for that run.

Fix: take the snapshot after refresh, compare and delete in the exit path of `open_worktree` however the block ended, and leave a marker in the state directory before the worker starts so a killed run's next run remakes the clone. Alternatively, delete the clone whenever any part of the snapshot differs.

### [CONCERN] `open_worktree` cannot receive the parent environment, and its prose and signature disagree

Step 3 calls `workspace.open_worktree(ref, pull_request)` (line 130). The API takes `env` (line 325), which is the isolated environment. D3 requires clone and fetch to run with the parent's environment (line 203), so `open_worktree` cannot reach it. `Worktree`'s git reads (line 361) use the isolated environment, but no method takes an env and the design does not say the `Worktree` stores one. The step that empties `isolation/gh` (line 221) has no owner: `build_isolated_env` is pure (line 328). The runner is passed in four places: `Workspace` (line 320), `Worktree` through its workspace (line 120), `prepare_round` (line 344) and `run_dry_round` (line 355). Name one source.

### [CONCERN] Git reads and runner errors inside `prepare_round` escape the failure path

D11 has `prepare_round` catch four error types and stop (line 294). The three runner errors are caught only by the `round/` command functions (line 293). Step 5.5 reads the diff (line 137) and `tree_id()` runs `git add --all` (line 361), both through the same runner. A `git diff` of a Latin-1 source file the worker wrote makes `_decode` raise `CommandOutputError` (`src/review_agent/process/subprocess_runner.py:93`). A git timeout raises `CommandTimedOutError`, and a missing `git` raises `CommandStartError`. D3 maps only non-zero exits to `WorkspaceError` (line 208). None of these reaches the report, which breaks criterion 432 (line 432). `CommandDirectoryError` (line 288) is also not mapped in `ProcessWorker` (line 260), though `Worker.call` must raise only `WorkerError` (line 308).

Fix: map the runner's errors to `WorkspaceError` inside `workspace/` and to `WorkerError` in the worker. Add a test with a Latin-1 file in the worktree.

### [CONCERN] "The checks always run" contradicts "stops there", and the report rule contradicts itself

D11 says `prepare_round` stops at the first caught failure (line 294). Criterion 430 says "The checks always run" (line 430). An `OwnReviewError` (for example, a timeout, line 282) or a `WorkerError` therefore skips the checks. Lines 397 and 400 also conflict: the Setup, Own review and Checks lines are "always printed" (line 397), and "On a failure the report holds what was reached" (line 400). Decide whether an own-review failure still runs the checks, and give the printed wording for a step that was not reached.

### [CONCERN] The process group is killed only on an exception, but success criterion 433 requires it gone after success

D10 kills the group "when the wait ends with any exception" (line 289). A normal exit kills nothing. A background process started by the model's shell tool that closes its pipes lets `communicate` return, and the worktree is then removed under it. Criterion 433 says the worker child's group is gone "by success" (line 433). Kill the group after every run, suppressing `ProcessLookupError`, or narrow the criterion.

### [CONCERN] The interrupt path reuses an unbounded wait

D10 routes every interrupt through `_kill_and_reap` (design line 289). That function still calls `child.wait()` with no timeout (line 84). Design line 289 says this closes the slice 100 review's Ctrl-C note, but slice 100's review asked for exactly this wait to be bounded (`reviews/archive/100-review.code.project-scaffold-and-findings.20261124T124216.md`, around line 157). Bound it and log on expiry, as the pipes-held branch does.

### [CONCERN] The own review runs in Squadron's configured cwd, not the worktree

`sq review code` without `--cwd` resolves its directory from Squadron's config key `cwd` and falls back to `.` only when the key is absent (`squadron/src/squadron/cli/commands/cwd_resolution.py:36-41`; `review.py:301-315`). The `own_review` line (line 164) passes no `--cwd`. The isolated environment keeps `HOME` (line 222), so Squadron reads the person's own config. A person with a `cwd` set reviews another repository. The `{change}` commit is not in that repository, so the own review fails. D9's claim that the command "runs in the worktree" (line 281) does not hold.

Fix: pass `--cwd {worktree}` through a placeholder that D1 accepts, and say the line needs it.

### [CONCERN] The worker's tool list depends on a capability decision the design leaves open

D7 passes the tool list through `resolve_effective_tools` (line 261) but does not say what `model_allows_tools` and `suppressed` are, or what to do with the reason. `squadron/src/squadron/tools/effective.py:38-66` returns `([], reason)` when the model disallows tools, and Squadron's own review passes `model_allows_tools=allows_tools` (`review.py:900`). A tool-less worker can only answer `rejected` or `needs_person`, and with no change those answers pass validation (lines 246-250). Slice 102 would then post rejections and resolve threads for a round that changed nothing.

Fix: pass `model_allows_tools=True` and `suppressed=False` explicitly, and treat a non-None reason as a `WorkerError`.

### [CONCERN] The child's agent differs from the composer it claims to copy, and its stream handling is unspecified

D7 says the agent is "created as `composer.py` does" (line 261), but it lists only some of the fields. `composer.py:87-91` sets `credentials["mode"] = "client"` and `credentials["hooks"] = []`. The `sdk` provider defaults `mode` to `"query"` (`squadron/src/squadron/providers/sdk/provider.py:149`), and the mode selects a different handler (`sdk/agent.py:146-149`). The design does not say which mode it wants or whether `model` reaches `AgentConfig`.

Two more points. `composer.py:111-112` calls `agent.shutdown()` in a `finally`, and the design does not require it. A provider process left holding the child's pipes would hold the runner's `communicate` until the worker timeout. Also, `-I` implies `-E`, which makes Python ignore `PYTHONUTF8` and `PYTHONIOENCODING`. The child must read the `WorkerRequest` as explicit UTF-8 from `sys.stdin.buffer` (line 258) and not rely on the locale.

### [CONCERN] A shared `info/` directory can hide the worker's changes from the snapshot and the diff

Linked worktrees share the clone's `info/` directory, and git reads `info/exclude` and `info/attributes` from it for every worktree (not run here). The worker can add an exclude pattern there, and `git add --all` (lines 278, 361) then skips the matching files. The diff and the snapshot commit omit them, while the checks still run on them. D8's list (line 270) does not cover `info/`, so line 140's claim that "the change that is printed is exactly what the worker left" does not hold. Add `info/` to the snapshot, or compare `git status --ignored` before and after each worker call.

### [CONCERN] Walkthrough steps 2, 3 and 6 cannot run as written

Step 2 says to add a section "with every key of D1" (line 479). D1's example (lines 164 and 170) contains `{a profile}`, `{a model}` and `{a model the profile accepts}`. The `own_review` placeholders break D1's own rule (line 178: any other `{name}` is a `ConfigError`), so the config does not load. Step 2 then gets a config error instead of the "merged" refusal it expects (line 484). The design gives no model value that the `sdk` profile accepts, and says aliases are not resolved (line 179).

Step 3 says "every key of D1 ... and no `own_review` yet" (line 487). Line 176 makes `own_review` optional, so the instruction is contradictory.

Step 6 needs `sq` on PATH (line 508). Slice 100's walkthrough installs with `uv tool install --reinstall .`. I believe `uv tool install` exposes only the package's own console scripts, so `sq` would be missing from that install. The own review would then fail to start. Not checked here.

Fix: give a concrete `worker.model` for the `sdk` profile, give a valid `own_review` line for step 6, and say steps 2 and 3 leave it out.

### [CONCERN] Existing tests break on the new required keys, and the replaying runner cannot raise the third runner error

D1 makes every section require the new keys (lines 175, 180). The design's list of changed tests names only the `PullRequest` callers (line 197). These also break:
- `tests/test_config.py:9-15` (`VALID`): the load and lookup tests.
- `tests/test_cli.py:39-42` (`CONFIG`): every `findings` output test.
- `tests/test_review_state.py:19-22` (`CONFIG`): `test_recorded_state`.
- `tests/test_findings_report.py:53`: `RepositoryConfig(reviewers=...)` in `state()`, so every test that calls it fails.

`tests/test_imports.py:4-13` keeps a module list that omits the new packages. `tests/support/replaying_runner.py:26` types `ExpectedCall.error` without `CommandOutputError`, so D7's test "each of the three runner errors becoming a `WorkerError`" (line 452) cannot be written under pyright strict.

Name these files in the test-change list (line 197 or 415), widen the error type, and add the new packages to `MODULES`.

### [CONCERN] The new required keys make `findings` depend on keys it never reads, reversing slice 100's rule

Slice 100 D3 says each key is added "by the slice that first uses it ... Defining them now would force a person to write values nothing reads" (`project-documents/user/slices/100-slice.project-scaffold-and-findings.md:170`). Line 180 makes `findings` require `checks`, `worker` and the rest, which `findings` never reads. The design rejects two-level validation as "more code for a file a person writes once" but does not say it reverses slice 100's rule. A person who only reads findings must now write a worker profile and model.

Either record the reversal and its reason, or validate `respond`'s keys at the call site.

### [CONCERN] Crashed-round closing and the nothing-to-answer write are not assigned to a slice, and the dry run omits step 12

The architecture closes a started record older than the configured age (`100-arch.review-loop.md:56`), and writes the record as finished when nothing needs answering (`100-arch.review-loop.md:57`). The design defers closing to 102 (line 67) and returns "nothing to answer" with no write and no "would do" line (line 129). Slice 102's entry in `100-slices.review-loop.md:20` lists neither. The dry run also omits step 12 (line 68), though the architecture says a dry run prints what steps 9 to 13 would do (`100-arch.review-loop.md:70`).

Add closing, the age key and the nothing-to-answer write to 102's plan entry, and add the step 4 line to the dry run's output.

### [CONCERN] Filesystem errors in the workspace are not mapped

D3's failure rule maps only non-zero git exits (line 208). Creating the state directory, renaming the temporary clone (line 201), removing leftovers and the isolation directory (lines 206, 221), and reading the clone's `config` and `hooks` for the snapshot (line 270) can all raise `OSError`. A full disk, a read-only directory, or a `hooks` directory that does not exist (a clone made with an empty template) would give tracebacks, which slice 100's rule reserves for defects.

Map `OSError` to `WorkspaceError` naming the path, and say that an absent `hooks` directory is an empty listing.

### [CONCERN] Git's isolation needs git 2.32, and the prerequisites do not say so

D4 relies on `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_COUNT` (line 219). Older git ignores them silently, and the global config and its credential helper come back. Prerequisites name only `git` (line 78), and the design was checked with 2.50.1 (line 84). I believe the variables need git 2.32 and 2.31 respectively; not checked here. State the minimum version and check it once in `open_worktree`.

### [CONCERN] The design lists more mechanism than the slice needs

The slice plan rates 101 at effort 4/5 (`100-slices.review-loop.md:19`). Cuts that keep every requirement:
- "Interfaces Required" (lines 84-94) restates Squadron and `gh` facts that `user/notes/100-squadron-interfaces.review-agent.md` already records. That notes file is at 0.24.37, and this design is at 0.24.38 (line 80). Keep the facts the code depends on and point to the notes for the rest.
- The `progress` callback threaded through `run_dry_round` and `prepare_round` (lines 298, 346-349, 357), and the progress-line assertions (line 451). Neither the architecture nor the plan asks for them. Use the logger or cut them.
- Special Considerations (lines 546-547) and the keychain risk (lines 520, 526) restate the architecture's Authority and Risks. A pointer is enough.
- Technical Requirements (lines 438-458) repeat the decisions case by case. One line per component carries the same test intent.

Keep D7, D8 and D9: their mechanisms are what the worker's write to the clone requires.

### [NOTE] The own-review snapshot commit conflicts with the architecture's wording

The architecture says the own review runs "before anything is committed" (`100-arch.review-loop.md:38`). D9 creates a commit object first and argues that HEAD and branches are unchanged. The reading is defensible, but the parent's wording now disagrees with the child. Amend the architecture to say "no commit on the pull request's branch".

### [NOTE] "Rounds run one at a time" is not enforced

The architecture says rounds run one at a time and nothing is concurrent (`100-arch.review-loop.md:88`). Line 525 relies on documentation. In 101 two runs can remove each other's worktree (D3 leftover handling) and the second run's failed fetch can remove the shared clone (line 202). A per-instance lock file in the state directory is a few lines, and it matters more once 102 writes. Decide now, or record the acceptance.

### [NOTE] Reading the change after `tree_id()` stages everything

`tree_id()` runs `git add --all` (line 361), so a plain `git diff` afterwards is empty. `read_change` must use `git diff --cached HEAD` or `git diff HEAD`, for both `stat` and `diff`. Say so and test it, or a round where the worker edited files prints an empty change.

### [NOTE] The answer reader takes only the last fenced block

If the worker adds a fenced snippet after its JSON, the last block is the snippet and the answer is invalid, which costs a retry. Try the fenced blocks from last to first and take the first that validates. The repository's rules prefer lenient parsing.

### [NOTE] Ctrl-C's outcome is not specified

`report_errors` catches `ReviewAgentError` and `BrokenPipeError` only (lines 63 and 66). Ctrl-C raises `KeyboardInterrupt` through `prepare_round` and `open_worktree`. Typer runs Click's standalone mode, which I believe turns that into `Aborted!` with exit 1 and no report. Not checked here. Decide whether the report so far prints, and what exit code the person sees. Walkthrough step 7 (line 510) says only that "the command ends".

### [NOTE] Refusals 6 and 7 must handle a missing round record

`RoundRecordLookup.record` is `None` when there is no record (`src/review_agent/round_record/find.py:23` and `:36`). Refusals 6 ("the last round's state") and 7 ("the number of rounds") must treat no record as zero rounds. Add that case to the test list (line 443).

### [NOTE] The frontmatter omits slice 103 from `interfaces`

Integration Points (line 408) says 103 consumes `run_dry_round`, but the frontmatter lists only 102 and 105. Slice 100's frontmatter lists its consumers (`100-slice.project-scaffold-and-findings.md:7-11`).

### [NOTE] The denied-names list would put a dependency from `config/` onto `workspace/`

D1 validates `pass_env` against D4's denied list at load (line 177), so `config/` needs the list. D4 places it with the isolated environment (line 220, in `workspace/`). Put the constant in `config/` or a shared module, so the configuration layer does not import the workspace subsystem.

### Run Digest

- Response length: 30882 chars
- Response is newline-free: no
- Tool calls made: 93
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 94
- Tokens — prompt / cached / cache write / completion / reasoning: 4591633 / 4346718 / 244851 / 179303 / not computed
- Duration: 1037.6 s
- Cost: $0.77 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 25
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 25
- Finding-shaped matches — surviving validation: 25
