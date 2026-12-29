---
docType: review
layer: project
reviewType: tasks
slice: end-rule-and-the-measure
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261201
dateUpdated: 20261201
reviewedSha: 9a6e9e3116fba9ae320b257bf8fccd6b6b0dafee
reviewedBlob: 94564dfa9f305257224d7b196f20400f37f1b5b8
reviewedBlobCurrent: false
revision_number: 2
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 75
injected:
  - key: input
    path: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md"
    chars: 39236
    sha256: 194442832c648c04f1dbf71e593abee4fd3cf23f7bbf21f92e077bb632dcf3a6
    whole: true
  - key: against
    path: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
    chars: 39508
    sha256: 5bc347b6fcad8fd8c22c144e8227379ac81a1b57cb3745fa99b3b129ab9be1f7
    whole: true
filesRead:
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/writer.py"
  - "src/review_agent/round_record/render.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round/check_unattended_round.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/round/__init__.py"
  - "src/review_agent/watch/decide_watch.py"
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/watch/line_labels.py"
  - "src/review_agent/round_context.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/host/github_open_pull_requests.py"
  - "src/review_agent/host/github_queries.py"
  - "tests/support/recording_host.py"
  - "tests/support/pull_request_hosts.py"
  - "tests/test_github_queries.py"
  - "tests/test_imports.py"
  - "tests/support/pages.py"
  - "tests/support/gh.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/watch_config.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/round/hand_off_reason.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "src/review_agent/host/port/review_thread.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/run_lock.py"
  - "tests/test_watcher.py"
  - "tests/support/watch_stage.py"
  - "tests/test_watcher_failures.py"
  - "tests/test_watch_loop.py"
  - "src/review_agent/cli.py"
  - "DEVLOG.md"
  - "src/review_agent/round_record/parse.py"
  - "src/review_agent/round_record/__init__.py"
  - "src/review_agent/round_record/marker.py"
  - "src/review_agent/host/github_responses/connection.py"
  - "src/review_agent/report_layout.py"
searches:
  - "list_files **/review_agent/**/*.py in ."
  - "list_files **/DEVLOG.md in ."
  - "list_files src/review_agent/{round,watch,end,round_record,config,host,tests}/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/{cli.py,measure.py,end_report.py,respond_report.py,run_round.py,check_round_can_start.py,check_unattended_round.py,watcher.py,line_labels.py,decide_watch.py,gh_calls.py,github.py,github_queries.py,github_open_pull_requests.py,pages.py,recording_host.py,pull_request_hosts.py,test_imports.py,test_w\u2026 in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/review_state* in /Users/manta/source/repos/manta/agent-kit"
  - "grep def read_round_context|def read_findings|class ReviewThread|def answered_threads|head_before|head_after in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep def run_lock|state_dir|self\\.home|home:|class Workspace|WorkspaceError\\(|flock|fcntl|class RunLock in /Users/manta/source/repos/manta/agent-kit/src/review_agent/workspace"
  - "grep review_agent\\.(config|round|round_record|watch) in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep no round:|round_limit|limit is|has had|EXAMINATION|readiness in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/{test_check_unattended_round.py,test_run_round_unattended.py,test_decide_watch.py,test_round_record.py,test_round_record_writer.py,test_config.py,test_cli_respond.py,test_cli_findings.py,test_round_refusals.py,test_github_host.py,test_github_open_pull_requests.py,test_respond_report.py,test_im\u2026 in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^def |^from |^import |^class  in /Users/manta/source/repos/manta/agent-kit/tests/support/host_setup.py"
  - "grep ^def |^class |^[A-Z_]+ =  in /Users/manta/source/repos/manta/agent-kit/tests/support/round_helpers.py"
  - "grep integration_branch|git\\.integration|cf config in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/{CHANGELOG.md,DEVLOG.md,pyproject.toml} in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/fixtures/github/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep _check_pull_request|_record_writer|_pull_request_of|_checked_url|LineLabel|WRITE_METHODS|HostMethod\\)|model_fields|runtime_checkable|HostPort\\b|MODULES|_head_of|\\.errors\\]|errors array|\"errors\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\[Unreleased\\]|^##  in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep round_limit|crashed_round_age|repository_config\\(|def repository_config|def section|merge in /Users/manta/source/repos/manta/agent-kit/tests/support/config_text.py"
  - "grep def list_open_pull_requests|def read_branch_head|class .*HostPort|implements HostPort in /Users/manta/source/repos/manta/agent-kit"
  - "grep \"head_before\"|head_before\\\\\\\\?\"|model_dump_json|render_round_record\\(|\"verdicts\"|review_submitted_at\\\\?\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep class Connection|class PageInfo|issueCount|class ReviewsResponse|class OpenPullRequestsResponse in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep class ReplayingCommandRunner|def load_fixture|class ExpectedCall|example-owner|def .*env|monkeypatch.setenv|HOME in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep pyright|ruff|pytest|typer|pydantic|\\[tool\\.|requires-python in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep reason=|reason:|def record_hand_off|handed_to_person|HANDED_TO_PERSON in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round"
sectionsInDocument: 28
sectionsCovered: 28
effort: xhigh
turns: 76
promptTokens: 3204509
cachedTokens: 2935806
cacheWriteTokens: 268661
completionTokens: 181336
durationSeconds: 764.9
costUsd: 0.710258
costBasis: provider
runId: run-20261201-p5-c73df8cc
squadronVersion: 0.24.47
findings:
  - id: F001
    severity: concern
    category: safety
    summary: "Walkthrough can merge or write in configured repositories other than the scratch repository"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:368"
  - id: F002
    severity: concern
    category: completeness
    summary: "Walkthrough steps start from states that no step creates"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:365"
  - id: F003
    severity: concern
    category: task-feasibility
    summary: "Task 19's fixture source may not exist, and its selection is ambiguous"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:300"
  - id: F004
    severity: concern
    category: correctness
    summary: "Task 9 misstates the round-limit boundary, and the boundary is untested"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:164"
  - id: F005
    severity: concern
    category: sequencing
    summary: "Task 17 can print two lines per poll for one pull request"
    location: "src/review_agent/watch/watcher.py:104"
  - id: F006
    severity: concern
    category: task-size
    summary: "Tasks 6 and 19 bundle live fixture recording with code, and Task 6 is oversized"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:129"
  - id: F007
    severity: note
    category: error-handling
    summary: "A hand-off with no reason aborts the whole measure report"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:322"
  - id: F008
    severity: note
    category: code-structure
    summary: "`end_pull_request` is one function with six steps and a merge branch"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:196"
  - id: F009
    severity: note
    category: code-structure
    summary: "`host/github.py` is at its size limit, and no task checks it"
    location: "src/review_agent/host/github.py:287-296"
  - id: F010
    severity: note
    category: docs
    summary: "Task 19 says the existing fixtures use `example-repo`; they use `example-repo-1`"
    location: "tests/fixtures/github/open-pull-requests-page-1.json:1"
  - id: F011
    severity: note
    category: duplication
    summary: "Tasks 14 and 23 should reuse the existing report line helpers"
    location: "src/review_agent/report_layout.py:11"
  - id: F012
    severity: note
    category: clarity
    summary: "Task 10 does not say where `decide_end` gets every round, and leaves the draft reason unnamed"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:175"
  - id: F013
    severity: note
    category: clarity
    summary: "A closed or merged pull request with an outcome gets a different refusal from D5"
    location: "src/review_agent/round/check_round_can_start.py:76"
  - id: F014
    severity: note
    category: task-size
    summary: "Task 5 is too small to stand alone"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:103"
  - id: F015
    severity: note
    category: completeness
    summary: "Task 6's retry and null-rollup routes are unstated, and one query field is unused"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:129"
  - id: F016
    severity: note
    category: error-handling
    summary: "An empty hand-off reason escapes `report_errors` as a pydantic error"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:67"
  - id: F017
    severity: note
    category: process
    summary: "Task 1 starts with the task file already modified"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:58"
  - id: F018
    severity: note
    category: docs
    summary: "The design's Consumes list omits files this plan changes"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:324"
  - id: F019
    severity: pass
    category: coverage
    summary: "Every Test Cases line and requirement has a test task"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:398"
  - id: F020
    severity: pass
    category: existing-code
    summary: "Only the named watcher test changes expectation"
    location: "tests/test_watcher.py:96"
  - id: F021
    severity: pass
    category: existing-code
    summary: "Every `HostPort` implementer is covered, with no import cycle"
    location: "src/review_agent/host/port/host_port.py:15"
---

# Review: tasks — slice 104

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] Walkthrough can merge or write in configured repositories other than the scratch repository

Steps 2 (line 363) and 6 (line 368) set `merge_method` without naming the scratch section. The design does name it (design line 368). Line 40 says nothing writes to any other repository. The watcher attends every listed pull request whose repository is configured (`src/review_agent/watch/watcher.py:78-81`). So a `merge_method` in another section would make `watch` merge that section's ended pull requests (D3). Step 5's non-dry `watch --once` (line 367) also writes outcomes on every other configured repository's open pull requests whose loop is over (D6, first poll). Fix: name the scratch section in Steps 2 and 6. Before Step 4, list the other configured sections and their open pull requests, and either remove those sections for the walkthrough or record why they are safe.

### [CONCERN] Walkthrough steps start from states that no step creates

Task 25 never opens `{pr1}`, `{pr2}` or `{pr3}`, never runs `respond` on them, and never names the command for Step 5. The design has these actions (design lines 370, 380, 382). Step 5 cannot be reproduced as written: `respond` resolves the threads it answers (`tests/test_watcher.py:145` asserts the resolve), so `{pr2}` needs its thread unresolved on GitHub by hand, which the task drops. Step 6 also does not say that the first poll runs round 1 on `{pr3}`. Add these as explicit sub-steps and name the command each step runs.

### [CONCERN] Task 19's fixture source may not exist, and its selection is ambiguous

The fixture needs a repository that holds the operator's pull requests in OPEN, CLOSED and MERGED. The DEVLOG records the scratch repository's pull requests as open or closed (`DEVLOG.md:42`, `DEVLOG.md:65`) and records no merged one. The first merge is Task 25's (line 368). The task says to stop if no repository qualifies, with no fallback, although writes and merges on the scratch repository are pre-authorized (line 40). Two more problems:
- "the operator's repositories" is not what `gh search prs --author` searches. It spans all of GitHub, so the first hit may be someone else's repository.
- From memory, `gh search prs --state` takes only `open` or `closed`, and merged pull requests need `--merged`. I could not check this. Confirm with `gh search prs --help`.

Fix: name the repository, or make a merged scratch pull request as part of this task, and give the exact search flags.

### [CONCERN] Task 9 misstates the round-limit boundary, and the boundary is untested

Line 164 says "A record holding more rounds than `round_limit` is over." D1 says `round_limit` rounds or more (design line 145). `check_round_can_start` refuses at `len(rounds) >= round_limit` (`src/review_agent/round/check_round_can_start.py:66`). Because condition 7 says "below the limit" and an unmatched record falls through to "return the last round", the exact-limit result is still correct. The sentence is wrong, though, and no test covers a record at exactly the limit with a pushed last round. Task 11 (line 185) tests only "more than a lowered limit" and "below the limit". Walkthrough Step 3 (`round_limit = 1` with one round) is this exact case. Fix: say "`round_limit` rounds or more," and add the exact-limit test.

### [CONCERN] Task 17 can print two lines per poll for one pull request

`_attend` prints the decision before it checks whether to run (`watcher.py:104`, then `:105`). Task 17 adds the end branch but does not say to move that print. If the "no round" line is printed before `end_pull_request`, each poll prints "no round" and then "end". Print-when-changed (`watcher.py:141-144`) remembers only the last body, so the two lines alternate and both are reprinted every poll. Fix: state that the "no round" line is printed only on a refusal, and that the end line is printed after `end_pull_request` returns.

### [CONCERN] Tasks 6 and 19 bundle live fixture recording with code, and Task 6 is oversized

Task 6 (effort 3/5) covers about ten files: three enums and a dataclass, a moved function, a query, response models, two `gh` functions, and four live fixtures. Three of the fixtures need pushes or a wait on scratch pull requests. Task 19 (line 300) has the same mix. A fixture that stops under the rule at line 48 holds up code and unit tests that need no live data. Split each fixture set into its own task, placed before the test task that reads it (Tasks 8 and 20).

### [NOTE] A hand-off with no reason aborts the whole measure report

`latest_hand_off_reason` raises `RoundRecordError` for a hand-off with no reason (line 322). `collect_measure` (line 324) sends only lookup errors to `unreadable`. One such record therefore stops `report` with no counts, where D8 (design line 246) and the walkthrough expect that record on its own line. `Round.reason` is optional (`src/review_agent/round_record/round.py:25`), but every writer sets one (`round/hand_off.py:33`, `round/write_round.py:170`), so this needs a damaged record. Either route the error to `unreadable` or state that the report stops.

### [NOTE] `end_pull_request` is one function with six steps and a merge branch

With the lock, six ordered steps, the merge branch and an outcome write for each path, the body will exceed the ~50-line guideline. Name a helper for the merge-and-confirm part, for example `_merge_and_confirm`.

### [NOTE] `host/github.py` is at its size limit, and no task checks it

`_pull_request_of` is at the end of the file, and the file is about 300 lines. Task 6's move removes about 11 lines. Task 7 adds two methods and their imports, and Task 19 adds a third method and imports. By my estimate the file ends near 305–310 lines. Name where the new logic goes, or accept the overrun.

### [NOTE] Task 19 says the existing fixtures use `example-repo`; they use `example-repo-1`

Line 300 says the new fixtures replace names "as the open listing's fixtures do," with `example-owner` and `example-repo`. The existing fixtures use `example-owner/example-repo-1`. Either name is acceptable, but the claim should match the files.

### [NOTE] Tasks 14 and 23 should reuse the existing report line helpers

`report_layout.py` provides `labelled` and `listed`, described as "the two line forms of the reports." Neither Task 14 (line 234) nor Task 23 (line 343) names them, which invites a third formatter. Name them.

### [NOTE] Task 10 does not say where `decide_end` gets every round, and leaves the draft reason unnamed

`decide_end(context, last_round, threads, readiness)` receives only the last round, but `answered_threads(rounds, threads)` needs all of them. The rounds are at `context.round_record.record.rounds` (`src/review_agent/round_context.py:21`, `src/review_agent/round_record/lookup.py:19`). Say so. Row 3 (draft) has no reason text in lines 173–177, so the task should name its constant too.

### [NOTE] A closed or merged pull request with an outcome gets a different refusal from D5

`_check_pull_request` runs first in `check_loop_ended` (condition 2), so a merged pull request with outcome `ready` is refused with "is merged, not open," not "the pull request ended: ready" (D5, design line 207). Both are accurate. Line 164 should say which one wins.

### [NOTE] Task 5 is too small to stand alone

Task 5 is two test bullets (effort 1/5). Its commit at line 111 already covers Task 4's code, so merge Task 5 into Task 4.

### [NOTE] Task 6's retry and null-rollup routes are unstated, and one query field is unused

"Repeat if the workflow finished first" has no bound. The `CLEAN` with null rollup fixture needs a scratch pull request whose head triggers no check, but the DEVLOG says the scratch workflow ran on each push, and the task does not say how to get one (the design says one was seen on 20261130, design line 79). Also, the query reads `headRefOid` (line 117), but `head_sha` comes from the commit `oid`, so `headRefOid` is never used. Drop it or say what it is for.

### [NOTE] An empty hand-off reason escapes `report_errors` as a pydantic error

If `hand_off_reason` returns "" (an error whose message is empty), building `Outcome` fails its validator with a pydantic `ValidationError`. `report_errors` (`src/review_agent/cli.py:69-84`) catches only `ReviewAgentError`, so the run would exit with a traceback after the merge. Name the error to raise instead. Normal `gh` errors carry text, so this is an edge case.

### [NOTE] Task 1 starts with the task file already modified

`git status` shows the task file as modified. Creating the branch carries that change. Say to stage files by name, so the task file's edits are committed with the task that owns them and not swept into the first code commit.

### [NOTE] The design's Consumes list omits files this plan changes

The design lists the interfaces that change elsewhere. The plan also changes `round/run_round.py` (moves `_record_writer`), `round/__init__.py`, `host/gh_calls.py` and `host/github_open_pull_requests.py` (moves `_checked_url`), and adds `round/ended_message.py` and `round/record_writer.py`. None of these is wrong, but the design should list them.

### [PASS] Every Test Cases line and requirement has a test task

I mapped design lines 398–440 to Tasks 3, 10, 11, 13, 15, 16, 18, 22 and 24, and each has a test. Functional Requirements (330–340) and Technical Requirements (344–350) are covered too.

### [PASS] Only the named watcher test changes expectation

I checked `test_watcher.py`, `test_watcher_failures.py` and `test_watch_loop.py`. Every refusal they expect (no record, handed, started, fork, no review) is decided before the readiness read, so only `test_a_due_review_with_nothing_to_answer_gets_one_finished_round` changes, as Task 17 says. Its host needs `readiness` set.

### [PASS] Every `HostPort` implementer is covered, with no import cycle

`GitHubHost`, `RecordingHost` and `PullRequestHosts` are the only implementers, and Tasks 7 and 19 add the new methods to all three. No test pins `HostMethod`'s members or `WRITE_METHODS`. `host/` imports nothing from `config`, `round` or `watch`, so Task 4's cycle check passes.

### Run Digest

- Response length: 20764 chars
- Response is newline-free: no
- Tool calls made: 75
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 76
- Tokens — prompt / cached / cache write / completion / reasoning: 3204509 / 2935806 / 268661 / 181336 / not computed
- Duration: 764.9 s
- Cost: $0.71 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 21
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 21
- Finding-shaped matches — surviving validation: 21

## Resolution

- [CONCERN] Walkthrough can write in other configured repositories: changed. Task 25's "Before" now deletes every section except the scratch one (named) from the working copy of `config.toml`, and steps 2 and 6 set their keys in the scratch section. Step 8 restores the copy.
- [CONCERN] Walkthrough steps start from states no step creates: changed. Steps 3, 5 and 6 now open `{pr1}` to `{pr3}`, run `respond` where the design does, unresolve `{pr2}`'s thread by hand, name each command (`watch --once` for step 5), and say that step 6's first poll runs round 1.
- [CONCERN] Task 19's fixture source may not exist: changed. The source is now `{operator}/review-agent-scratch`, author `{operator}`, checked with `gh search prs --repo … --author …` and `--state open`, `--state closed`, `--merged` (confirmed with `gh search prs --help`). If no merged pull request exists, the task opens one with a one-line change and squash-merges it (scratch writes are pre-authorized).
- [CONCERN] Task 9's round-limit boundary: changed. Task 9 now says `round_limit` rounds or more. Task 11 adds the test for exactly `round_limit` rounds with a pushed last round (returned, not `waits for a review`).
- [CONCERN] Task 17 can print two lines per poll: changed. Task 17 moves `_print_decision` into the branches: one line per pull request per poll, with the "no round" line only on a refusal and the end line after `end_pull_request` returns. Task 18's three-poll test also asserts no `no round:` line.
- [CONCERN] Tasks 6 and 19 bundle live fixtures with code: changed. The readiness fixtures moved to Task 8 and the listing fixtures to Task 20 (both renamed "Fixtures and tests …", effort 3/5). I put them in the test tasks rather than new tasks so the 26 tasks keep their numbers and cross-references. Tasks 6 and 19 now need no live data.
- [NOTE] Hand-off with no reason aborts the report: no change (note; adds material).
- [NOTE] `end_pull_request` length: no change (note; the ~50-line rule in the Context Summary already applies).
- [NOTE] `host/github.py` size: no change (note; "near 300" accepts a small overrun).
- [NOTE] `example-repo` vs `example-repo-1`: corrected. Task 20's fixture bullet now says `example-repo-1`, matching the existing fixtures.
- [NOTE] Reuse `report_layout` helpers: no change (note; adds material).
- [NOTE] Task 10's rounds source and draft reason: no change (note; adds material).
- [NOTE] Closed or merged pull request with an outcome gets condition 2's refusal: no change (note). The order is already set by "the first of D1's seven conditions, in that order".
- [NOTE] Task 5 too small: no change. Merging it would renumber every task and its cross-references.
- [NOTE] Task 6's retry bound, null-rollup source, `headRefOid`: no change. `headRefOid` stays because the design's Interfaces Required lists it as read. The rest would add material.
- [NOTE] Empty hand-off reason escapes as a pydantic error: no change (note; adds material).
- [NOTE] Task 1 starts with the task file modified: rejected. The file is committed (`4bbd37e`) and the tree is clean.
- [NOTE] Design's Consumes list omits files: no change (note; it concerns the design, not this file).
- [PASS] Every Test Cases line and requirement has a test task: no change.
- [PASS] Only the named watcher test changes expectation: no change.
- [PASS] Every `HostPort` implementer is covered: no change.
