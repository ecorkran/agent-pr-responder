---
docType: review
layer: project
reviewType: slice
slice: one-shared-instance-as-a-github-app
targetKind: slice
rulesSource: project
conventionsSource: none
projectRules: []
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261230
dateUpdated: 20261230
reviewedSha: fa88f6836e6313de8978f716c1161e0bb0f59679
reviewedBlob: 183019f79648ef2f68cfb278677ece3d2350cc87
reviewedBlobCurrent: true
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 96
injected:
  - key: input
    path: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
    chars: 47743
    sha256: 2ad6fce40fb714c1c5a76dcfec2040a6098c80282863fdd3de4164e54ecad5b6
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 20335
    sha256: 5d021fb339445d10538a6050519be979e8a51a7ae3a5136b505ad0f4bff89fca
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "src/agent_pr_responder/cli.py"
  - "src/agent_pr_responder/config/config.py"
  - "src/agent_pr_responder/config/load.py"
  - "src/agent_pr_responder/config/repository_config.py"
  - "src/agent_pr_responder/errors.py"
  - "src/agent_pr_responder/host/gh_calls.py"
  - "src/agent_pr_responder/host/github.py"
  - "src/agent_pr_responder/host/port/host_port.py"
  - "src/agent_pr_responder/host/port/operator.py"
  - "src/agent_pr_responder/round_context.py"
  - "src/agent_pr_responder/review_state.py"
  - "src/agent_pr_responder/logins.py"
  - "src/agent_pr_responder/round/run_round.py"
  - "src/agent_pr_responder/round/check_round_can_start.py"
  - "src/agent_pr_responder/round/answered_review.py"
  - "src/agent_pr_responder/round/record_writer.py"
  - "src/agent_pr_responder/round_record/find.py"
  - "src/agent_pr_responder/round_record/writer.py"
  - "src/agent_pr_responder/watch/watcher.py"
  - "src/agent_pr_responder/watch/decide_watch.py"
  - "src/agent_pr_responder/watch/watch_loop.py"
  - "src/agent_pr_responder/watch/line_labels.py"
  - "src/agent_pr_responder/end/check_loop_ended.py"
  - "src/agent_pr_responder/end/end_pull_request.py"
  - "src/agent_pr_responder/workspace/workspace.py"
  - "src/agent_pr_responder/workspace/workspace_paths.py"
  - "src/agent_pr_responder/workspace/worktree.py"
  - "src/agent_pr_responder/workspace/build_isolated_env.py"
  - "src/agent_pr_responder/workspace/build_git_args.py"
  - "src/agent_pr_responder/workspace/refresh_clone.py"
  - "src/agent_pr_responder/worker_user/check_isolation.py"
  - "src/agent_pr_responder/worker_user/access_probe.py"
  - "src/agent_pr_responder/worker_user/resolve.py"
  - "src/agent_pr_responder/workspace/read_commit_identity.py"
  - "src/agent_pr_responder/workspace/run_lock.py"
  - "src/agent_pr_responder/workspace/state_dir.py"
  - "src/agent_pr_responder/worker/process_worker.py"
  - "src/agent_pr_responder/worker/worker_request.py"
  - "src/agent_pr_responder/worker/prompt.py"
  - "src/agent_pr_responder/worker/child.py"
  - "src/agent_pr_responder/process/command_runner.py"
  - "src/agent_pr_responder/process/gh_environment.py"
  - "src/agent_pr_responder/host/github_open_pull_requests.py"
  - "src/agent_pr_responder/host/github_authored_pull_requests.py"
  - "src/agent_pr_responder/measure.py"
  - "src/agent_pr_responder/findings/select.py"
  - "src/agent_pr_responder/round/check_unattended_round.py"
  - "src/agent_pr_responder/squadron_marker.py"
  - "pyproject.toml"
  - "tests/support/recording_host.py"
  - "tests/support/pull_request_hosts.py"
  - "src/agent_pr_responder/host/port/pull_request.py"
  - "src/agent_pr_responder/host/port/pull_request_comment.py"
  - "src/agent_pr_responder/host/port/submitted_review.py"
  - "src/agent_pr_responder/host/port/listed_pull_request.py"
  - "src/agent_pr_responder/config/worker_config.py"
  - "src/agent_pr_responder/config/watch_config.py"
  - "src/agent_pr_responder/round/round_commands.py"
  - "src/agent_pr_responder/config/own_review_placeholder.py"
  - "src/agent_pr_responder/round/hand_off.py"
  - "src/agent_pr_responder/round/hand_off_reason.py"
  - "src/agent_pr_responder/round/short_runs.py"
  - "src/agent_pr_responder/round/review_request.py"
  - "src/agent_pr_responder/worker/worker.py"
  - "src/agent_pr_responder/round/answer_in_worktree.py"
  - "src/agent_pr_responder/workspace/run_git.py"
  - "src/agent_pr_responder/host/github_merge.py"
  - "src/agent_pr_responder/host/__init__.py"
  - "src/agent_pr_responder/config/__init__.py"
  - "project-documents/user/slices/109-slice.start-squadron-reviews.md"
  - "tests/test_cli_worker_user.py"
  - "src/agent_pr_responder/worker_user/constants.py"
searches:
  - "list_files **/*.py in ."
  - "list_files project-documents/user/**/*.md in ."
  - "list_files docs/**/* in ."
  - "list_files src/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "grep name = \"(pyjwt|cryptography)\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep ^#+ |^## \\d|^\\d+\\. |section 8|8\\. in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep FROM |AS test|--target in /Users/manta/source/repos/manta/agent-kit"
  - "grep CLAUDE_CODE_OAUTH_TOKEN|COPIED_NAMES in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep isolation|gitconfig|workspace_paths|paths\\.index|\\.index\\b|WorkspacePaths|isolated_gh_dir|isolated_git_config in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep agent-pr-responder:|READABLE_ROUND_RECORD_MARKERS|MARKER in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep def test_|parametrize|DIRECTORY|= \\{|ids|source in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep \\.call\\(|class .*Worker|def call\\(|Protocol in /Users/manta/source/repos/manta/agent-kit"
  - "grep repositories|Field required|missing in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep operator|identify_operator|Operator in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep operator in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep \"gh\"|gh_env\\(\\)|build_git_args\\(|GH_CONFIG_DIR_VARIABLE|GH_TOKEN in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep env-file|CLAUDE_CODE_OAUTH_TOKEN|setup-token|9\\. More than one person|one instance per person|per person in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep \\[app\\]|\\[review\\]|review\\` table|review table|app_token|D8|token|own daily|daily limit|\\[bot\\] in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/109-slice.start-squadron-reviews.md"
  - "grep answered_review\\(|select_findings\\(|find_round_record\\(|check_loop_ended\\(|check_pull_request\\(|decide_watch\\(|is_squadron_review\\(|end_pull_request\\(|collect_measure\\(|read_round_context\\(|check_round_can_start\\(|RoundRecordWriter\\(|record_writer\\(|Operator\\(|run_round\\(|Watcher\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep write_round\\(|STARTED|RoundState\\.STARTED|record_started|started_record in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/round"
  - "grep daily|\\.json|state directory|state dir|file in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/109-slice.start-squadron-reviews.md"
  - "grep def test_|cli.py|config|order|before|refus in /Users/manta/source/repos/manta/agent-kit/tests/test_cli_worker_user.py"
sectionsInDocument: 42
sectionsCovered: 42
effort: xhigh
turns: 97
promptTokens: 4533150
cachedTokens: 4250138
cacheWriteTokens: 282960
completionTokens: 180827
durationSeconds: 748.7
costUsd: 0.811109
costBasis: provider
squadronVersion: 0.26.12
findings:
  - id: F001
    severity: concern
    category: security
    summary: "The model credential reaches root's `gh` and git calls through the copied environment"
    location: "src/agent_pr_responder/host/gh_calls.py:42"
  - id: F002
    severity: concern
    category: isolation
    summary: "The job's temporary directory is not inside its home"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:244"
  - id: F003
    severity: concern
    category: integration
    summary: "The startup isolation check's place in the order, and which slice checks the key file"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:241"
  - id: F004
    severity: concern
    category: testing
    summary: "`jobs/` does not exist when the first isolation probe runs"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:243"
  - id: F005
    severity: concern
    category: sequencing
    summary: "A `started` list comment can be left for a review no model judged"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:217"
  - id: F006
    severity: concern
    category: architecture
    summary: "`off` leaves a started round unclosed, against the architecture's crashed-round rule"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:99"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F007
    severity: concern
    category: architecture
    summary: "The owner-skip rule is not in the architecture"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:181"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F008
    severity: concern
    category: testing
    summary: "The migration plan leaves out most of the existing tests that the changed signatures break"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:367"
  - id: F009
    severity: concern
    category: integration
    summary: "The interfaces the three modes need are not named"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:86"
  - id: F010
    severity: concern
    category: behavior
    summary: "The 90-day report says it reports partial results, but the existing reader refuses them"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:262"
  - id: F011
    severity: concern
    category: security
    summary: "Nothing removes the model and app secrets from text that reaches errors, logs or comments"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:198"
  - id: F012
    severity: concern
    category: architecture
    summary: "A list run skips the no-commit check the architecture requires after every worker call"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:212"
  - id: F013
    severity: concern
    category: proportionality
    summary: "Proportionality: sections restate other documents or future work"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:285"
  - id: F014
    severity: note
    category: naming
    summary: "`read_open_pull_requests` reuses an existing function name"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:82"
  - id: F015
    severity: note
    category: proportionality
    summary: "`list_recent_pull_requests` overlaps the existing authored-pull-request read"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:82"
  - id: F016
    severity: note
    category: architecture
    summary: "`work-starts.json` is a second daily count, and the architecture says there is no other record of a round"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:117"
  - id: F017
    severity: note
    category: dependencies
    summary: "Pins for `pyjwt` and `cryptography`"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:61"
  - id: F018
    severity: note
    category: docs
    summary: "The one-team condition on the shared model credential is not in the docs requirement"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:405"
  - id: F019
    severity: note
    category: error-handling
    summary: "Failure handling for a token response that is not valid"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:199"
  - id: F020
    severity: note
    category: integration
    summary: "Slice 109's `issues: read` has no column in D5's table"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:189"
  - id: F021
    severity: note
    category: integration
    summary: "The shared poll has no place for slice 109's review start"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:95"
  - id: F022
    severity: note
    category: behavior
    summary: "Detection of changes to values read only at startup"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:131"
---

# Review: slice — slice 110

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] The model credential reaches root's `gh` and git calls through the copied environment

D10 (slice line 245) says a shared instance does not copy `CLAUDE_CODE_OAUTH_TOKEN` into the environment every command gets, and that only the worker's call and the own review pass the model variables. The code does the opposite on the root side. `gh_env()` returns `{**os.environ, **GH_ENV_OVERRIDES}`, and every `gh` call uses it (`gh_calls.py:55`, `host/github.py:237,271,289`, `host/github_merge.py:77`). `Workspace` keeps a full copy of the parent environment (`workspace/workspace.py:75`), which `refresh_clone` uses for clone and fetch and `Worktree.push` uses at `workspace/worktree.py:144`. The container doc says the model token arrives through `--env-file` (`docs/container.md:131`), so it sits in root's `os.environ`. D5 (lines 196-197) should say that a shared instance builds its environment from an allowlist, or from the parent minus the `model_env` names. `workspace/build_isolated_env.py:29` also copies the token into every worktree command, and the component table does not list dropping it for shared instances.

### [CONCERN] The job's temporary directory is not inside its home

Line 244 says each shared job gets an empty home "with the temporary directory inside it", so one job's files cannot reach the next. `build_isolated_env` copies `TMPDIR` from the parent (`workspace/build_isolated_env.py:17`). A container's environment often leaves it unset, so the worker writes to `/tmp`, which every job shares. For a shared instance the design must point `TMPDIR` (and any other temporary-directory variable it copies) inside the job's home. The test on line 510 should check a file written to `TMPDIR`, not only the home.

### [CONCERN] The startup isolation check's place in the order, and which slice checks the key file

Today `_round_workspace` (`cli.py:241-244`) resolves the worker user and runs `check_isolation` with paths built from the config path and the `gh` directories, before any configuration is read. D10 needs the key path, which only the configuration gives, so the check must run after the read. Line 241 says the configuration is read next but does not say the check moves, or what a one-person instance does. Lines 78 and 242 put the key file in "the startup check". Slice 109 says the opposite: "The startup check runs before the configuration is loaded, so it cannot know the key file. The same check is made for that file in the review pass, before a key is first used" (`project-documents/user/slices/109-slice.start-squadron-reviews.md:251`). The two designs give the same check to different places. One of them must change, and the design that changes must say so.

### [CONCERN] `jobs/` does not exist when the first isolation probe runs

Line 243 says the isolation check covers the `jobs` directory. `Workspace.check_isolation` makes only the state directory before the probe (`workspace/workspace.py:101`), and the probe refuses a shared path it cannot enter (`worker_user/check_isolation.py:110-114`). `jobs/` is created per job, so from a clean start the first `watch --once` or `respond` refuses with "cannot enter". The design should make `jobs/` before the probe, as it already does for the state directory.

### [CONCERN] A `started` list comment can be left for a review no model judged

D7 (line 217) writes the comment as `started` before the model runs. D9 (line 233) counts a job at its first model call, says a failed first comment uses nothing of the day, and says the model is not called if the start cannot be written. The design does not order the comment against the count. If the comment is written and the starts file then cannot be, the comment stays `started` for a review no model saw. The review is never judged: the comment becomes "failed" after the crashed age, and the rule against judging a review twice stops the next poll from retrying it. Line 490 covers only a failed first comment. The design must choose an order and say what undoes a `started` comment when the count is refused.

### [CONCERN] `off` leaves a started round unclosed, against the architecture's crashed-round rule

Line 99 skips an `off` pull request with no further read, and line 497 says a round started under `fix` stays `started` after a switch to `off` until the setting changes again. The architecture closes a crashed round in step 2, before the refusals, and says "a later run closes it" (architecture lines 58 and 71). The measure says every round ends in a record (architecture line 84), but a `started` round on an open pull request counts as in the loop indefinitely. Bringing the design in line means one read of an `off` pull request's round record. That changes the success criterion on line 390, so the design must decide it and the architecture must say `off` is an exception, or the design changes.

### [CONCERN] The owner-skip rule is not in the architecture

Line 181 has a shared instance skip any pull request on which the owner's own instance has written a round record, until a person deletes that comment. The architecture says a shared instance "does what the owner's settings say" (architecture line 42), and nothing there excludes a pull request because another instance began it. The rule is a reasonable answer to the two-instance race in line 182, but it changes behavior for every pull request the owner has run by hand and puts a manual step on the owner. The architecture must state the rule, or the design must say it departs from line 42 and why.

### [CONCERN] The migration plan leaves out most of the existing tests that the changed signatures break

Lines 366-367 name five callers whose set-up changes (`run_round`, `read_round_context`, `Watcher`, `check_round_can_start`, `RoundRecordWriter`) and say nothing else in the tests changes. The functions D4 changes (component table, line 80) are called 80 times across 23 test files. Examples: `answered_review` (`tests/test_answered_review.py`, 10), `select_findings` and `findings` (`tests/test_findings.py`, 13), `collect_measure` (`tests/test_measure.py`, 10), `find_round_record` (`tests/test_round_record.py`, 9), `decide_watch` (`tests/test_decide_watch.py`, 5). `build_isolated_env` is called with four arguments in `tests/test_isolated_env.py`, `tests/test_process_worker.py:64`, `tests/test_worktree.py:28`, `tests/support/round_setup.py:24` and `tests/support/git_repos.py:25`. `isolated_git_config` is used in `tests/test_workspace_worker_user.py:78-137`, and `index` in `tests/test_workspace_clone.py:129-137`. New required response fields break the recorded JSON fixtures; line 411 says to re-record them, but this section does not list them. `tests/test_cli_worker_user.py:186-213` pins the exact hidden-path list. The section should list these as changes.

### [CONCERN] The interfaces the three modes need are not named

The worker row names files but not `Worker`, a Protocol (`worker/worker.py:14`) that `ProcessWorker`, `tests/support/scripted_worker.py:32` and `tests/support/dry_round_setup.py:82` implement. A read-only call with its own tools and instructions needs a change to that Protocol or a second method. `worker/child.py:38-39,111` hard-codes the tools and instructions, and `WorkerRequest` (`worker/worker_request.py:8-15`) has no field to carry them. `RoundContext.repository` is typed `RepositoryConfig` (`round_context.py:13-21`). Lines 150-159 say no settings type is invented for a mode that does not use it, but they do not say what `RoundContext` carries for `list` or `off`, or what `read_round_context` and `run_round` return. The design needs those types and signatures before the modes can be built.

### [CONCERN] The 90-day report says it reports partial results, but the existing reader refuses them

Line 262 says the shared `report` covers 90 days "since a repository's whole history can be more than a search returns", so it says so rather than failing. The existing reader does not return a partial search. It raises `HostError` when the search matches more pull requests than it read (`host/github_authored_pull_requests.py:59-63`), and reads stop at ten pages of 100 (`host/gh_calls.py:26`). A repository with more than 1,000 matches in the window would fail the whole report, and the "says so" never happens. The design should choose between refusing and reporting a flagged partial count, and say which applies to the 90-day window.

### [CONCERN] Nothing removes the model and app secrets from text that reaches errors, logs or comments

Line 198 says a token or key is never on a command line, in a log, or in an error, and line 506 tests it. The design gives no mechanism. The worker's error carries the child's stderr tail (`worker/process_worker.py:50-51`), and `report_errors` prints the error (`cli.py:85`). `gh`'s whole stderr is joined onto the first line of its error (`host/gh_calls.py:94-97`), and a hand-off writes that first line into the public round record (`round/hand_off.py:31-36`). `hand_off_reason` replaces only the state directory and home (`round/hand_off_reason.py:14-25`). Nothing replaces the values of `model_env` or the app token before the text reaches an error, a log or a comment. The design should specify replacing those literal values in every captured output before any error, log or comment is built, and the test should exercise it.

### [CONCERN] A list run skips the no-commit check the architecture requires after every worker call

Line 212 says "Setup, own review and checks do not run" for `list`. The architecture says "A check after every worker call confirms the worker made no commit" (architecture line 51), and a `list` call is a worker call. The `list` worker has no shell, so the risk is small, but the rule has no exception. The design should keep the check or name the exemption and its reason.

### [CONCERN] Proportionality: sections restate other documents or future work

Cut or shorten the following. (a) D13's "What 111 still has to change" paragraph (line 285) describes slice 111's design; keep the test on line 287 and point to slice 111. (b) The full team-file sample in API Contracts (lines 322-344) repeats the `docs/team-settings.example.toml` that line 397 and the walkthrough require; keep one. (c) D12's first bullet (line 267) restates the reference document's "Model sign-in" section; point to it. (d) Development Approach (lines 539-554) restates the task plan. (e) D6's rate arithmetic (line 207) can be one sentence with the decision.

### [NOTE] `read_open_pull_requests` reuses an existing function name

`host/github_open_pull_requests.py:23` already defines `read_open_pull_requests`, which reads the signed-in user's open pull requests, and `GitHubHost.list_open_pull_requests` wraps it. The new read returns a repository's pull requests with their settings file. Give it a different name.

### [NOTE] `list_recent_pull_requests` overlaps the existing authored-pull-request read

`list_pull_requests(host, owner, name, author)` (`host/port/host_port.py:29`, implemented at `host/github_authored_pull_requests.py:24`) already searches a repository's pull requests in any state. The new read is that search without the author filter, plus a date. Say whether it replaces the author filter and what happens to the existing call.

### [NOTE] `work-starts.json` is a second daily count, and the architecture says there is no other record of a round

`work-starts.json` holds a start for each round and each list, with kind and time. Architecture line 41 says "There is no other record of a round" and puts the daily count in slice 109's file. Slice 109 keeps its own file apart (`109-slice.start-squadron-reviews.md:163`). The starts file is a counter, not a record of a round's state. The architecture sentence should say so.

### [NOTE] Pins for `pyjwt` and `cryptography`

Both are in `uv.lock` (lines 212 and 795), so the claim holds. But `pyproject.toml` pins every dependency with `==` (lines 11-13). Give the versions as exact pins.

### [NOTE] The one-team condition on the shared model credential is not in the docs requirement

D10 (line 247) restates the architecture's condition: one team whose members trust each other, and a spending limit (architecture line 49). The documentation criterion does not require `docs/shared-instance.md` to state it, and nothing enforces a single team, since `[shared.repositories]` takes any number of repositories. Add it to the docs criterion.

### [NOTE] Failure handling for a token response that is not valid

Line 199 covers HTTP status, network errors, and the 60-second limit. It does not say what happens to a 200 response with no token or expiry, or a body that is not JSON. Say it fails the repository for this poll, as the other failed calls do.

### [NOTE] Slice 109's `issues: read` has no column in D5's table

Line 202 says slice 109 adds a row to this table for its reviews. Slice 109's D8 (`109-slice.start-squadron-reviews.md:232`) gives that row `issues: read`, but this table has no `issues` column. Add the column, or say the review row needs a permission the table does not list.

### [NOTE] The shared poll has no place for slice 109's review start

Architecture line 42 says each poll starts at most one Squadron review before the rounds. The shared poll (lines 95-103) has no such step. Excluding review starts (line 50) is fine, but the poll should mark where slice 109's step goes.

### [NOTE] Detection of changes to values read only at startup

Line 131 says a change to `[app]`, `[shared.models]` or `model_env` makes the poll fail and say to restart. It does not say how the watcher detects a change, which needs the values it started with. It also does not say why `[shared.models]` is read at startup when the team file is read on every poll.

### Run Digest

- Response length: 29261 chars
- Response is newline-free: no
- Tool calls made: 96
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 97
- Tokens — prompt / cached / cache write / completion / reasoning: 4533150 / 4250138 / 282960 / 180827 / not computed
- Duration: 748.7 s
- Cost: $0.81 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 22
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 22
- Finding-shaped matches — surviving validation: 22

## Resolution

Design revised in place on 20261230, with the architecture and slice 109's design. Each finding was checked against the code first.

- [concern] The model credential in root's environment: changed. For an app the environment of root's calls leaves out the names in `model_env` (D5), with a test line.
- [concern] The job's temporary directory: changed. `TMPDIR` names a directory in the job's home (D10), with a test line.
- [concern] The startup check's order: changed. D10 gives the order for both kinds, and slice 109's D10 points to it.
- [concern] `jobs/` at the first probe: changed. The check makes it first (D10).
- [concern] A `started` list comment with no judgment: changed. When the start cannot be counted the comment is put back and the review stays due (D7).
- [concern] `off` and a crashed round: the architecture now names it as the exception.
- [concern] The owner-skip rule: now in the architecture.
- [concern] The migration plan's tests: changed to a rule and the three places where an assertion changes. The guide asks for a rule and not a list.
- [concern] The interfaces of the three modes: changed. D3 says what each mode carries, and `Worker.call` and the request to the child get a kind (Component Structure).
- [concern] The 90-day report: changed. It fails when even that is more than a search returns (D11).
- [concern] Removing secrets from printed text: changed. The command runner replaces their values in one place (D5), with test lines.
- [concern] The no-commit check for a list: changed. It stays (D7).
- [concern] Proportionality: D6 and D12 are shorter. The rest stays: D13's last paragraph is what slice 111 is checked against, the sample file is the contract the parser is tested with, and the step order is what the tasks refer to.
- [note] The two host reads: renamed, and one of them became a parameter of the existing read.
- [note] `work-starts.json`, pins, the one-team condition in the docs, an invalid token answer, the `issues` column, slice 109's place in the poll: each has its sentence.
- [note] Values read at startup: `[shared.models]` is now read on every poll, and D1 says how a change of the other two is seen.
