---
docType: review
layer: project
reviewType: slice
slice: notice-reviews
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/103-slice.notice-reviews.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: 5e21f859c4a915a4845ce10199fbbfd272ef74bb
reviewedBlob: aceb4d163df7affc84e5707543401b1f3cddbc89
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/slices/103-slice.notice-reviews.md"
    chars: 29457
    sha256: b1c439b92f4fb514bc66ac86fae158d2b3216819b5e146ec41189a437b973b73
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 14431
    sha256: 8d1c9a1103ac60d3f40e3315d97e2f8280c80b1125ca47d3def18247eb12fa6a
    whole: true
filesRead:
  - "project-documents/user/slices/102-slice.write-the-round.md"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/target.py"
  - "src/review_agent/log_formatter.py"
  - "src/review_agent/workspace/file_operations.py"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round/answered_review.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/round/round_run.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/round_context.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/host/port/submitted_review.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/workspace/run_lock.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/round/hand_off.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/config/path.py"
  - "src/review_agent/workspace/workspace_paths.py"
  - "src/review_agent/workspace/state_dir.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/worker/process_worker.py"
  - "tests/test_cli_respond.py"
  - "src/review_agent/workspace/end_run.py"
  - "tests/test_config.py"
  - "src/review_agent/round_record/lookup.py"
  - "tests/support/recording_host.py"
  - "src/review_agent/host/github_responses/connection.py"
  - "tests/test_workspace_lock.py"
  - "tests/test_workspace_worktree.py"
  - "src/review_agent/workspace/refresh_clone.py"
  - "src/review_agent/round/answer_in_worktree.py"
  - "tests/test_github_host.py"
  - "src/review_agent/round_record/round_record.py"
  - "/Users/manta/.local/share/uv/python/cpython-3.13.17-macos-aarch64-none/lib/python3.13/shutil.py"
  - "tests/test_cli.py"
searches:
  - "list_files **/review_agent/**/*.py in ."
  - "list_files **/102-slice*.md in ."
  - "list_files **/pyproject.toml in ."
  - "list_files src/review_agent/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep class HostPort|class SubmittedReview|def answered_review|def is_unrecorded_review|def check_round_can_start|def run_round|def read_round_context|def read_reviews|def render_respond_report|def last_round|def run_lock|class RunLock|def read_findings|class RoundRun|class RoundContext|class Worker\\b|cla\u2026 in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep class \\w+.*:|def read_reviews|def read_review_threads in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep KeyboardInterrupt|SIGTERM|SIGINT|signal in /Users/manta/source/repos/manta/agent-kit"
  - "grep remove_tree|rmtree in /Users/manta/source/repos/manta/agent-kit"
  - "grep requires-python|^version|squadron|onerror|onexc in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep \\[tool\\.pyright\\]|pythonVersion|typeCheckingMode|\\[tool\\.ruff|target-version|select in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep chmod|0o555|0o500|S_IRUSR|a-w|remove_tree|cannot remove|OneLineFormatter|log_formatter in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep lookup_repository|repository_key|Config\\(|Config\\.model_validate|extra|def test_.*help|app\\.registered|commands in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep has no section|no section|RepositoryNotConfigured|repository_key|\\[watch\\]|poll_seconds|\"watch\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files project-documents/user/slices/* in ."
  - "grep ^def |^class |^    def run\\(|^async def |^[A-Z_]+ =  in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round"
  - "grep KeyboardInterrupt|SIGTERM|signal\\.|SIGINT in /Users/manta/source/repos/manta/agent-kit"
  - "grep remove_tree|rmtree in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep def read_round_context|def read_reviews|def read_findings|class RoundContext|class RoundRecordLookup|def read_round_record|round_record=|error= in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep class .*Error\\(|class ReviewAgentError in /Users/manta/source/repos/manta/agent-kit/src/review_agent/errors.py"
  - "grep def parse_pull_request_url|def lookup_repository|def config_path|def state_dir|def render_respond_report|class PullRequestRef in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep has no section|cannot remove|PermissionError|chmod|0o555|555|a-w|read-only|readonly|read only in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep commands|--help|registered_commands|app\\.registered|\"respond\"|\"findings\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep OneLineFormatter|_set_up_logging|_log_handler|LOGGER_NAME|_show_progress|setLevel in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep watch|OpenPullRequest|open_pull_request|list_open|WatchAction|PollResult|Watcher in /Users/manta/source/repos/manta/agent-kit"
  - "grep HostPort|extra|unknown key|forbid|top-level|requires-python|OneLine|formatter in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/*100-slices* in ."
  - "grep 103|watch|Ctrl-C|KeyboardInterrupt|D8|crashed|hand-off|handed|HostPort|list_open|run lock|run_lock in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep read_reviews|read_review_threads|REVIEWS_QUERY|THREADS|read_comments|MAX_PAGES|fixtures/github|load_fixture|def test_ in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \"login\"|\"url\"|\"name\" in /Users/manta/source/repos/manta/agent-kit/tests/fixtures/github/pull-request.json"
  - "grep def read_reviews|def read_branch_head in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/lib/python3.1[23]/shutil.py in /Users/manta/.local/share/uv/python"
  - "list_files **/shutil.py in /Users/manta/source/repos/manta/agent-kit/.venv"
  - "grep onexc\\(|def _rmtree_safe_fd|def rmtree|def _rmtree_unsafe|onexc\\(os\\. in /Users/manta/.local/share/uv/python/cpython-3.13.17-macos-aarch64-none/lib/python3.13/shutil.py"
  - "grep def unanswered_findings|def select_findings|last|operator in /Users/manta/source/repos/manta/agent-kit/src/review_agent/findings"
  - "grep def needs_rules_read|def decide_review_request|COPILOT_REVIEWER|request_review_from in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/review_request.py"
  - "grep repositories\\.\"|no section|RepositoryNotConfiguredError in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\[tool\\.(ruff|pyright|pytest)|pyright|addopts|testpaths|norecursedirs|ignore in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep \"login\": ?\"[^\"]*\" in /Users/manta/source/repos/manta/agent-kit/tests/fixtures/github"
  - "grep recorded|sanitiz|redact|anonymi|octocat|placeholder in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
turns: 121
promptTokens: 4552690
cachedTokens: 4114630
cacheWriteTokens: 437982
completionTokens: 338806
durationSeconds: 1486.0
costUsd: 1.207267
runId: run-20261130-p4-5660e383
squadronVersion: 0.24.44
findings:
  - id: F001
    severity: concern
    category: integration
    summary: "The D3 gate blocks the end rule that slice 104 is assigned"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:178-181"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F002
    severity: concern
    category: state-consistency
    summary: "A decision made before a person's run can start a round on a pull request that was just handed off"
    location: "src/review_agent/round/check_round_can_start.py:52-70"
  - id: F003
    severity: concern
    category: under-specification
    summary: "The poll's sleep has no interval when the configuration is invalid or `[watch]` is removed mid-run"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:203"
  - id: F004
    severity: concern
    category: error-handling
    summary: "A round killed after the remote accepted its push is closed without the pushed commit"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:207"
  - id: F005
    severity: concern
    category: state-consistency
    summary: "A crashed round on a pull request closed after the kill is never closed by the watcher"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:207"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F006
    severity: concern
    category: walkthrough
    summary: "Walkthrough step 4 cannot run as written"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:356-362"
  - id: F007
    severity: concern
    category: walkthrough
    summary: "The poll after a round prints a `settled:` line, which the walkthrough says it does not"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:362"
  - id: F008
    severity: concern
    category: walkthrough
    summary: "Walkthrough steps 5 and 7 cannot run as written"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:368-369"
  - id: F009
    severity: concern
    category: correctness
    summary: "The gate keys on `updated_at` alone, so configuration and record changes never reach a settled pull request"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:180"
  - id: F010
    severity: concern
    category: correctness
    summary: "The trigger is \"a review the record does not name,\" not the architecture's \"newer than the review named\""
    location: "project-documents/user/slices/103-slice.notice-reviews.md:167"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F011
    severity: concern
    category: correctness
    summary: "An approval or comment-only review from an allowed reviewer uses a round of the limit"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:171"
  - id: F012
    severity: concern
    category: error-handling
    summary: "A transient rules-read failure hands the pull request off, and the watcher never retries it"
    location: "src/review_agent/round/answer_in_worktree.py:55-83"
  - id: F013
    severity: concern
    category: error-handling
    summary: "The D6 retry calls the failed function with only the path, which fails for `os.open`"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:212"
  - id: F014
    severity: concern
    category: testing
    summary: "The hand-off-write-failure path breaks the invariant the test at line 321 requires"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:321"
  - id: F015
    severity: concern
    category: operations
    summary: "The walkthrough runs the watcher against the operator's whole configuration"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:330"
  - id: F016
    severity: concern
    category: testing
    summary: "The SIGTERM handler is promised to slice 105 but has no test"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:207"
  - id: F017
    severity: concern
    category: testing
    summary: "The recording host cannot express the watcher's multi-pull-request tests"
    location: "tests/support/recording_host.py:69-88"
  - id: F018
    severity: concern
    category: proportionality
    summary: "Proportionality: ten new modules and a custom formatter for a 3/5 slice"
    location: "project-documents/user/slices/103-slice.notice-reviews.md#component-structure"
  - id: F019
    severity: concern
    category: integration
    summary: "Slice 105's removability requirement is not in its plan entry and has no mechanism"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:216"
  - id: F020
    severity: note
    category: state-consistency
    summary: "\"Every RUN that returns without raising changes the record\" is false when the hand-off write fails"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:172"
  - id: F021
    severity: note
    category: under-specification
    summary: "No component enforces the \"no repository configured\" `ConfigError`"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:397"
  - id: F022
    severity: note
    category: error-handling
    summary: "The listing's 10-page bound applies to all of the operator's open pull requests"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:154"
  - id: F023
    severity: note
    category: state-consistency
    summary: "The gate's key has one-second resolution"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:180"
  - id: F024
    severity: note
    category: documentation
    summary: "D1 says the architecture is still to be edited, and the slice plan still says \"each configured repository\""
    location: "project-documents/user/slices/103-slice.notice-reviews.md:155"
    conflictsWith: "project-documents/user/architecture/100-slices.review-loop.md"
  - id: F025
    severity: note
    category: proportionality
    summary: "Proportionality: cut candidates"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:285"
  - id: F026
    severity: note
    category: testing
    summary: "The SIGTERM handler has no test line, and its exit code is unstated"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:207"
  - id: F027
    severity: note
    category: error-handling
    summary: "The per-pull-request catch is not a process-boundary handler"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:187"
  - id: F028
    severity: note
    category: walkthrough
    summary: "The walkthrough header misstates which steps write or spend"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:330"
  - id: F029
    severity: note
    category: architecture-boundary
    summary: "Draft pull requests are acted on"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:154"
  - id: F030
    severity: note
    category: state-consistency
    summary: "Every review with nothing to answer uses a round"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:168"
  - id: F031
    severity: pass
    category: existing-code
    summary: "Existing-code claims checked"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:78-96"
  - id: F032
    severity: note
    category: correctness
    summary: "The gate's same-second timestamps can miss a review"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:178"
  - id: F033
    severity: note
    category: correctness
    summary: "The lock-wait claim is inaccurate, but the race is narrow"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:208"
  - id: F034
    severity: note
    category: error-handling
    summary: "The listing is capped at 1,000 pull requests per host, and the cap fails the whole host every poll"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:154"
  - id: F035
    severity: note
    category: state
    summary: "A crashed round on a pull request that closed is never closed by the watcher"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:154"
  - id: F036
    severity: note
    category: correctness
    summary: "Row 2 returns `LOOK_AGAIN` for a closed or forked pull request with a young started round"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:164"
  - id: F037
    severity: note
    category: documentation
    summary: "Explanation lines for rows 1, 2 and 5 are not specified"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:174"
  - id: F038
    severity: note
    category: design-detail
    summary: "The \"no repository configured\" check has no named enforcer"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:282"
  - id: F039
    severity: note
    category: compatibility
    summary: "Lowercasing in `repository_key` changes the not-configured message for mixed-case URLs"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:281"
  - id: F040
    severity: note
    category: error-handling
    summary: "`poll_seconds` source when the configuration is invalid"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:203"
  - id: F041
    severity: note
    category: design-detail
    summary: "The listing helper needs the runner and page size, which `GitHubHost` keeps private"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:112"
  - id: F042
    severity: note
    category: privacy
    summary: "The listing fixture would hold the operator's own data in a repository that goes public"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:318"
  - id: F043
    severity: note
    category: testing
    summary: "The mode-555 `remove_tree` tests pass without the fix when run as root"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:319"
  - id: F044
    severity: note
    category: documentation
    summary: "D6 misstates the blast radius of a failed worktree removal and omits one removal"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:214"
  - id: F045
    severity: note
    category: testing
    summary: "Walkthrough step 3 expects every older pull request to show `settled:`"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:354"
---

# Review: slice — slice 103

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 20 findings | $0.5276 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 28 findings | $0.6777 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 22 → 19 findings | $0.0020 |

## Findings

### [CONCERN] The D3 gate blocks the end rule that slice 104 is assigned

D3 says a pull request found `SETTLED` is not read again until its `updated_at` changes, and nothing else is remembered. The architecture's End Rule (arch line 76) says that after the last round the pull request "waits for the host's checks. The watcher applies the rule on a later poll." A pull request at its round limit, or with its last round finished and every review named, is `SETTLED` (rows 3 and 5, lines 165 and 167). It is then remembered and not read again. The design does not say that a check finishing changes `updatedAt`. Line 291 defers the question to slice 104, but the gate that causes the conflict is slice 103's. Slice 104's plan entry (slice plan line 22) says the end rule is "applied by the watcher". As written, 103 ships a gate that 104 cannot use without changing 103. Decide it in 103: either exempt pull requests at a finished last round or at the limit from the gate, or drop the gate for 103. If the gate is kept, state the host-call cost per poll so the choice can be checked.

Also raised in run 2: "The gate blocks the end rule's later-poll check that the architecture requires" (project-documents/user/slices/103-slice.notice-reviews.md:291)

Reviewer: haiku-xhigh, run 1

### [CONCERN] A decision made before a person's run can start a round on a pull request that was just handed off

Line 142 says `run_round` "makes its own checks", so a change between examination and the run is "handled by run_round as it is for a run by hand." The code does not do that for the hand-off rule. `check_round_can_start` refuses only a started round, a closed pull request, a fork, missing push permission, and the limit. It does not refuse a `handed_to_person` last round. Sequence: the watcher examines pull request A and gets `RUN`. A person's `respond A` then runs under the lock, hands off, and releases it. The watcher's `run_round(A)` takes the lock, the check passes because rounds are under the limit, and round 3 starts on a hand-off. This breaks row 4 (line 166) and the success criterion at line 306, "whatever reviews arrive." The window is narrow, but the design says it is covered. Fix: give `run_round` a watcher mode that refuses `handed_to_person` as row 4 does, or have the watcher run `decide_watch` again under the lock.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The poll's sleep has no interval when the configuration is invalid or `[watch]` is removed mid-run

Line 203 says the configuration is loaded again at each poll, so an edit takes effect, and "a file that became invalid fails that poll only." The loop (line 204) is "poll, sleep `poll_seconds`, repeat." But `Watcher.poll()` returns only `PollResult` (line 274), so `watch` needs a separate load to get `poll_seconds` before each sleep. The design does not say which interval is used when that load fails, or what happens when `[watch]` is gone at a later poll. Editing the file while the watcher runs is an explicit feature, and a typo is normal use. Fix: state that the sleep uses the `poll_seconds` from the last configuration that loaded, that a changed value is logged, and that a missing `[watch]` at a later poll is a failed poll.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A round killed after the remote accepted its push is closed without the pushed commit

Line 207 says a round killed during its run "stays started and a later poll closes it as crashed." The closure is slice 102's `close_crashed_round` (`src/review_agent/round/short_runs.py:16-23`). It writes the started round as handed to a person with `head_after` unchanged, and nothing reads the branch head. If SIGTERM arrives after the remote branch accepts the push but before the `head_after` write (102 Data Flow 11.4 and 11.5), the closed record names no pushed commit. The architecture's record holds "the head before and after" (arch line 39). SIGTERM is the normal stop path for slice 105, so this closure is automatic. Fix: when closing a crashed round, read the branch head once and set `head_after` when it differs from `head_before`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A crashed round on a pull request closed after the kill is never closed by the watcher

Line 207 says "a later poll closes it." But D1 lists only `states: OPEN` (line 154, and the query at line 85). A pull request closed after its round was killed is never listed again, so no poll closes its started record. The architecture says a crashed round "is closed even when the pull request has since closed" (arch line 55), and that every round ends in a record (arch line 81). Only a person's `respond` closes it, because `check_round_can_start` returns the crashed round before it refuses a closed pull request (lines 54-59). Either state this as a known gap that leaves the measure incomplete, or list recently closed pull requests whose last round is `started`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Walkthrough step 4 cannot run as written

Step 4 expects a full round on `{pr1}`. Slice 102's walkthrough leaves the scratch section with `request_review_from = "@copilot"` (102 doc lines 556-578). Its ruleset was deleted and, on this account, GitHub drops the request. Step 2 here only adds `[watch]`. With `request_review_from` still set, round 1 pushes, `decide_review_request` row 8 requests `@copilot`, GitHub drops it, and the round ends as a hand-off. The step expects `finished`. Fix: add a step-2 precondition that removes `request_review_from` from the scratch section, and restore it at the end.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The poll after a round prints a `settled:` line, which the walkthrough says it does not

Data Flow 4.5 (line 138) says a round remembers nothing, so "the next poll examines the pull request once more and finds it settled." D7 (line 232) prints one line per examined pull request. The poll after the round therefore prints one `settled:` line for `{pr1}`. Line 362 says "The next polls print nothing." Fix: "the next poll prints one `settled:` line for `{pr1}`, and later polls print nothing."

Also raised in run 2: "Walkthrough step 4 expects no output after the first poll, but D2 makes the next poll print a line" (project-documents/user/slices/103-slice.notice-reviews.md:362)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Walkthrough steps 5 and 7 cannot run as written

Step 7 runs `respond {pr1} --dry-run` "on a pull request with an open finding." After steps 4 to 6 none is expected to have one: `{pr1}` and `{pr2}` are answered in step 4, and `{pr3}` is answered in step 6. A dry run with no finding returns at nothing-to-answer (`src/review_agent/round/run_round.py:105-110`), before the worktree is opened, so the removal check passes without exercising D6. Step 5 also runs `watch --once` straight after opening `{pr3}`, without the wait for the workflow's review that step 3 has. The review may not be there yet, and the expected hand-off would not happen. Fix: name a pull request left with an open finding for step 7, and add the wait to step 5.

Also raised in run 2: "Walkthrough step 7 can pass without exercising D6" (project-documents/user/slices/103-slice.notice-reviews.md:368)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The gate keys on `updated_at` alone, so configuration and record changes never reach a settled pull request

D3 says the gate "rests on one fact about the host" (line 180). The gate (line 134) skips any pull request remembered as `SETTLED` while its listed `updated_at` is unchanged, whatever settled it. Several causes change without moving `updatedAt`: edits to the repository section (`reviewers`, `round_limit`), a repaired or deleted record comment (row 3's record error, `check_round_can_start.py:48-51`), and the operator's permission on the repository (row 3). Those pull requests are not examined again until a review, push or comment moves `updatedAt`. D5 (line 203) promises the opposite: "the configuration is loaded again at each poll, so an edit takes effect without a restart." An operator who raises `round_limit` on a pull request at its limit, or adds a reviewer whose review is already on the pull request, sees nothing happen. Either the gate must fingerprint the settings and the record, or line 203 must say what the gate lets through.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The trigger is "a review the record does not name," not the architecture's "newer than the review named"

Architecture Subsystem 8 (line 40) defines the trigger as allowed reviews "newer than the review named in the round record." Rows 5 and 6 use `is_unrecorded_review` (`round/record_facts.py:21-28`), which compares ids, not times. The two differ when the named review is no longer the newest allowed one, which happens when the operator removes a reviewer. `answered_review` then returns an older review by a remaining reviewer, the ids differ, and row 6 starts a round on a review that is older than the one already answered. That is an unattended write triggered by a configuration edit. Compare times in `decide_watch`, or state the difference and its consequence.

Reviewer: haiku-xhigh, run 2

### [CONCERN] An approval or comment-only review from an allowed reviewer uses a round of the limit

The trigger is any submitted review by an allowed reviewer. `SubmittedReview` has no state or body (`host/port/submitted_review.py:9-15`). A review with no unresolved thread goes through `run_round` to `record_nothing_to_answer` (`round/short_runs.py:26-42`), which writes a `finished` round. `check_round_can_start` counts every round against `round_limit` (lines 66-69), and slice 102 line 216 says so. In normal use, a human approval or summary-only review is routine. Each one writes a record comment and spends a round. After `round_limit` of them, row 3 stops the watcher from answering reviews that carry findings, and nothing tells the operator why. The dry run's `would run:` line does not say that a round will be written. Test line 383 accepts the behaviour without naming the cost. Decide whether such reviews count, and state it.

Reviewer: haiku-xhigh, run 2

### [CONCERN] A transient rules-read failure hands the pull request off, and the watcher never retries it

Line 172 says a `RUN` whose `run_round` raised is "decided again on the next poll, as the architecture says of a host or runner error." That holds for errors `run_round` raises. For a Copilot section with `request_review` unset, `answer_in_worktree` reads the base branch's rules inside its `try` (line 56, `read_brings_review`, `round/review_request.py:46-52`). A `HostError` there is caught at lines 77-83, recorded as a hand-off, and carried in `failure`, not raised. The watcher then never returns to the pull request (row 4), and one failed `gh api` read ends its automation and spends a round. Slice 102 says this is intended (`project-documents/user/slices/102-slice.write-the-round.md:310`), but that contradicts its line 149 and the architecture's rule that a host error before step 5 is raised without a record. Move the read out of the `try`, or state that a carried failure is final and what it costs.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The D6 retry calls the failed function with only the path, which fails for `os.open`

D6 says the handler "calls the failed function again." CPython 3.13's fd-based `rmtree` reports a subdirectory it cannot open as `onexc(os.open, path, err)` (`shutil.py:669-671, 705-707`), and `os.close` the same way (line 773). `os.open(path)` without flags raises `TypeError`. `remove_tree`'s handler catches only `OSError` (`workspace/file_operations.py:31`), so the `TypeError` escapes and ends the process (line 188). This is a directory the owner cannot read (mode 000 or 333), which D6's list of permissions says it covers. The Test Cases use only mode 555 (line 399). Call `os.open(path, os.O_RDONLY | os.O_NONBLOCK)`, or retry only `os.unlink`, `os.rmdir`, `os.scandir` and `os.lstat`, and add a mode-000 test line.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The hand-off-write-failure path breaks the invariant the test at line 321 requires

Line 321 requires that after each non-raising `RUN`, `decide_watch` gives `SETTLED`, and line 172 says every such `RUN` makes that true. When the hand-off write fails after the started record, slice 102 logs the error, keeps the round `started`, and returns the round's own error in `failure` (`round/hand_off.py:35-41`, `answer_in_worktree.py:83-84`; slice 102 line 606). The `RUN` does not raise, the record stays `started`, and the next decision is `LOOK_AGAIN` until the round ages, when `RUN` closes it. That is correct, but the test as written fails on it. Restate the invariant with this exception and add a Test Case line for it.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The walkthrough runs the watcher against the operator's whole configuration

The header says steps 3 to 6 "write to `{name}`," and the operator copies `config.toml`. Step 2 adds `[watch]` to the operator's real file, and step 4 runs `watch` without `--once`. The loop acts on every open pull request of the operator's in every configured repository (line 131). A real pull request with an unanswered review from an allowed reviewer gets a round: a push, replies, resolves, a review request and model spend in repositories other than the scratch one. No step reduces the file to the scratch section. The header also says step 3 "spend[s] on the model," but step 3 is a dry run that starts no model (line 206). Add a step that keeps only the `{name}` section while steps 4 to 6 run, and fix the header.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The SIGTERM handler is promised to slice 105 but has no test

Line 207 says `watch` installs a SIGTERM handler that raises `KeyboardInterrupt`, and line 292 has slice 105 rely on "it stops on `SIGTERM`." No Test Cases line (372-401), Technical Requirements line (314-321) or walkthrough step exercises it. Line 370 covers the crash path "with the fixed clock," which does not run the signal. A container stop sends SIGTERM in normal operation, so this path needs a test: SIGTERM during a round raises `KeyboardInterrupt` through `run_round`, the record stays `started`, the worktree is removed, and the lock is free. State where the handler is installed, so the test can call it.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The recording host cannot express the watcher's multi-pull-request tests

Line 124 says the tests use "slice 102's recording host with the listing added." That host holds one `pull_request`, one `comments` list, one `threads` list and one `reviews` list (lines 77-81), and `read_pull_request(ref)` ignores `ref` (lines 112-113). The Test Cases need two pull requests in one poll (line 388), a listing that fails for one of two hosts (line 392), and a pull request that closes between polls (line 393). Add per-URL state, and add the listing to `HostMethod` (lines 23-37) so failures can be injected (lines 90-99). Name the change in the seam paragraph.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Proportionality: ten new modules and a custom formatter for a 3/5 slice

Cuts, in order of size:
- Fold `watch/examine.py` into `watcher.py`. It is four calls.
- Fold `watch/poll_result.py` into `watcher.py`, and `watch/watch_action.py` and `watch/watch_decision.py` into `decide_watch.py`. Ten new modules is more than the watcher needs.
- Replace the UTC formatter (line 233) with a `OneLineFormatter` subclass that prefixes the time, rather than a new formatter and a `watch`-only setup path.
- Delete the "Special Considerations" restatement of the architecture (lines 421-422).
- `watch --dry-run` is not in the architecture or the plan entry for 103. It serves the walkthrough; if the PM does not want it, remove it with its tests (lines 308, 396) and walkthrough steps 3 and 6.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Slice 105's removability requirement is not in its plan entry and has no mechanism

Line 216 requires slice 105 to "keep the worktree removable by the operator's user," because with a second user the operator cannot change the worker's files' permissions. The slice plan's entry for 105 (`project-documents/user/architecture/100-slices.review-loop.md:23`) does not mention this. The design gives no mechanism either: the handler in D6 cannot change permissions it does not own. In the container, every run that leaves a read-only directory hands off, and the watcher never retries. Either give 105 a mechanism (for example, the worker's tree owned by the operator, or review-agent removing as the worker's user), or record it as a known limit of the container.

Reviewer: haiku-xhigh, run 2

### [NOTE] "Every RUN that returns without raising changes the record" is false when the hand-off write fails

`record_hand_off` puts a failed write into `written.record_error` and returns without raising (`src/review_agent/round/hand_off.py:37-41`). `run_round` then returns with `failure` set and the record unchanged. With a `FindingError` before the round starts, the next decision is `RUN` again, not `SETTLED`. With a failed hand-off after `started`, it is `LOOK_AGAIN` until the age passes. Retrying is probably right, but line 172 and the test at line 321 ("after each non-raising RUN ... gives SETTLED") fail on this path. State the exception.

Reviewer: haiku-xhigh, run 1

### [NOTE] No component enforces the "no repository configured" `ConfigError`

The test case at line 397 requires `ConfigError` for `watch` with no repository configured. `Config.repositories` is a plain dict (`src/review_agent/config/config.py:23`), so an empty `[repositories]` loads. `require_watch` is described (line 282) as checking only `[watch]`. Nothing else raises the error, so the watcher would run doing nothing. Name where the check lives.

Reviewer: haiku-xhigh, run 1

### [NOTE] The listing's 10-page bound applies to all of the operator's open pull requests

The listing covers every open pull request the operator has on the host, not only configured repositories. "Paged as the other lists are" means `read_pages` (`src/review_agent/host/gh_calls.py:21`, `:83-100`). More than 10 pages, or 1000 nodes, raises `HostError`, and the whole host then drops out of every poll with the same error. D1 argues the single listing avoids the cost of large repositories, but the bound now applies to the operator's total. This is probably rare, but the design should say what happens past the bound.

Reviewer: haiku-xhigh, run 1

### [NOTE] The gate's key has one-second resolution

D3 rests on "a submitted review changes `updatedAt`." `updatedAt` is given to the second (the design's own data at line 93 is in seconds). A review submitted in the same second as the update the watcher already settled on leaves the value unchanged, so it is not read until the next change. This is rare, since reviews usually follow a push by tens of seconds. The decision should state the granularity.

Reviewer: haiku-xhigh, run 1

### [NOTE] D1 says the architecture is still to be edited, and the slice plan still says "each configured repository"

The architecture already says "once per host ... (slice 103, D1)" (arch line 40), so "is edited to say so" is stale. Slice plan entry 103 (plan line 21) still says the watcher "polls each configured repository." Update the plan's wording, or note the change.

Reviewer: haiku-xhigh, run 1

### [NOTE] Proportionality: cut candidates

The size fits effort 3/5. Two pieces can go. First, `PollResult.examined` and `rounds` (line 285) are used by no output, test, or walkthrough step; keep `failed` for `--once`. Second, the UTC-prefixed formatter used by `watch` only (lines 122 and 233) is a second log path for one command, and the stdout lines already carry the time. Either apply one formatter to every command or leave the logs as they are. If the formatter stays, the design must say where `watch` swaps it: `cli.py:52-62` installs the handler for every command before the command runs. The gate (D3) is the heaviest mechanism, but cutting it should follow the call-count figure asked for in the first CONCERN.

Reviewer: haiku-xhigh, run 1

### [NOTE] The SIGTERM handler has no test line, and its exit code is unstated

D5 installs a SIGTERM handler that raises `KeyboardInterrupt`. `respond` already maps that to exit 130 (`tests/test_cli_respond.py:255-263` tests the `KeyboardInterrupt` path, not SIGTERM). Neither the Test Cases nor the Success Criteria cover the handler, and slice 105's container will see exit 130 on every stop. Add a test line and state the exit code.

Reviewer: haiku-xhigh, run 1

### [NOTE] The per-pull-request catch is not a process-boundary handler

D4 calls the catch in `Watcher.poll` "of the same kind as slice 102's D8." But 102's handler carries the error to its caller, which raises it (`src/review_agent/cli.py:131-132`), and 103's does not re-raise. The project's exception rule allows a handler that does not re-raise only at a process boundary, or for a specific exception with a stated reason. `ReviewAgentError` is the base class, and `poll` runs per pull request, not at the loop's top level. Say that the handler is the loop's top-level handler, or give the reason explicitly.

Reviewer: haiku-xhigh, run 1

### [NOTE] The walkthrough header misstates which steps write or spend

"Steps 3 to 6 write to `{name}` and spend on the model." Step 3 is a `watch --dry-run`, which writes nothing and spends nothing. Step 7 is a `respond --dry-run` that runs the worker (so it spends) and writes nothing. Correct the header.

Reviewer: haiku-xhigh, run 1

### [NOTE] Draft pull requests are acted on

`viewer.pullRequests(states: OPEN)` includes drafts, and the design has no draft filter. `PullRequest.is_draft` exists (`src/review_agent/host/port/pull_request.py:27`). The watcher would push fix commits to a draft its author is still working on, and that can make the author's next push non-fast-forward. Decide whether drafts are in scope.

Reviewer: haiku-xhigh, run 1

### [NOTE] Every review with nothing to answer uses a round

Row 6 makes every unrecorded review a `RUN`. A review with nothing left to answer is recorded as a finished round (102 D3), and every round counts toward `round_limit` (`check_round_can_start.py:66-67`). Re-reviews after the operator's fixes will often be like that, so the limit can run out before the real fixes do. The architecture accepts this (arch line 81). State that it is intended, or count only rounds with a verdict.

Reviewer: haiku-xhigh, run 1

### [PASS] Existing-code claims checked

Verified: the `check_round_can_start` order (the crashed round is returned before the pull-request refusals, and the started and limit refusals come after); `answered_review`, `is_unrecorded_review`, `last_round`, `read_round_context`, `read_findings`, `run_round` and `RoundRun.failure`; the run lock, which is non-blocking and raises `WorkspaceError`; the `lookup_repository` key; `Config`'s `extra="forbid"`; `OneLineFormatter`; `remove_tree`'s six call sites (`workspace/workspace.py:117,150,181`, `refresh_clone.py:80`, `end_run.py:43-44`); `requires-python >= 3.12`, so `onexc` is available. No existing test pins the old `remove_tree` failure. The existing `RepositoryNotConfiguredError` test (`tests/test_config.py:56-63`) uses a lowercase key, so the refactor keeps it passing. `github.py` is 291 lines, as the design says.

Reviewer: haiku-xhigh, run 1

### [NOTE] The gate's same-second timestamps can miss a review

The gate remembers the listing's `updated_at` (line 178). GitHub reports `updatedAt` to the second. A review that lands after the examination, in the same second as the last update the listing showed, leaves `updatedAt` unchanged, so the review is skipped until some other activity changes it. The window is narrow. Also, line 93 shows only that `updatedAt` is never earlier than the last review's `submittedAt`. It does not show that a review moves `updatedAt`, which is the fact the design relies on. Walkthrough step 4 is the right check, so cite it as the evidence. A fix: remember a pull request as settled only when its `updated_at` is at least a second older than the examination's start.

Reviewer: haiku-xhigh, run 2

### [NOTE] The lock-wait claim is inaccurate, but the race is narrow

Line 208 says the second watcher's run "finds the review already named," and line 142 says a change between examination and run is "handled by `run_round` as it is for a run by hand." The lock is non-blocking (`workspace/run_lock.py:38-43`), so a second run fails fast, and examination and `run_round` run back to back. The claim holds only in the window between examination and the lock. Within that window, `run_round` starts a round whenever findings are unanswered, whatever the record names (`round/run_round.py:105-113`). A thread stays unanswered when the round that failed never replied (`findings/finding.py:14`). Correct the claim, or re-check the decision under the lock.

Reviewer: haiku-xhigh, run 2

### [NOTE] The listing is capped at 1,000 pull requests per host, and the cap fails the whole host every poll

D1 says one read per host avoids listing a repository with thousands of open pull requests. The listing is per operator across all repositories on the host, and `read_pages` stops after ten pages with a `HostError` (`host/gh_calls.py:21, 83-100`). An operator with more than 1,000 open pull requests on a host gets the same error for that host every poll, and nothing on it is examined. For one person this is not normal use, so name the bound and the expected behavior.

Reviewer: haiku-xhigh, run 2

### [NOTE] A crashed round on a pull request that closed is never closed by the watcher

The listing returns open pull requests only. A started record whose pull request closed after a crash is never examined again by the watcher. Architecture Data Flow step 2 says the crashed round is closed "even when the pull request has since closed" (architecture line 55), and only a person's `respond` does that. The state ends with a command, not by editing files. Say so in D1 or D2, and let slice 104's measure count such a record.

Reviewer: haiku-xhigh, run 2

### [NOTE] Row 2 returns `LOOK_AGAIN` for a closed or forked pull request with a young started round

`check_round_can_start` runs `_check_pull_request` (line 59) before it raises for a started round (lines 60-65). For a fork, a closed pull request, or one without push permission, with a young started round, the refusal is the pull request's, but row 2 is tested first. Row 2's rationale ("only time changes this") does not hold for those causes. The outcome is correct but costs four calls per poll until the round ages. Reorder the rows or correct the rationale.

Reviewer: haiku-xhigh, run 2

### [NOTE] Explanation lines for rows 1, 2 and 5 are not specified

Line 174 names the explanation for rows 3, 4 and 6. Rows 1, 2 and 5 have none. Row 5 is the commonest `SETTLED`, and walkthrough step 6 (line 366) expects "no new review as the cause," which the text does not define. Name the wording for each row.

Reviewer: haiku-xhigh, run 2

### [NOTE] The "no repository configured" check has no named enforcer

Line 203 and Test Case line 397 require a `ConfigError` when no repository is configured. `require_watch` (line 282) checks only `[watch]`, and `Config.repositories` accepts an empty table (`config/config.py:23`). Name the function that raises it.

Reviewer: haiku-xhigh, run 2

### [NOTE] Lowercasing in `repository_key` changes the not-configured message for mixed-case URLs

`lookup_repository` builds its message from the key as written (`config/load.py:56-61`). Moving the key into a lowercasing `repository_key` makes the message lowercase for a mixed-case URL. No existing test uses mixed case (`tests/test_config.py:59-63`, `tests/test_cli.py:84-90`), so nothing breaks, but Integration Points (line 297) does not list the change.

Reviewer: haiku-xhigh, run 2

### [NOTE] `poll_seconds` source when the configuration is invalid

The loop sleeps `poll_seconds` (line 204), and the configuration is reloaded at each poll (line 203). The design does not say which value the sleep uses when a reload fails or the `[watch]` table is removed mid-run. Keeping the last value silently would break the rule against silent fallback values. Either log that the last value is in use, or end the loop.

Reviewer: haiku-xhigh, run 2

### [NOTE] The listing helper needs the runner and page size, which `GitHubHost` keeps private

`github_open_pull_requests.py` holds the paging and mapping, outside `GitHubHost` (line 112). The call helpers it needs (`host/github.py:264-279`) are private methods. Name whether the module takes the runner and page size, so `read_response` and `gh_env()` are not copied. The `data is None` case also needs a `HostError`, as `identify_operator` gives (`host/github.py:86-87`).

Reviewer: haiku-xhigh, run 2

### [NOTE] The listing fixture would hold the operator's own data in a repository that goes public

`viewer.pullRequests` returns the operator's login and pull request URLs. The design says "a fixture recorded from github.com" and does not say it is sanitized. Existing fixtures use other users' public logins (`tests/fixtures/github/reviews.json`), and `addComment.json` uses the placeholder `operator-login`. Slice 106 makes the repository public (`project-documents/user/architecture/100-slices.review-loop.md:26`). Use the placeholder for the operator's login and a synthetic URL, and say so.

Reviewer: haiku-xhigh, run 2

### [NOTE] The mode-555 `remove_tree` tests pass without the fix when run as root

Mode 555 blocks removal only for a non-root owner. The existing `tests/test_workspace_lock.py:159-174` already depends on a non-root user. Say in the test list that these tests must run as the operator's user, and fail rather than pass when run as root.

Reviewer: haiku-xhigh, run 2

### [NOTE] D6 misstates the blast radius of a failed worktree removal and omits one removal

"Other pull requests of the same repository meet the same path" holds for the clone, which is one per repository (`workspace/workspace_paths.py:38-45`). The worktree is per pull request (`workspace_paths.py:58-68`), so a worktree failure affects only that pull request. Line 213 also lists four removals, but `workspace/workspace.py:117` removes `gh_config_dir` through `remove_tree` as well. The fix is the same for all of them; the description of who is affected is not.

Reviewer: haiku-xhigh, run 2

### [NOTE] Walkthrough step 3 expects every older pull request to show `settled:`

The expectation holds only if no older open pull request in a configured repository has an unrecorded review from an allowed reviewer. The scratch repository holds pull requests from slice 102's walkthrough, and one may still be due, which makes a `would run:` line and fails the step. Say the expected line is `settled:` or `would run:`, and name the pull requests the step expects.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 31549 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 121
- Tokens — prompt / cached / cache write / completion / reasoning: 4552690 / 4114630 / 437982 / 338806 / not computed
- Duration: 1486.0 s
- Cost: $1.21
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

Resolved 20261130 in `project-documents/user/slices/103-slice.notice-reviews.md`, with two edits to `project-documents/user/architecture/100-slices.review-loop.md`. Findings are listed in the order of the frontmatter.

- F001 [concern] The D3 gate blocks the end rule: **decided.** The gate is removed. D3 now says every listed pull request is examined on every poll and states the cost (four host calls per pull request per poll, against 5,000 an hour). `updated_at` is gone from the listing, and Provides to 104 no longer hands the question on.
- F002 [concern] A decision made before a person's run can start a round on a hand-off: **decided.** The watcher's two refusals move into `check_unattended_round`, which `decide_watch` calls and which `run_round` calls under the run lock when its new keyword `unattended` is set (D2). Two Test Cases lines added.
- F003 [concern] The sleep has no interval when the configuration is invalid: **decided.** D5 "The interval": the last value that loaded stays in use, `PollResult` carries each poll's value, and the failed poll's log line names the interval in use. Three Test Cases lines added.
- F004 [concern] A killed round is closed without the pushed commit: **decided.** `close_crashed_round` sets `head_after` to the pull request's head when the round has none and the head differs from `head_before` (D5). One Test Cases line added.
- F005 [concern] A crashed round on a closed pull request is never closed by the watcher: **decided,** as a stated limit. D1 says the watcher does not close it and a person's `respond` does; D5 no longer says "a later poll closes it" without the condition; Provides to 104 requires the measure to count such a round.
- F006 [concern] Walkthrough step 4 cannot run: **applied.** Step 2 takes `request_review_from` out of the scratch section; step 8 puts the file back.
- F007 [concern] The poll after a round prints a line: **applied.** Step 4 now expects one `no round:` line for `{pr1}` on the next poll and nothing after. D7 defines it: a line is printed when it differs from the last one printed for that URL.
- F008 [concern] Walkthrough steps 5 and 7 cannot run: **applied.** Step 5 waits for the workflow's comment; step 7 opens `{pr4}` so there is an open finding, and expects the worker's verdict.
- F009 [concern] The gate keys on `updated_at` alone: **decided,** by F001. With no gate, configuration and record changes are seen on the next poll.
- F010 [concern] The trigger is not "newer than the review named": **decided.** D2 defines a due review by time as well as id, so an older review made the answered one by a configuration edit starts no round. One Test Cases line added.
- F011 [concern] An approval or comment-only review uses a round: **decided,** as stated behaviour. D2 says any submitted review by an allowed reviewer is a trigger, is recorded as a finished round, and counts toward the limit, as the architecture and slice 102 have it. Counting is not changed.
- F012 [concern] A transient rules-read failure hands off and is never retried: **decided,** as stated behaviour. D2 says a carried failure is final for the watcher whatever caused it, names the rules read, and states the cost. Slice 102's D8 is not changed.
- F013 [concern] The D6 retry calls the failed function with only the path: **decided.** D6 no longer uses an `onexc` handler: on a failure `remove_tree` restores the owner's permissions on every directory, top down, and calls `shutil.rmtree` once more. Tried on this machine with modes 555, 333 and 000 and a symbolic link (Interfaces Required). A mode-000 Test Cases line added.
- F014 [concern] The hand-off-write-failure path breaks the invariant: **applied.** D2 and the Technical Requirements line restate the invariant for runs whose record writes succeeded, with the exception; one Test Cases line added.
- F015 [concern] The walkthrough runs against the operator's whole configuration: **applied.** Step 2 reduces the file to the `{name}` section; step 8 restores it; the header is corrected.
- F016 [concern] The SIGTERM handler has no test: **applied.** D5 names `install_sigterm_handler` in `watch_loop.py`, called by the `watch` command; one Test Cases line added for the signal during a round.
- F017 [concern] The recording host cannot express multi-pull-request tests: **applied.** The seam paragraph names a per-URL host in the tests' support and the listing in `HostMethod`.
- F018 [concern] Proportionality: **applied in part.** Cut: `watch/examine.py` (folded into `watcher.py`), `watch/watch_action.py` (the decision is run or not), `host/port/open_pull_request.py`, the UTC formatter, and Special Considerations. Kept: `WatchDecision` and `PollResult` in their own modules, because the codebase holds one type per module (`round/write_kind.py`, `round/written_round.py`). Kept: `--dry-run`, which the walkthrough uses; removing it is the PM's call.
- F019 [concern] Slice 105's removability requirement is not in its plan entry: **applied.** A note for slice 105 is added to the slice plan, as the plan did for slice 103, and D6 points to it. The mechanism is left to slice 105's design.
- F020 [note] "Every RUN that returns without raising changes the record" is false: **corrected,** with F014.
- F021 [note] No component enforces the "no repository configured" error: **no change.** A note; Test Cases still pins the behaviour, and the task breakdown names the function.
- F022 [note] The listing's 10-page bound: **no change.** A note; no stated fact is wrong.
- F023 [note] The gate's key has one-second resolution: **removed,** with the gate (F001).
- F024 [note] D1's stale sentence and the slice plan's wording: **corrected.** D1 says the architecture says so; the slice plan's entry 103 now reads "in the configured repositories".
- F025 [note] Proportionality, cut candidates: **applied.** `PollResult.examined` and `rounds` are removed, and the formatter is removed (F018).
- F026 [note] The SIGTERM handler's test line and exit code: **applied,** with F016. D5 and Provides to 105 state exit code 130.
- F027 [note] The per-pull-request catch is not like slice 102's D8: **corrected.** The comparison is removed from D4.
- F028 [note] The walkthrough header misstates which steps write or spend: **corrected.**
- F029 [note] Draft pull requests are acted on: **no change.** A note; the design states nothing wrong about drafts. Left for the PM to decide.
- F030 [note] Every review with nothing to answer uses a round: **stated,** with F011.
- F031 [pass] Existing-code claims checked: **no change.**
- F032 [note] Same-second timestamps can miss a review: **removed,** with the gate (F001).
- F033 [note] The lock-wait claim is inaccurate: **corrected.** D5 says the lock is not waited for, and the refusal under the lock (F002) covers the window.
- F034 [note] The listing is capped at 1,000 pull requests per host: **no change.** A note; no stated fact is wrong.
- F035 [note] A crashed round on a closed pull request: **stated,** with F005.
- F036 [note] Row 2's rationale: **removed.** `LOOK_AGAIN` and its rationale are gone; any refusal of `check_round_can_start` is "no round" with the refusal's message.
- F037 [note] Explanation lines for rows 1, 2 and 5: **no change beyond the simplification.** The lines of rows 2 and 3 are now the refusals' own messages.
- F038 [note] The "no repository configured" check has no named enforcer: **no change,** as F021.
- F039 [note] Lowercasing changes the not-configured message: **no change.** A note; nothing breaks.
- F040 [note] `poll_seconds` source when the configuration is invalid: **decided,** with F003. The value in use is logged, so it is not a silent fallback.
- F041 [note] The listing helper needs the runner and page size: **no change.** A note; left to the task breakdown.
- F042 [note] The listing fixture would hold the operator's own data: **no change.** A note. The listing now returns URLs only; whether those are replaced in the fixture is left for the PM and the task breakdown.
- F043 [note] The mode-555 tests pass as root: **no change.** A note.
- F044 [note] D6 misstates the blast radius and omits one removal: **corrected.** D6 lists the worker's `gh` configuration directory and separates a worktree's failure from a clone's.
- F045 [note] Walkthrough step 3 expects `settled:` for every older pull request: **corrected.** The step expects `no round:` or `would run:` and says to close any that would run.

No GitHub issue was needed: nothing was deferred to one. `cf validate design` passes on the revised design.
