---
docType: review
layer: project
reviewType: tasks
slice: notice-reviews
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/tasks/103-tasks.notice-reviews.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: 6fa71995f3df8ad13ba3a3537b374538d36cd281
reviewedBlob: 1e6c9aae8064fab13200ee8af3aa66669dd2aee6
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/tasks/103-tasks.notice-reviews.md"
    chars: 33345
    sha256: 6011dcf45524e7551f102a12e1a4bba83099b7cab4cb76667442da76983d09ff
    whole: true
  - key: against
    path: "project-documents/user/slices/103-slice.notice-reviews.md"
    chars: 33183
    sha256: 8332d805a32836d0021c9d6e2c8327afc427635bd804f42849d0b53cd15afb91
    whole: true
filesRead:
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/round/answered_review.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/host/gh_calls.py"
  - "tests/support/recording_host.py"
  - "tests/support/run_stage.py"
  - "tests/test_cli_respond.py"
  - "tests/test_run_round.py"
  - "tests/test_github_paging.py"
  - "tests/test_imports.py"
  - "tests/support/gh.py"
  - "tests/test_github_queries.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/respond_report.py"
  - "tests/test_run_round_hand_off.py"
  - "src/review_agent/round_context.py"
  - "src/review_agent/host/port/submitted_review.py"
  - "src/review_agent/host/port/pull_request.py"
  - "tests/support/config_text.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/review_state.py"
  - "tests/support/scripted_worker.py"
  - "tests/test_cli_smoke.py"
  - "tests/test_cli.py"
  - "project-documents/ai-project-guide/project-guides/rules/python.md"
  - "tests/support/replaying_runner.py"
  - "tests/load/test_github_paging_load.py"
  - "tests/support/round_helpers.py"
  - "tests/support/workspace_setup.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/round/__init__.py"
  - "src/review_agent/round/round_run.py"
  - "src/review_agent/workspace/run_lock.py"
  - "src/review_agent/host/github_queries.py"
  - "tests/test_round_test_support.py"
  - "tests/fixtures/github/viewer.json"
  - "src/review_agent/host/github_responses/__init__.py"
  - "src/review_agent/host/github_responses/viewer.py"
  - "src/review_agent/host/github_responses/viewer_data.py"
  - "src/review_agent/target.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/path.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/round/write_round.py"
  - "src/review_agent/workspace/workspace.py"
  - "tests/test_workspace_lock.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/round/prepare_round.py"
searches:
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "grep rmtree|remove_tree in /Users/manta/source/repos/manta/agent-kit"
  - "grep close_crashed_round|def run_round|run_round\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep class \\w*Error\\b in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep class RoundContext|class RoundRun|class RoundRecordLookup|class SubmittedReview|class PullRequest\\b|class PullRequestRef|def read_round_context|def read_reviews|def read_findings|def render_respond_report|def escape_control_characters|def gh_env|def build_argv|def read_pages|def read_response|READ_C\u2026 in /Users/manta/source/repos/manta/agent-kit"
  - "grep KeyboardInterrupt|\\b130\\b|SIGTERM|SIGINT in /Users/manta/source/repos/manta/agent-kit"
  - "grep except \\(EOFError, KeyboardInterrupt\\)|Aborted! in /Users/manta/source/repos/manta/agent-kit/.venv/lib"
  - "grep def read_reviews\\(|class HostPort|HostPort\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^[A-Z_]+ = \"\"\"|^[A-Z_]+ = \\(|^[A-Z_]+ = [\"']|def test_|MODULES|review_agent\\. in /Users/manta/source/repos/manta/agent-kit/tests/test_github_queries.py"
  - "grep . in /Users/manta/source/repos/manta/agent-kit/tests/fixtures/github"
  - "grep $ in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github.py"
  - "grep ^[A-Z_]+ =  in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github_queries.py"
  - "grep CRASHED|head_after|crashed in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep import|__all__|^    \" in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/__init__.py"
  - "grep DEVLOG|scratch|review-agent-scratch in /Users/manta/source/repos/manta/agent-kit"
  - "grep def test_held_lock_raises_before_any_host_call|def test_.*lock|class LocalWorkspace|def fixed_clock|^NOW|def host_for|def round_workspace|def branch_head|def pull_request|^REF|def make_origin|def git_env|^NUMBER|^URL in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep model_dump|model_fields|Config\\(|\"respond\"|'respond'|--help|commands|registered_commands in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^    [a-z_]+:  in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config/repository_config.py"
  - "grep \\bwatch\\b|Watch|watcher|poll in /Users/manta/source/repos/manta/agent-kit"
  - "grep chmod|0o5|0o3|S_IR|S_IW|cannot remove|geteuid|a-w|read-only|read_only in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep own file|one class per file|one function|functions? (in|per) (their|its) own|Every public|docstring in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides/rules"
  - "grep tests/load|load in /Users/manta/source/repos/manta/agent-kit"
  - "grep raise |WorkspaceError in /Users/manta/source/repos/manta/agent-kit/src/review_agent/workspace/run_lock.py"
  - "grep HOME|XDG_STATE_HOME|def respond|def write_config|def failing in /Users/manta/source/repos/manta/agent-kit/tests/test_cli_respond.py"
  - "list_files .github/**/* in ."
  - "grep PULL_BRANCH\\s*=|head_ref in /Users/manta/source/repos/manta/agent-kit/tests/support"
  - "grep refs/pull|pull/\\{|head_ref|def make_origin|number: int|number= in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files tests/fixtures/github/* in ."
  - "list_files src/review_agent/round/**/*.py in ."
  - "list_files src/review_agent/round_*.py in ."
  - "grep KeyboardInterrupt|SIGINT|exit_code == 130|130 in /Users/manta/source/repos/manta/agent-kit"
  - "grep KeyboardInterrupt|exit_code == 130|== 130|signal\\. in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep KeyboardInterrupt|signal in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files src/review_agent/workspace/*.py in ."
  - "grep remove_tree|rmtree in /Users/manta/source/repos/manta/agent-kit"
  - "grep class HostPort|class HostMethod|class RecordingHost|class GitHubHost|def read_pages|def read_response|def build_argv|READ_CALL\\s*=|def gh_env|def identify_operator|def parse_pull_request_url|def host_for|def pull_request\\(|class Failure|def _call|class ScriptedWorker|class RunStage|class ReplayingCo\u2026 in /Users/manta/source/repos/manta/agent-kit"
  - "grep def read_review_threads|list\\(HostMethod|len\\(HostMethod|in HostMethod|HostMethod\\)|__members__|WRITE_METHODS in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep watch|unknown|extra|model_fields|--help|\"respond\"|\\bfindings\\b.*help|command_names|registered_commands|XDG_STATE_HOME in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def replace_round|run_round|unattended|monkeypatch\\.setattr\\(cli|CliRunner|invoke\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep close_crashed_round|head_after|CRASHED|crashed|STARTED in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^def read_round_context|^def read_findings|^def read_reviews|class RoundRecordLookup|^def find_round_record|^def read_review_state in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep review-agent-scratch in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/{watch,round/check_unattended_round.py,round/decide_watch.py}* in ."
  - "grep head_ref|read_branch_head|refs/heads|pull_request\\.head in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep except Exception|except BaseException|except: in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep round_limit|request_review_from|checks = |\\[\\[\\\"false\\\"\\]\\]|setup =  in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "grep round_limit = |round_limit= in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep chmod|0o5|0o3|0o0|PermissionError|S_IR|S_IW|a-w|cannot remove in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep except |raise  in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/prepare_round.py"
  - "grep head_after in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
turns: 152
promptTokens: 8638300
cachedTokens: 8156730
cacheWriteTokens: 481452
completionTokens: 331757
durationSeconds: 1404.4
costUsd: 1.380309
runId: run-20261130-p5-1edf3692
squadronVersion: 0.24.44
findings:
  - id: F001
    severity: concern
    category: test-design
    summary: "Two pull requests on one origin cannot both be fetched"
    location: "tests/support/git_repos.py:48"
  - id: F002
    severity: concern
    category: test-design
    summary: "Task 7's fallback for fewer than two open pull requests cannot produce a second page"
    location: "src/review_agent/host/gh_calls.py:92"
  - id: F003
    severity: concern
    category: coverage
    summary: "FR8's \"at the start of the next run\" has no test"
    location: "src/review_agent/workspace/refresh_clone.py:80"
  - id: F004
    severity: concern
    category: coverage
    summary: "`watch --dry-run` has no command-level test"
    location: "src/review_agent/cli.py"
  - id: F005
    severity: concern
    category: coverage
    summary: "Escaping of host text in watch lines is untested"
    location: "src/review_agent/terminal_escape.py:31"
  - id: F006
    severity: concern
    category: output
    summary: "The echo contract adds a blank line after every round report"
    location: "src/review_agent/respond_report.py:48"
  - id: F007
    severity: concern
    category: coverage
    summary: "A new paged network read has no load test"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:111-124"
  - id: F008
    severity: concern
    category: proportionality
    summary: "Task 14 is too large for one task"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:240-262"
  - id: F009
    severity: concern
    category: proportionality
    summary: "Task 8's test file tests test support, not behavior"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:152"
  - id: F010
    severity: concern
    category: rules
    summary: "The context misstates the Python rule on file layout"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:41"
  - id: F011
    severity: concern
    category: duplication
    summary: "Task 6 duplicates `GitHubHost`'s read call"
    location: "src/review_agent/host/github.py:274"
  - id: F012
    severity: concern
    category: format
    summary: "Several steps have no checkbox"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:63"
  - id: F013
    severity: concern
    category: test-design
    summary: "The respond-by-hand test cannot finish \"as scripted\" as written"
    location: "src/review_agent/round/prepare_round.py:76"
  - id: F014
    severity: concern
    category: duplication
    summary: "`check_unattended_round` re-implements `is_unrecorded_review`"
    location: "src/review_agent/round/record_facts.py:21"
  - id: F015
    severity: concern
    category: requirements-coverage
    summary: "No test or walkthrough step runs `watch --once` to a round with exit 0"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:302-325"
  - id: F016
    severity: concern
    category: test-coverage
    summary: "The no-repository startup case does not check exit 1 through Typer"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:302-315"
  - id: F017
    severity: note
    category: coverage
    summary: "No test for \"exit 1\" when no repository is configured"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:281"
  - id: F018
    severity: note
    category: error-handling
    summary: "Task 2 logs the retried failure at warning level"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:66"
  - id: F019
    severity: note
    category: size
    summary: "`host/github.py` is at its size limit"
    location: "src/review_agent/host/github.py:291"
  - id: F020
    severity: note
    category: edge-case
    summary: "More than 1,000 open pull requests on one host fails every poll"
    location: "src/review_agent/host/gh_calls.py:21"
  - id: F021
    severity: note
    category: sequencing
    summary: "A crashed round on a fork or refused pull request is closed by the watcher"
    location: "src/review_agent/round/check_round_can_start.py:56"
  - id: F022
    severity: note
    category: sequencing
    summary: "The design retries a round whose hand-off write failed before it started"
    location: "project-documents/user/slices/103-slice.notice-reviews.md:174"
  - id: F023
    severity: note
    category: test-support
    summary: "Test-support changes Task 9 and Task 10 need are not named"
    location: "tests/support/run_stage.py:103"
  - id: F024
    severity: note
    category: spec-ambiguity
    summary: "\"UTC time\" in the decision explanation is undefined"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:197"
  - id: F025
    severity: note
    category: naming
    summary: "The new response classes would collide with existing names"
    location: "src/review_agent/host/github_responses/viewer.py:8"
  - id: F026
    severity: note
    category: doc-reference
    summary: "Task 17 points at help text that D5 does not contain"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:295"
  - id: F027
    severity: note
    category: duplication
    summary: "Task 17 would copy `respond`'s construction"
    location: "src/review_agent/cli.py:113-124"
  - id: F028
    severity: note
    category: commit-hygiene
    summary: "Code fixes made during the walkthrough would land in the docs commit"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:319"
  - id: F029
    severity: note
    category: error-handling
    summary: "Config errors would be logged twice per poll"
    location: "src/review_agent/config/load.py:37-45"
  - id: F030
    severity: note
    category: unspecified-behaviour
    summary: "Lines are not specified when a poll ends early"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:232"
  - id: F031
    severity: note
    category: task-size
    summary: "Task 13 bundles the poll, labels, announce and handlers"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:219-236"
  - id: F032
    severity: note
    category: scope
    summary: "`tests/test_watch_support.py` may be cut"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:152"
  - id: F033
    severity: note
    category: state-sequence
    summary: "A worktree or clone that cannot be removed is a state only a person can clear"
    location: "src/review_agent/workspace/workspace.py:181"
  - id: F034
    severity: note
    category: code-structure
    summary: "`watch_stage.py` holds two classes"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:151"
  - id: F035
    severity: pass
    category: existing-code
    summary: "Existing-code claims check out"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:58-68"
  - id: F036
    severity: pass
    category: test-coverage
    summary: "Existing tests the changes break are named or covered"
    location: "tests/test_github_queries.py:17"
  - id: F037
    severity: pass
    category: sequencing
    summary: "Commit markers and sequencing"
    location: "project-documents/user/tasks/103-tasks.notice-reviews.md:83"
  - id: F038
    severity: pass
    category: error-handling
    summary: "The SIGTERM and Ctrl-C paths hold"
    location: "src/review_agent/workspace/workspace.py:128"
  - id: F039
    severity: pass
    category: nfr
    summary: "No load test is needed"
    location: "tests/load/test_github_paging_load.py:29"
---

# Review: tasks — slice 103

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 18 findings | $0.6045 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 25 findings | $0.7743 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 20 → 16 findings | $0.0015 |

## Findings

### [CONCERN] Two pull requests on one origin cannot both be fetched

Task 8 (line 151) says every pull request's clone URL is the one local origin, "so real rounds can run on any of them". Task 14 (line 247) needs two due pull requests to give two rounds. But `make_origin` publishes only `refs/pull/{number}/head` for the single number it is given, defaulting to 1. `refresh_clone.py:46` fetches `+refs/pull/{number}/head` for each pull request, so the second pull request's fetch fails. `pull_request(head, ref)` also gives every number the same `head_ref`, `"branch"` (tests/support/workspace_setup.py:21, 32), and `round_workspace` creates only that branch (tests/support/round_helpers.py:45). Both pull requests would then push to one branch (src/review_agent/round/write_round.py:124). Task 8 must create a ref per number and a head branch per pull request, or Task 14's two-round case cannot pass.

Also raised in run 2: "Test pull requests share one head branch, so a second round's push is handed off" (tests/support/workspace_setup.py:32)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 7's fallback for fewer than two open pull requests cannot produce a second page

Line 130 records the one page there is (`pageSize=1`) and says to generate the second page in the test, citing `tests/test_github_paging.py`. That file generates whole sequences (lines 41-53) or a single page (lines 56-62). It never splices a generated page after a recorded one. The recorded page has `hasNextPage: false`, so `read_pages` returns after page 1 (`gh_calls.py:92-93`), and the second call is never requested. The fallback must also rewrite page 1's `pageInfo` to `hasNextPage: true` with an `endCursor`, or generate both pages. With zero pull requests there are no nodes at all, so the two-page join needs generated nodes too. "Generated page" also means three different things (lines 130, 134 and, in Task 18, line 307). Say which is which.

Reviewer: haiku-xhigh, run 1

### [CONCERN] FR8's "at the start of the next run" has no test

Design line 304 is a success criterion: a worktree or clone holding read-only directories is removed at the end of a run and at the start of the next. Task 3 tests `remove_tree` alone (lines 74-79). Task 19 step 7 (line 327) checks one case by hand: a worktree at the end of a dry run. No task tests a clone removed at the start of a run, which is what `refresh_clone.py:80` (temporary clone) and `workspace.py:150` (changed clone) do. Add one workspace-level test for each path.

Also raised in run 2: "Removal at the start of the next run is untested" (src/review_agent/workspace/workspace.py:181)

Reviewer: haiku-xhigh, run 1

### [CONCERN] `watch --dry-run` has no command-level test

Design line 302 says `watch --dry-run` makes no write and starts no worker. Task 14 (line 250) tests `Watcher(dry_run=True)`. Task 18 (lines 306-311) has no case with `--dry-run`, so a `watch` command that drops the flag passes every test. Add a Typer case with a scripted listing and a due pull request: no `run_round`, no write, exit 0.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Escaping of host text in watch lines is untested

Design D7 (line 235) says everything from the host is escaped. Task 13 (line 229) wires `escape_control_characters`, but no task test checks it, and no Test Cases line lists it. Add a watcher test with a review author or explanation containing a control character.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The echo contract adds a blank line after every round report

`render_respond_report` returns text ending in `"\n"`. `respond` prints it with `typer.echo(..., nl=False)` (`cli.py:125`). Task 13 (line 230) says the watcher echoes the report "(no added blank line)", but the design's echo is `Callable[[str], None]` (design line 264), and Task 17 (line 297) passes `typer.echo`, which adds its own newline. The literal instruction therefore prints an extra blank line, which breaks D7's "unchanged" (design line 232). Task 13 should say to strip the trailing newline, and a test should compare the printed report with `respond`'s output.

Also raised in run 2: "The watcher's echo of a round report adds a blank line" (src/review_agent/cli.py:125)

Reviewer: haiku-xhigh, run 1

### [CONCERN] A new paged network read has no load test

`project-documents/ai-project-guide/project-guides/rules/python.md:57` requires at least one load test in `tests/load/` for code on the network path, and says CI must gate those tests. `list_open_pull_requests` is a new paged network read, and the watcher calls it on every poll. The repository already has the pattern: `tests/load/test_github_paging_load.py` times a read of `MAX_PAGES` full pages. No task adds one. A Glob for `.github/**` found no CI workflow files, so the CI-gating half needs a decision. The design restates no NFR, so the reviewer trigger for a load task does not fire, but the project rule that Task 1's context names does. Add a load test to Task 7 and state what CI does with it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 14 is too large for one task

Task 14 is effort 4/5 with 19 scenario bullets (lines 244-260), covering every poll-level Test Cases line, the run-lock case, the respond-by-hand case and `announce`, before one commit. Split it: lines 244-251 and 260 (examination, rounds, dry run, closures, announce) as one task, and lines 252-259 (errors, locks, carried failures, hand-off writes, respond by hand) as a second. Each then follows its own part of Task 13.

Also raised in run 2: "Task 14 bundles too many scenarios for one task" (project-documents/user/tasks/103-tasks.notice-reviews.md:240-264)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 8's test file tests test support, not behavior

`tests/test_watch_support.py` tests routing, listing order, scripted failure and `RecordingHost` scripting. No Test Cases line or Technical Requirement asks for tests of the test support. Task 14 already exercises the same routing and listing, and existing tests cover `RecordingHost`. Drop the file, or keep only the routing assertion and move it into Task 14.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The context misstates the Python rule on file layout

Line 41 says the Python rules require "functions in their own file". `rules/python.md:34` says "One class per file for models/services; group related tiny utilities in `utils.py` or specific modules". Task 2 (line 66, "in the same file") and Task 4 (lines 91-92, `repository_key` and `require_watch` in `config/load.py`) follow `python.md` and the existing layout: `config/load.py` and `workspace/file_operations.py` already hold several functions. The context contradicts the tasks it governs. Correct line 41 to match `python.md`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 6 duplicates `GitHubHost`'s read call

Line 117 has the new module "call through `read_response(..., READ_CALL)` with the timeout and `gh_env()` the other reads use". That is `GitHubHost._call` (`github.py:274-279`): `runner.run` with `GH_TIMEOUT_SECONDS` and `gh_env()`, then `read_response`. The project rule forbids duplicated logic. Pass the existing call in, or move its body into `gh_calls.py` and have both use it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Several steps have no checkbox

The convention is a `[ ]` on every item and sub-item. These steps have none, so task-checker cannot tick them: lines 63-66 (Task 2), 130 (Task 7), 147-150 (Task 8), 163-165 (Task 9), 194-197 (Task 11), 226-233 (Task 13), 271-272 (Task 15) and 296-298 (Task 17). Add `[ ]` to each.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The respond-by-hand test cannot finish "as scripted" as written

Task 14 (line 259) has a worker step call `run_round(..., unattended=False)` on the same workspace, expects `WorkspaceError` on the lock, and expects "the watcher's round finishes as scripted". The nested call's `WorkspaceError` is raised inside the worker call. `prepare_round` catches `WorkspaceError` and carries it as the round's failure (prepare_round.py:76-79), so the watcher's round ends as a hand-off unless the worker step catches the nested error. The task must say the step catches it and what the outer round's record should be.

Reviewer: haiku-xhigh, run 2

### [CONCERN] `check_unattended_round` re-implements `is_unrecorded_review`

Task 9 (line 164) defines "a review is due" as not None, id not equal to the last round's `review_id`, and the `submitted_at` rule. The first two conditions are `is_unrecorded_review` (record_facts.py:21-28), which `record_nothing_to_answer` already uses (src/review_agent/round/short_runs.py:40). The rules say not to duplicate logic. Task 9 should call `is_unrecorded_review` and add only the `submitted_at` comparison.

Reviewer: haiku-xhigh, run 2

### [CONCERN] No test or walkthrough step runs `watch --once` to a round with exit 0

Design Functional Requirement 1 (slice line 297) requires `watch --once` on a due pull request to run one round, print the decision line and the report, and exit 0. Task 14 tests the poll, not the command. Task 18's `--once` cases (lines 307-308) cover only the empty listing and the failed listing. Task 19 uses plain `watch` for the round (step 4, line 324), `--once --dry-run` (step 3, line 323), and `--once` only for a hand-off that exits 1 (step 5, line 325). Add a Typer case with a scripted due review, or a walkthrough step.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The no-repository startup case does not check exit 1 through Typer

Design Test Cases line 398 lists "`ConfigError`, exit 1, no host call". Task 16 (line 281) asserts the `ConfigError` and no host call. Task 18 checks exit 1 only for the missing `[watch]` table (line 309). Add the no-repository case to Task 18.

Reviewer: haiku-xhigh, run 2

### [NOTE] No test for "exit 1" when no repository is configured

Design Test Cases line 398 covers `watch` with no repository: `ConfigError`, exit 1, no host call. Task 16 (line 281) covers the error and the no-call part. Task 18 (line 309) covers exit 1 only for a missing `[watch]` table. The exit path is shared, so this is a wording gap. Add the repository case to Task 18 so Task 20's coverage claim is exact.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 2 logs the retried failure at warning level

The context (line 42) says every handler logs with `logger.exception` before raising. Step 4 logs the first `rmtree` failure with `logger.warning` and does not raise. The `python.md` rule allows this for a specific exception with a justifying comment, so it is compliant. Say so in the task, so the implementer does not switch it to `logger.exception`.

Reviewer: haiku-xhigh, run 1

### [NOTE] `host/github.py` is at its size limit

The file is 291 lines. The new method (signature, docstring, one call) and its import take it to about 297-299. That is within "near 300", but the next addition needs a split. Line 117's "only calls" rule is the right control.

Reviewer: haiku-xhigh, run 1

### [NOTE] More than 1,000 open pull requests on one host fails every poll

`read_pages` stops at `MAX_PAGES = 10` (`gh_calls.py:21`, with the raise at lines 100-101). At `PAGE_SIZE = 100`, an operator with more than 1,000 open pull requests on a host gets a `HostError` on every poll, and every pull request on that host is skipped. D1 (design line 153) does not mention the bound. This is unlikely for one operator, so it is a note; the design should state it.

Reviewer: haiku-xhigh, run 1

### [NOTE] A crashed round on a fork or refused pull request is closed by the watcher

`check_round_can_start` returns a crashed round before it checks the pull request (lines 56-59). Task 11 row 1 (line 194) therefore says run, and `run_round` closes the round, for a fork or a pull request without push permission. Design Test Cases line 383 says a fork gets no round. The data is not harmed, but the decision table and that test disagree for this case. Decide which rule wins.

Reviewer: haiku-xhigh, run 1

### [NOTE] The design retries a round whose hand-off write failed before it started

Design line 169 says the watcher "never retries" a hand-off. Line 174 says a round that had not started, whose hand-off write failed, "is decided again", which means retried at every interval. The two lines contradict each other. The tasks follow line 174 and test only the started case (Task 14, line 256). Choose a rule and name its test.

Reviewer: haiku-xhigh, run 1

### [NOTE] Test-support changes Task 9 and Task 10 need are not named

Task 10 (line 180) needs a crashed round whose head matches the pull request. `recorded_round` hard-codes `head_before="h"` (run_stage.py:103), and the task does not name the change. Task 9 also does not name `round/short_runs.py` (short_runs.py:16) as the file for `close_crashed_round`.

Reviewer: haiku-xhigh, run 2

### [NOTE] "UTC time" in the decision explanation is undefined

Task 11 says the explanation names the review's id, author and "UTC time". Design D2 (slice line 165) says "naming the review's id, author and time", while the D7 example (slice line 226) omits time and the line already carries the poll's time. Say whether the time is the review's `submitted_at` or is left out.

Reviewer: haiku-xhigh, run 2

### [NOTE] The new response classes would collide with existing names

Task 6 (line 116) asks for "the viewer" and "the data" classes for the listing. `Viewer` (viewer.py:8) and `ViewerData` (viewer_data.py:10) already exist and back `identify_operator`. Name the new classes distinctly, for example `OpenPullRequestsViewer` and `OpenPullRequestsData`.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 17 points at help text that D5 does not contain

Task 17 says `--once` and `--dry-run` have "help text from D5". D5 (slice lines 204-205) gives behaviour, not help strings. The pattern to follow is `respond`'s option help (src/review_agent/cli.py:105-106). Put the two help strings in the task.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 17 would copy `respond`'s construction

Task 17 (line 297) says to build the host, workspace and worker "as `respond` does". Copying those lines duplicates them. Extract one builder used by both commands, as the rules require.

Reviewer: haiku-xhigh, run 2

### [NOTE] Code fixes made during the walkthrough would land in the docs commit

Task 19 (line 319) allows code fixes ("fix it with a test") but has no commit marker. The next marker is Task 20's `docs:` commit (line 343), so any fix would be committed as a docs change. Give fixes their own marker or require a separate commit.

Reviewer: haiku-xhigh, run 2

### [NOTE] Config errors would be logged twice per poll

`load_config` already logs with `logger.exception` before it raises `ConfigError` (load.py:37-45), and Task 13 step 1 (line 226) has the poll handler log it again. Some host errors are logged at the raise site too (src/review_agent/host/gh_calls.py:58-62, 110). Each poll error would then appear twice with a traceback. D4 requires each error to be logged on every poll, so decide whether the handler or the raise site logs.

Reviewer: haiku-xhigh, run 2

### [NOTE] Lines are not specified when a poll ends early

Step 7 forgets the lines of URLs the poll's listings did not return. A poll that fails at step 1 has no listings, and the task does not say whether lines are kept. A poll after an edit that leaves zero repositories is not failed, while startup refuses that configuration (Task 15, line 271). Say what happens in both cases.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 13 bundles the poll, labels, announce and handlers

Effort 4/5, with eight poll steps, `announce`, the line labels and the handlers. The poll is the design's Data Flow, so it stays; `announce` and the labels could move into the loop task (Task 15). Optional.

Reviewer: haiku-xhigh, run 2

### [NOTE] `tests/test_watch_support.py` may be cut

Routing and listing are exercised by Task 14, and no success criterion names the support tests. Keep it only if it is cheap; otherwise fold it into Task 14.

Reviewer: haiku-xhigh, run 2

### [NOTE] A worktree or clone that cannot be removed is a state only a person can clear

Design D6 (slice line 214) accepts that a removal failing for a reason other than permissions stays until a person removes it. Each later run then hands off at the same `remove_tree`. The hand-off names the path, and the design calls this accepted. I note it so the decision is on record; Task 19 does not test it.

Reviewer: haiku-xhigh, run 2

### [NOTE] `watch_stage.py` holds two classes

The task context says one class per file, and Task 8 puts `WatchStage` and `MovableClock` in one file. Existing test support already mixes classes (`tests/support/recording_host.py`), so the rule is applied loosely there. Move `MovableClock` to its own file if the rule holds for tests.

Reviewer: haiku-xhigh, run 2

### [PASS] Existing-code claims check out

Verified: `remove_tree` is in `workspace/file_operations.py` and is called from `workspace.py`, `refresh_clone.py` and `end_run.py`; `tests/test_workspace_worktree.py` patches `end_run_module.remove_tree`; `lookup_repository` builds the key as the URL wrote it; `host/github.py` is 291 lines; `CRASHED` in `tests/test_run_round.py:225` already has a `head_after`; `replace_round` exists in `tests/test_cli_respond.py:164`; `RecordingHost._call` exists; `host_for` and `pull_request` exist as described; `test_held_lock_raises_before_any_host_call` exists (`tests/test_run_round.py:283`); `DEVLOG.md` names the scratch repository.

Reviewer: haiku-xhigh, run 2

### [PASS] Existing tests the changes break are named or covered

I checked each changed signature, protocol method and pinned count against its callers and tests. The seven-query pin, the `run_round` callers, `replace_round`, `RunStage`, the `HostPort` users and `tests/test_imports.py` are all named. The crashed-round tests in `tests/test_run_round_hand_off.py` (lines 217 and 285) keep their heads unchanged, so the new `head_after` rule writes nothing extra for them.

Reviewer: haiku-xhigh, run 2

### [PASS] Commit markers and sequencing

Each implementation task is followed by its test task and a marker at a tested point. Dependencies are respected: Task 8 follows Tasks 4 and 6, Task 12 and Task 16 follow Task 9, and Task 14 follows Task 8. There are no cycles.

Reviewer: haiku-xhigh, run 2

### [PASS] The SIGTERM and Ctrl-C paths hold

`open_worktree` removes the worktree on `BaseException` and re-raises (workspace.py:128-131), so Task 16's SIGTERM case cleans up as stated. The worker subprocess group is killed on `BaseException` (src/review_agent/process/subprocess_runner.py:52-55). Typer maps `KeyboardInterrupt` to exit 130 (tests/test_cli_respond.py:255-261), so Task 18's 130 case is achievable.

Reviewer: haiku-xhigh, run 2

### [PASS] No load test is needed

The slice design restates no timing NFR, so the load-test rule is not triggered. The existing paging load test reads review threads and is unaffected by the new listing read.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 19566 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 152
- Tokens — prompt / cached / cache write / completion / reasoning: 8638300 / 8156730 / 481452 / 331757 / not computed
- Duration: 1404.4 s
- Cost: $1.38
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

- F001 [concern] Two pull requests on one origin: fixed. Task 8's helper gives each pull request its own number, publishes `refs/pull/{number}/head` and a `branch-{number}` head branch in the origin, and `pull_request` gains `head_ref`.
- F002 [concern] Task 7's fallback: fixed. With fewer than two open pull requests, the recorded page is tested as a single page and the two-page test uses two generated pages, the first reporting a further page. "Generated page" is now defined once in the context, as output of the new `open_pull_requests_page` helper.
- F003 [concern] FR8 at the start of the next run: fixed. Task 3 adds `tests/test_workspace_read_only.py`: worktree at the end of a run, leftover worktree, clone under a leftover marker, leftover temporary clone.
- F004 [concern] `watch --dry-run` command test: fixed. Task 19 adds `watch --once --dry-run` on a due pull request: `would run:`, exit 0, no call beyond the replayed reads.
- F005 [concern] Escaping untested: fixed. Task 14 adds a pull request whose author login holds a control character; its line shows the login escaped.
- F006 [concern] Blank line after the report: fixed. Task 13 step 5 removes the report's final newline before `echo`. Task 14 asserts the echoed report equals `render_respond_report` minus that newline.
- F007 [concern] Load test for the new paged read: fixed. Task 7 adds `tests/load/test_open_pull_requests_load.py`, shaped like the existing paging load test. The repository has no CI workflow, so the CI gating half does not apply; the test runs under `uv run pytest`. This follows `python.md` over F039.
- F008 [concern] Task 14 too large: fixed. It is split into Task 14 (normal path, own commit) and Task 15 (failures, own commit). Later tasks are renumbered (16 to 21) and every cross-reference is updated.
- F009 [concern] Task 8 tests test support: cut `tests/test_watch_support.py`. Its routing assertion moved into Task 14's two-pull-request case.
- F010 [concern] Python rule misstated: fixed. The context now says one class per file for models and services, and that related small functions may share a module.
- F011 [concern] Duplicated read call: fixed. Task 6 moves `GitHubHost._call`'s body into `gh_calls.py`; both `GitHubHost._call` and the new module use it.
- F012 [concern] Steps without checkboxes: fixed. Every numbered step in Tasks 2, 8, 9, 11, 13, 16 and 18 has `[ ]`. Task 7's fallback stays plain text, because the task-breakdown guide says a fallback is never a checkbox.
- F013 [concern] Respond-by-hand test: fixed. The worker step catches the nested `WorkspaceError` and asserts it names the run lock, then makes its scripted edit and answer. The outer round ends `finished` with the scripted verdicts, and the poll is not failed.
- F014 [concern] `check_unattended_round` duplicates `is_unrecorded_review`: fixed. Task 9 calls `is_unrecorded_review` and adds only the `submitted_at` comparison.
- F015 [concern] No `watch --once` to a round with exit 0: fixed. Task 19 adds a Typer case on a due pull request, with `run_round` replaced: the `run:` line and the report, exit 0.
- F016 [concern] No-repository exit 1 through Typer: fixed. Task 19 adds an empty `[repositories]` table with `[watch]`: an `error:` line naming `repositories`, exit 1, no `gh` call.
- F017 [note] Exit 1 with no repository: covered by F016's fix.
- F018 [note] Warning-level log in Task 2: no change. The note confirms it complies, and Task 2 already requires the justifying comment.
- F019 [note] `host/github.py` size: no change. F011's fix shrinks `_call`, which leaves room.
- F020 [note] More than 1,000 open pull requests: no change. This is a design-level bound, and a note does not add material.
- F021 [note] Crashed round on a fork is closed: no change. The tasks follow the design's D2 order (a crashed round first). The fork Test Cases line has no crashed round, so the two do not conflict in any test.
- F022 [note] Design retries a hand-off that failed before it started: no change here. The tasks follow the design's line 174; any contradiction belongs in the design.
- F023 [note] Test-support changes for Tasks 9 and 10: no change. The context's mechanical-update rule covers `recorded_round`, and Task 9 names `close_crashed_round`.
- F024 [note] "UTC time" undefined: wording corrected to the review's `submitted_at` in UTC.
- F025 [note] Response class names could collide: no change. The task names no class, and the implementer sees the existing `Viewer`/`ViewerData`. A note does not add material.
- F026 [note] Help text attributed to D5: removed "(help text from D5)" from Task 18.
- F027 [note] Command copies `respond`'s construction: no change; a note does not add material. The DRY rule in CLAUDE.md applies at implementation.
- F028 [note] Walkthrough fixes in the docs commit: no change; a note does not add material.
- F029 [note] Config errors logged twice: no change; D4 requires the poll to log, and changing raise-site logging is outside this note.
- F030 [note] Lines when a poll ends early: no change; a note does not add material.
- F031 [note] Task 13 bundles several parts: no change (marked optional).
- F032 [note] `tests/test_watch_support.py` may be cut: done under F009.
- F033 [note] An unremovable worktree or clone needs a person: no change. The design accepts this in D6.
- F034 [note] `watch_stage.py` holds two classes: no change. After F010's correction the one-class rule covers models and services, not test support.
- F035 [pass] Existing-code claims: no change.
- F036 [pass] Existing tests covered: no change.
- F037 [pass] Commit markers and sequencing: no change. The new Task 15 marker is at a tested point.
- F038 [pass] SIGTERM and Ctrl-C paths: no change.
- F039 [pass] No load test needed: superseded by F007, which follows `python.md`'s load-test rule.
