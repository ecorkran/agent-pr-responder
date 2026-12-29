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
reviewedSha: 27fe6b2cf6713499866e204c54dc1009866e72da
reviewedBlob: 469a3d9dead001f50e0884f7e1ea06e44e6a4f61
reviewedBlobCurrent: false
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 65
injected:
  - key: input
    path: "project-documents/user/slices/101-slice.judge-and-fix-dry.md"
    chars: 42659
    sha256: 501cd6fb6c2fc8cda6718c17413df604af01ac483399f1be9a1da18d7b32e48c
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 10971
    sha256: 7959eb6c08e35d707d66f986a015f04a4122240d32040de5f2ec223a30016c4a
    whole: true
filesRead:
  - "src/review_agent/process/command_runner.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/process/command_result.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/encoding.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/config/path.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/findings/select.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/port/operator.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/host/port/limits.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/github_mapping.py"
  - "src/review_agent/host/github_responses/pull_request_node.py"
  - "src/review_agent/host/github_responses/repository.py"
  - "src/review_agent/host/github_responses/repository_data.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/findings_report.py"
  - "src/review_agent/terminal_escape.py"
  - "src/review_agent/findings/finding.py"
  - "src/review_agent/findings/finding_comment.py"
  - "src/review_agent/target.py"
  - "src/review_agent/logins.py"
  - "src/review_agent/process/__init__.py"
  - "pyproject.toml"
  - "tests/support/replaying_runner.py"
  - "tests/load/test_subprocess_output_load.py"
  - "src/review_agent/config/config.py"
  - "tests/test_imports.py"
  - "tests/test_process.py"
  - "tests/test_findings_report.py"
  - "tests/test_github_queries.py"
  - "tests/test_github_calls.py"
  - "tests/support/gh.py"
  - "tests/test_cli.py"
  - "tests/test_cli_smoke.py"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "project-documents/user/notes/100-squadron-interfaces.review-agent.md"
searches:
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/pyproject.toml in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review_agent/** in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/slices/*100* in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files src/review_agent/config/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep PullRequest\\(|RepositoryConfig\\(|reviewers\\s*=|\\[repositories|PullRequestNode|pullRequest\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files **/* in /Users/manta/source/repos/manta/agent-kit/tests/fixtures"
  - "list_files **/{squadron,claude_agent_sdk}/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/tool_names.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/**/*100* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^### D[0-9]+|^## |^### |Ctrl-C|step 9|^9\\.|trusted|escape_control|D7|D6 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - "grep Ctrl-C|Control-C|interrupt|gh.*running in /Users/manta/source/repos/manta/agent-kit/project-documents/user/reviews"
sectionsInDocument: 40
sectionsCovered: 39
sectionsNotCovered:
  - "Technical Decisions"
effort: xhigh
turns: 66
promptTokens: 1300575
cachedTokens: 1173182
cacheWriteTokens: 127357
completionTokens: 167467
durationSeconds: 755.9
costUsd: 0.455529
costBasis: provider
runId: run-20261124-p4-ef355206
squadronVersion: 0.24.38
findings:
  - id: F001
    severity: fail
    category: security
    summary: "The worker can plant hooks in the shared clone config, and review-agent runs them later with the operator's environment"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:199"
  - id: F002
    severity: concern
    category: error-handling
    summary: "Refusals come after the threads are read, so a closed pull request can fail with a finding error"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:128"
  - id: F003
    severity: concern
    category: state
    summary: "A killed `git clone --bare` leaves a partial clone that nothing repairs"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:198"
  - id: F004
    severity: concern
    category: state
    summary: "A non-empty `isolation/gh` blocks every later run until a person clears it"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:217"
  - id: F005
    severity: concern
    category: correctness
    summary: "The snapshot commit needs a git identity that the isolated environment removes"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:270"
  - id: F006
    severity: concern
    category: security
    summary: "After the last worker call, the checks and the own review run model-written code that no check inspects"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:136-138"
  - id: F007
    severity: concern
    category: correctness
    summary: "`python -m` puts the worktree first on `sys.path` for the child"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:251"
  - id: F008
    severity: concern
    category: under-specification
    summary: "Retry and later prompts do not say the worktree already holds the earlier edits"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:224"
  - id: F009
    severity: concern
    category: error-handling
    summary: "`extract_answer` is specified to raise `WorkerError`, but D6 and the retry rule need reasons to come back"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:319"
  - id: F010
    severity: concern
    category: error-handling
    summary: "D12's \"a command error\" is undefined, and a non-UTF-8 output would lose the report"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:289"
  - id: F011
    severity: concern
    category: testing
    summary: "The test double for `CommandRunner` does not take the new parameters, and the design does not list it"
    location: "tests/support/replaying_runner.py:45-51"
  - id: F012
    severity: concern
    category: testing
    summary: "Two new required fields break an existing test that builds `PullRequest` positionally"
    location: "tests/test_findings_report.py:55"
  - id: F013
    severity: concern
    category: integration
    summary: "`viewer_permission` cannot reach `PullRequest` through the existing response plumbing"
    location: "src/review_agent/host/github_responses/repository.py:8-11"
  - id: F014
    severity: concern
    category: testing
    summary: "The test seam for `respond` is not specified"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:122"
  - id: F015
    severity: concern
    category: integration
    summary: "Slice 103 expects one callable for `respond`'s sequence, but the design places the sequence in the Typer command"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:379"
  - id: F016
    severity: concern
    category: architecture
    summary: "Component Structure breaks its own one-class-per-file rule and leaves some signature types unplaced"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:97"
  - id: F017
    severity: concern
    category: architecture
    summary: "The architecture's round limit means \"reached\", but D2 tests for equality"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:191"
  - id: F018
    severity: concern
    category: architecture
    summary: "D2 does not apply the architecture's rule that an instance handles the operator's own pull requests only"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:183-194"
  - id: F019
    severity: concern
    category: architecture
    summary: "D11 departs from architecture step 8 and the architecture is not updated"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:282-285"
  - id: F020
    severity: concern
    category: error-handling
    summary: "Failure modes for the git calls are not enumerated"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:201-203"
  - id: F021
    severity: concern
    category: dependencies
    summary: "The prerequisites omit the `claude` program that the design's own risk section names"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:77"
  - id: F022
    severity: concern
    category: proportionality
    summary: "Proportionality: scope that can be cut or deferred"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:255-257"
  - id: F023
    severity: note
    category: operations
    summary: "`findings` stops working on existing configurations until the new keys are added"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:180"
  - id: F024
    severity: note
    category: testing
    summary: "\"No worker process is running\" is checked only for the direct child"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:403"
  - id: F025
    severity: note
    category: operations
    summary: "D4's environment omits proxy and CA variables that setup and check tools often need"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:212"
  - id: F026
    severity: note
    category: under-specification
    summary: "Progress lines have no named mechanism"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:298"
  - id: F027
    severity: note
    category: under-specification
    summary: "The report layout for the no-change case is incomplete"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:370"
  - id: F028
    severity: note
    category: documentation
    summary: "The `openai-oauth` description differs from slice 100's Squadron notes"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:257"
  - id: F029
    severity: note
    category: dependencies
    summary: "The Squadron-facing claims could not be checked in this repository"
    location: "unverified"
  - id: F030
    severity: pass
    category: scope
    summary: "The scope matches the slice plan's entry for 101"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md#technical-scope"
  - id: F031
    severity: pass
    category: integration
    summary: "Slice 100 references resolve in the current code"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:384"
  - id: F032
    severity: pass
    category: dependencies
    summary: "Squadron is confined to one module, as the architecture requires"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:259"
---

# Review: slice — slice 101

**Verdict:** FAIL
**Model:** claude-haiku-5-5

## Findings

### [FAIL] The worker can plant hooks in the shared clone config, and review-agent runs them later with the operator's environment

Every worktree shares the bare clone's `config`. `git config` run inside a linked worktree writes to that common file unless `extensions.worktreeConfig` is set. The worker has `bypassPermissions` and a shell, so it can run `git config core.hooksPath ...`, `core.fsmonitor ...`, or write `<clone>/config` directly. D8 (lines 262–266) compares only refs, so this change goes unseen. The next run's `git fetch` (D3, line 199) then runs with the parent's whole environment and reads that config, so git runs the planted hook (for example `reference-transaction`, which fetch triggers). `core.fsmonitor` runs on the next `git status`. The result is code running as the operator with whatever the parent environment holds, including any `GH_TOKEN`. D4 exists to keep that away from the worker. Architecture (`100-arch.review-loop.md` lines 24 and 47) says the worker cannot write to the host. In the container (slice 105), the worker user can do the same if it can write the clone, and line 380 claims only `ProcessWorker` and `build_isolated_env` change. Fix: pass `-c core.hooksPath=/dev/null -c core.fsmonitor=false` on every review-agent git call; snapshot and compare the clone's `config` and `hooks/` after each worker call and each command, as D8 does for refs; and make the clone's metadata unwritable to the worker in 105.

### [CONCERN] Refusals come after the threads are read, so a closed pull request can fail with a finding error

`read_review_state` reads the threads and calls `select_findings` (`src/review_agent/review_state.py:41-43`). `select_findings` raises `FindingError` for an empty unresolved thread or a truncated one (`src/review_agent/findings/select.py:29-30, 48-51`). Step 1 runs before the refusals in step 2. A merged pull request with such a thread therefore fails with a findings message, not the refusal that D2 requires ("each with a message that names the cause", line 185). Architecture data flow steps 2 and 3 (`100-arch.review-loop.md` lines 55–56) refuse before reading findings. Fix: read the operator and the pull request first, refuse, then read the rest.

### [CONCERN] A killed `git clone --bare` leaves a partial clone that nothing repairs

D10 kills the child's group with SIGKILL (`src/review_agent/process/subprocess_runner.py:75`), so git never removes its half-written clone. The next run sees the directory, takes the refresh path (line 200), and `git fetch` fails. D3 names no error for that and no recovery. State Management (line 147) says the clone "can be deleted; it is made again", but nothing deletes it, so a person must. Fix: clone into a temporary sibling directory and rename it into place only when complete; if a fetch fails on an existing clone, remove it and clone again.

### [CONCERN] A non-empty `isolation/gh` blocks every later run until a person clears it

The worker and every command run in the worktree with `GH_CONFIG_DIR` set to this directory (D4, line 214), so anything they write there stays. `gh` can write into its own configuration directory (its update check keeps state there). D4 does not set `GH_NO_UPDATE_NOTIFIER`, which `gh_env()` sets (`src/review_agent/host/github.py:41-45`). The directory can therefore fill up in a normal run. The next run then stops with "something wrote a sign-in where the worker reads", which sends the person looking for a sign-in that may not exist. Review-agent owns this directory, so it should empty or recreate it before each run and set `GH_NO_UPDATE_NOTIFIER=1` in the isolated environment.

### [CONCERN] The snapshot commit needs a git identity that the isolated environment removes

`git commit-tree` needs an author and a committer. D4 sets `GIT_CONFIG_GLOBAL=/dev/null`, so the person's `user.name` and `user.email` are gone. D9 does not say which environment its git calls use. Under the isolated environment, git auto-detects `user@hostname` and refuses when the hostname has no dot ("unable to auto-detect email address"), which is typical in a container. Under the parent environment the calls work, but then the worktree's git reads run outside the environment D4 describes. The architecture's instance holds "the git identity" (`100-arch.review-loop.md` line 93). Fix: name the environment for each review-agent git call in the worktree, and give `commit-tree` fixed author and committer values through `GIT_AUTHOR_*` and `GIT_COMMITTER_*`, since the commit is never pushed.

### [CONCERN] After the last worker call, the checks and the own review run model-written code that no check inspects

Special Considerations (line 514) says the checks run model-written code. D8 compares refs only around worker calls (line 264). Architecture line 49 says "a check after every worker call". A test the worker wrote can commit or move a ref during the checks, and nothing after them compares `HEAD` or the refs, so step 5 stages and diffs against a moved `HEAD`. Separately, the setup guard (line 132) covers setup only. Checks and the own review can leave files, and step 5 stages everything (line 138). Fix: compare refs after the checks and the own review as well, and compare the change read after the worker's last call with the change read after the checks; any difference is a failure.

### [CONCERN] `python -m` puts the worktree first on `sys.path` for the child

`python -m review_agent.worker.child` with `cwd` set to the worktree (line 251) adds the worktree to `sys.path[0]`. A repository with a top-level module named like a standard-library module (`types.py`, `logging.py`) changes what the child imports, and the child can fail on start-up. The worker can also make the child import code it wrote. Use `python -I`, which omits the current directory from `sys.path` and ignores `PYTHON*` variables. D4 already removes those variables, so the change costs nothing.

### [CONCERN] Retry and later prompts do not say the worktree already holds the earlier edits

D5 makes each call a new process whose prompt "stands alone", and says the worktree carries the edits so far (line 223). The retry, own-review and checks prompts add the previous answer, the reason, the review output or the failed checks (line 224). None says the worktree already holds an earlier attempt's edits. A model that reads the findings in full may apply the same fix again, duplicate it, or undo it, and the own review would then review the duplicate. Fix: every prompt after the first states that the earlier edits are present and that the worker should check the current state before editing.

### [CONCERN] `extract_answer` is specified to raise `WorkerError`, but D6 and the retry rule need reasons to come back

API Contracts (line 319) says `extract_answer` "raises WorkerError". D7 uses `WorkerError` for a failed child (line 253). D6 says an invalid answer produces reasons (lines 240–246), and `prepare_round` retries "when it is not valid" (line 134). The design does not say whether a failed child is retried, whether an unparseable answer is retried, or how an exception becomes "the reason" in the retry prompt. The `Worker` contract (line 306) also says it raises `WorkerError`, but the runner's `CommandTimedOutError` and `CommandStartError` from the child (D7 line 251) are not `WorkerError`. Fix: `extract_answer` returns the answer or the reasons; a failed child is a `WorkerError` and is never retried; runner errors are mapped explicitly.

### [CONCERN] D12's "a command error" is undefined, and a non-UTF-8 output would lose the report

D12 carries "a command error" in `PreparedRound.failure`, but D9 names only start and timeout failures. The runner also raises `CommandOutputError` for output that is not UTF-8 (`src/review_agent/process/subprocess_runner.py:87-93`). If that escapes a check or the own review, `prepare_round` returns no `PreparedRound` and the report D12 promises is lost. A check that timed out or could not start has no exit code, yet `checks` holds `CommandOutcome`s with exit codes (line 335), and the design does not say how the report shows that case. Fix: catch the three runner errors inside the command runner wrapper, record each as an outcome with no exit code, and name the field's type.

### [CONCERN] The test double for `CommandRunner` does not take the new parameters, and the design does not list it

`ReplayingCommandRunner.run` accepts only `argv`, `timeout` and `env`, and `RecordedCall` (lines 29–35) records only those. When `CommandRunner.run` gains `cwd` and `stdin_text` (D10, line 278), the double no longer satisfies the protocol. Strict pyright (line 408) will report that at every place it is passed as a `CommandRunner`, for example `tests/test_github_host.py:27`. The `ProcessWorker` test (line 419) also needs `cwd` and stdin recorded, which this class cannot do. Component Structure does not list this file as changed. Fix: add the two parameters and record them, and name the file in the design.

### [CONCERN] Two new required fields break an existing test that builds `PullRequest` positionally

`PullRequest` is a seven-field frozen dataclass (`src/review_agent/host/port/pull_request.py:11-21`). `test_findings_report.py:55-63` builds it with seven positional arguments. D2 adds `is_cross_repository` and `viewer_permission` (lines 104 and 194). Unless the fields have defaults, which the design does not say, that test fails with a `TypeError`. The fixture `tests/fixtures/github/pull-request.json` also lacks both fields, and `tests/support/gh.py:63` loads it for `recorded_calls()`, so the fixture re-record (line 194) is needed for every test that uses it. The update list (line 386) covers only configuration sections.

### [CONCERN] `viewer_permission` cannot reach `PullRequest` through the existing response plumbing

D2 says `viewer_permission` is "read by the existing pull-request query" (line 104). `viewerPermission` is a field of the `repository` node, but `Repository` has only `pullRequest` (`repository.py:11`). `_pull_request_of` returns only the pull-request node (`src/review_agent/host/github.py:208-217`), and `to_pull_request(ref, node)` takes only that node (`src/review_agent/host/github_mapping.py:27-37`). The design does not say how the repository-level value gets through. It also does not say what a null permission means for D2 item 3 (line 188). Fix: name the change to `Repository` and to the mapping, and state that null refuses.

### [CONCERN] The test seam for `respond` is not specified

Line 122 says `cli.py` is the only module that builds real implementations (`GitHubHost`, `Workspace`, `ProcessWorker`). The tests (line 424) use "stand-ins for the workspace and the worker", but the command gets only the runner, through `ctx.obj` (`src/review_agent/cli.py:41-42`; `tests/test_cli.py:52-55`). The design does not say how a test replaces `Workspace` or `ProcessWorker`. It also does not say what runner `Workspace` and `Worktree` use for git, although D3 (line 205) names only the clone-URL function as an input. Fix: name the constructor parameters and the factory injection point.

### [CONCERN] Slice 103 expects one callable for `respond`'s sequence, but the design places the sequence in the Typer command

Line 379 says 103 runs "`respond`'s sequence as one callable". The component table (line 101) puts that sequence in `cli.py`: state, refusals, worktree, `prepare_round`, printing and raising. Those steps sit inside a command that prints and exits, so the watcher cannot call them without copying the sequence. Fix: put the sequence in a function that takes the implementations and returns the `PreparedRound`, leaving printing and exit to `cli.py`, and list it in the table.

### [CONCERN] Component Structure breaks its own one-class-per-file rule and leaves some signature types unplaced

Line 97 says a row naming more than one class is a package with one class per file. Rows at lines 110 (`WorkerAnswer`, `FindingAnswer`), 111 (`Worker`, `ProcessWorker`) and 112 (`WorkerRequest`, `WorkerResponse`) name several classes in one module. Slice 100's code keeps one class per file (for example `src/review_agent/host/port/`). Types used in the signatures have no row: `CommandOutcome` (line 115), `Change` and `RefsSnapshot` (line 334), and the constant `FEEDBACK_OUTPUT_LIMIT` (line 226). Fix: give each class its own module in the table and place the constant.

### [CONCERN] The architecture's round limit means "reached", but D2 tests for equality

Architecture data flow step 3 (`100-arch.review-loop.md` line 56) refuses "when the limit is reached". D2 item 6 refuses when the number of rounds "equals `round_limit`". A record with more rounds than the limit passes, for example after a person lowers `round_limit`. Slice 102 writes rounds, so an equality check would allow a round past the limit. Fix: use "at or above the limit" and state it.

### [CONCERN] D2 does not apply the architecture's rule that an instance handles the operator's own pull requests only

Architecture line 93 says an instance "handles that person's pull requests only". D2 refuses forks, closed pull requests and missing permission, but not a pull request whose author is someone else. An operator with write access can therefore run a round on another person's pull request. `findings` already labels that case "(not the operator)" as information (`src/review_agent/findings_report.py:41-43`). Fix: add an author refusal, or amend the architecture to say the rule applies to the watcher. The design has to pick one.

### [CONCERN] D11 departs from architecture step 8 and the architecture is not updated

Architecture step 8 (`100-arch.review-loop.md` line 61) says "Run the checks" with no condition. D11 runs the checks only when the worktree changed. The reasoning is sound, but the parent architecture and the design now disagree, and slice 102 will be built against the architecture. The report (line 370) also does not say whether skipped checks appear at all. Fix: amend architecture step 8 through the architecture review, or name the change as a decision for the PM.

### [CONCERN] Failure modes for the git calls are not enumerated

The `gh` reads, setup and the worker have failure modes. The git calls do not: non-zero exits of `clone`, `fetch`, `worktree prune`, `worktree add` and `worktree remove` (no error type is named), `rev-parse`, `for-each-ref`, `add --all`, `write-tree`, `commit-tree` and `diff`. Line 202 implies that a `worktree remove` that fails on an unregistered path is tolerated, but does not say so. Removal at the end of `open_worktree` (line 203) can also fail while the block is already raising, and the design does not say which error wins. Fix: one rule for a non-zero git exit (`WorkspaceError` with stderr), and an explicit rule for removal errors.

### [CONCERN] The prerequisites omit the `claude` program that the design's own risk section names

Prerequisites list `git`, `gh`, and "the sign-in the worker's provider profile needs". Technical Risks (line 484) says the worker must find the `claude` program on `PATH`. The `sdk` profile needs it, and walkthrough step 4 cannot run without it. The own review (line 164) runs `sq` and gets its model from Squadron's default profile, which `pass_env` may not cover. Fix: list the `claude` program as a prerequisite and state which profile `sq` uses.

### [CONCERN] Proportionality: scope that can be cut or deferred

- The `openai` row of the tool mapping (line 256) serves no profile this slice uses (walkthrough step 3 uses `sdk`) and no test that needs it. The `openai-oauth` refusal test needs only an unmapped provider type. Defer the row until a profile needs it.
- The new load test (line 422) repeats `tests/load/test_subprocess_output_load.py`, which already checks two pipes under load with a time bound (`:16-30`). Add a `stdin_text` case to that file.
- `WorkerRequest.worktree` (line 251) duplicates the child's `cwd`.
- "Patterns and Conventions" (lines 296–298) and the "Consumes" list (line 384) restate slice 100 and the general rules. Keep only what differs.

### [NOTE] `findings` stops working on existing configurations until the new keys are added

Line 180 makes `findings` require the new keys. A slice 100 section (for example `tests/test_cli.py:39-42`) fails until the person adds `round_limit`, `checks`, `command_timeout_seconds`, `pass_env` and the `worker` table. The error names the keys, which matches architecture subsystem 2. The walkthrough does not say this, and integration line 429 covers only configurations that already have the keys.

### [NOTE] "No worker process is running" is checked only for the direct child

Success criterion line 403 is broader than walkthrough step 7 (line 476), which checks only `pgrep -f review_agent.worker.child`. A process the model starts in its shell tool with `setsid` or `nohup` leaves the process group, so D10's group kill does not reach it. Either narrow the criterion or check the session.

### [NOTE] D4's environment omits proxy and CA variables that setup and check tools often need

The copied list (line 212) has no `HTTPS_PROXY`, `NO_PROXY` or `SSL_CERT_FILE`. On a network that needs them, `uv sync` in setup fails. `pass_env` can carry them, so the design is workable, and Technical Risks (line 490) already plans to add what turns out to be needed. The walkthrough should say so.

### [NOTE] Progress lines have no named mechanism

Line 298 requires progress lines on stderr while `prepare_round` runs. `prepare_round` takes no output callback or logger (lines 324–331), and no module is named for the printing. Name how progress reaches stderr so tests can capture it.

### [NOTE] The report layout for the no-change case is incomplete

Line 370 says no change prints `Change  none` and no commit line. It does not say whether `Checks` and `Own review` appear when they did not run. Line 371 ("the last line is `finished`") does not match the example's "write the round record: handed to a person" form. Name both.

### [NOTE] The `openai-oauth` description differs from slice 100's Squadron notes

D7 says `openai-oauth` "accepts no tool list". `project-documents/user/notes/100-squadron-interfaces.review-agent.md:38` says it "refuses any tool list beyond reading files". The refusal in the design is still right, but its error text should match what Squadron does at the pinned version.

### [NOTE] The Squadron-facing claims could not be checked in this repository

Squadron and `claude_agent_sdk` are not installed here, so `profile_credentials`, `resolve_effective_tools`, the `AgentConfig` fields, the `sq review code` exit codes, the `a..b` rule and the `gh` and `git` behaviors in Interfaces Required were not checked. The design says to re-read them before writing code, and walkthrough step 6 is the live check.

### [PASS] The scope matches the slice plan's entry for 101

The included list matches the 101 entry in `project-documents/user/architecture/100-slices.review-loop.md:19`: refresh, worktree, setup, the worker with one retry, the no-commit check, the own review and checks with one pass each, the printed verdicts, replies and change, and no host writes. The refusals (D2) are architecture steps 2 and 3, which the dry run covers (architecture line 70).

### [PASS] Slice 100 references resolve in the current code

`read_review_state`, `ReviewState`, `unanswered_findings`, `FindingComment.trusted`, `Verdict`, `RoundRecordLookup`, `CommandRunner`, `HostPort` and `GitHubHost`, `escape_control_characters`, `load_config`, and `report_errors` all exist with the names and shapes the design uses. The trusted-comment rule in D5 matches `_to_finding` in `src/review_agent/findings/select.py`. D12's pattern (print, then raise) matches `findings` in `src/review_agent/cli.py:82-88`.

### [PASS] Squadron is confined to one module, as the architecture requires

No existing module imports Squadron, and D7 (line 259) adds a test that enforces that only `worker/child.py` does. The process boundary matches the architecture's worker subsystem (`100-arch.review-loop.md` line 37).

### Run Digest

- Response length: 32022 chars
- Response is newline-free: no
- Tool calls made: 65
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 66
- Tokens — prompt / cached / cache write / completion / reasoning: 1300575 / 1173182 / 127357 / 167467 / not computed
- Duration: 755.9 s
- Cost: $0.46 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 32
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 32
- Finding-shaped matches — surviving validation: 32
