---
docType: review
layer: project
reviewType: tasks
slice: end-rule-and-the-measure
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: FAIL
verdictSource: stated
sourceDocument: project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261201
dateUpdated: 20261201
reviewedSha: eed05a91ddd7124c5a823b4b9a72d49ae967ef12
reviewedBlob: c91a6e44df39c1a4208266bd7e56a789f2c4a2c6
reviewedBlobCurrent: false
revision_number: 2
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 81
injected:
  - key: input
    path: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md"
    chars: 36719
    sha256: 235f45d282fb28579bb42a958ddfd09049047dd81ab379101c8b3dffca7e2b58
    whole: true
  - key: against
    path: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
    chars: 39289
    sha256: 5a346196096681e990aa6f1e9d26ac6b42d02bd4a0a9141ae72227e3f0aa9fc1
    whole: true
filesRead:
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/render.py"
  - "src/review_agent/round_record/writer.py"
  - "src/review_agent/round_record/__init__.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/parse.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round/check_unattended_round.py"
  - "src/review_agent/round/__init__.py"
  - "src/review_agent/round/hand_off_reason.py"
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/watch/line_labels.py"
  - "src/review_agent/watch/decide_watch.py"
  - "src/review_agent/watch/watch_decision.py"
  - "src/review_agent/round_context.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/host/port/host_port.py"
  - "tests/support/recording_host.py"
  - "tests/support/pull_request_hosts.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/process/runner_errors.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/call_kind.py"
  - "src/review_agent/host/github_open_pull_requests.py"
  - "src/review_agent/host/github_responses/connection.py"
  - "tests/test_github_queries.py"
  - "tests/test_imports.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/watch_config.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/cli.py"
  - "tests/support/replaying_runner.py"
  - "tests/support/gh.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round/record_facts.py"
  - "tests/test_watcher_failures.py"
  - "tests/test_watcher.py"
  - "tests/support/watch_stage.py"
  - "tests/test_watch_loop.py"
  - "tests/test_decide_watch_after_run.py"
  - "src/review_agent/host/github_responses/__init__.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "src/review_agent/host/github_mapping.py"
  - "tests/test_round_record.py"
  - "src/review_agent/host/__init__.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/round/hand_off.py"
searches:
  - "list_files src/review_agent/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review-agent*/pyproject.toml in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/{round,round_record,watch,config,end,host/port}/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/{host,workspace,process}/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/{cli.py,measure.py,end_report.py,measure_report.py,respond_report.py,cli/**/*.py} in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {DEVLOG.md,CHANGELOG.md,tests/fixtures/github/*} in /Users/manta/source/repos/manta/agent-kit"
  - "grep _record_writer|def run_lock|_check_pull_request|read_review_threads|def run_round\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^[A-Z_]+_QUERY\\s*=|^[A-Z_]+ = \"\"\"|len\\(|== 8|== 9|QUERIES|__all__|count in /Users/manta/source/repos/manta/agent-kit"
  - "grep scratch|review-agent-scratch|walkthrough|pull/\\d+|#\\d+|PR \\d+|pr \\d+ in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "grep def (seed_record|recorded_rounds|round_workspace|open_pull_requests_page|replaying_runner|build_argv|argv_of|load_fixture|read_fixture|fixture)\\b|class (ReplayingCommandRunner|ReplayingRunner|WatchStage|RecordingRunner)\\b|def (_workspace|report_errors|config_path|findings|respond|watch|_run_round|_w\u2026 in /Users/manta/source/repos/manta/agent-kit"
  - "grep head_after=|head_after\":|def test_a_due_review_with_nothing_to_answer_gets_one_finished_round|no review is due; the round record names|class \\w+\\((HostPort|Protocol)\\)|class \\w+:\\s*$|def read_comments\\(self in /Users/manta/source/repos/manta/agent-kit"
  - "grep names review|no review is due|EXAMINATION|finished_round|FINISHED|\\.poll\\(\\) in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep list\\(HostMethod|len\\(HostMethod|in HostMethod|__members__|model_fields|LineLabel|errors\\b.*def test|def test_.*errors|len\\(LineLabel|list\\(LineLabel|list\\(RoundState|list\\(OperatorResult|__all__|def test_.*summary|Round \\d+: in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep stale|read again|reads? the comments|model_dump\\(|render_round_record\\(|== \\[?\"- Round|- Round \\d|def test_ in /Users/manta/source/repos/manta/agent-kit/tests/test_round_record_writer.py"
  - "grep model_dump\\(|render_round_record\\(|- Round|def test_|fixtures|round-record in /Users/manta/source/repos/manta/agent-kit/tests/test_round_record.py"
  - "grep HANDED_TO_PERSON|reason= in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep _checked_url|_pull_request_of|check_pull_request|pull_request_ended|ended_message|POLL_SECONDS_KEY|LineLabel\\.|from review_agent\\.watch import|from review_agent\\.round import|from review_agent\\.round_record import \\( in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/{project-guides/rules/*.md,tool-guides/*} in /Users/manta/source/repos/manta/agent-kit"
  - "grep config\\.toml|review-agent in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config/path.py"
  - "list_files project-documents/ai-project-guide/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/tool-guides/**/*{python,typer,pydantic,gh,github}* in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\\\?\"head_before\\\\?\"|\\\\?\"reason\\\\?\"\\s*:|\\\\?\"verdicts\\\\?\"|\\\\?\"review_id\\\\?\"|\"schema_version\"|schema_version\\\\\": in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep _examine|_attend|_print_decision|_record_writer|Usage:|--help|\"findings\"|commands in /Users/manta/source/repos/manta/agent-kit/tests"
sectionsInDocument: 28
sectionsCovered: 28
effort: xhigh
turns: 82
promptTokens: 5381623
cachedTokens: 5118110
cacheWriteTokens: 263443
completionTokens: 171552
durationSeconds: 727.6
costUsd: 0.788186
costBasis: provider
runId: run-20261201-p5-c73df8cc
squadronVersion: 0.24.47
findings:
  - id: F001
    severity: fail
    category: sequencing
    summary: "Task 6 cannot pass the four checks, so it cannot be checked off"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:112-123"
  - id: F002
    severity: concern
    category: sequencing
    summary: "A `merging` marker can be left with no command that continues it"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:162"
  - id: F003
    severity: concern
    category: coverage
    summary: "Eight tasks have no success criteria"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:156"
  - id: F004
    severity: concern
    category: error-handling
    summary: "Task 17 adds a non-re-raising handler that the file's rule does not allow"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:256"
  - id: F005
    severity: concern
    category: duplication
    summary: "Task 12 copies a private helper instead of sharing it"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:197"
  - id: F006
    severity: concern
    category: walkthrough
    summary: "The walkthrough's step 3 does not wait for the push's checks"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:347"
  - id: F007
    severity: concern
    category: walkthrough
    summary: "Steps 4 and 5 assume no other open scratch pull request is affected"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:348-349"
  - id: F008
    severity: concern
    category: fixtures
    summary: "The fixture steps say nothing about an empty source"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:71"
  - id: F009
    severity: concern
    category: fixtures
    summary: "Task 19's fixture names no repository or author and has no page-count check"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:287"
  - id: F010
    severity: note
    category: spec-gap
    summary: "Task 10 leaves two reasons unspecified"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:169-173"
  - id: F011
    severity: note
    category: error-handling
    summary: "Task 21 does not say where a missing hand-off reason is caught"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:309"
  - id: F012
    severity: note
    category: contract
    summary: "Task 7 reads `headRefOid` and never uses it"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:129"
  - id: F013
    severity: note
    category: coverage
    summary: "The no-commit-node error has no test"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:129"
  - id: F014
    severity: note
    category: sizing
    summary: "`github.py` will end near 305 lines, not 300"
    location: "src/review_agent/host/github.py:287"
  - id: F015
    severity: note
    category: spec-gap
    summary: "The configuration hint may name a section differently from the one written"
    location: "src/review_agent/config/config.py:49-54"
  - id: F016
    severity: note
    category: proportionality
    summary: "26 tasks, two of them thin"
    location: "project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md:54-59"
  - id: F017
    severity: pass
    category: uncategorized
    summary: "Every Test Cases line has a task"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:396-440"
  - id: F018
    severity: pass
    category: uncategorized
    summary: "The named existing-test changes match the code"
    location: "tests/test_github_queries.py:17"
---

# Review: tasks — slice 104

**Verdict:** FAIL
**Model:** claude-haiku-5-5

## Findings

### [FAIL] Task 6 cannot pass the four checks, so it cannot be checked off

Task 6 adds `read_merge_readiness` and `merge` to `HostPort` (line 120), but `GitHubHost` gets them only in Task 7 (line 123). At the end of Task 6, `cli.py:96` passes a `GitHubHost` to `read_review_state`, whose parameter is `HostPort` (`src/review_agent/review_state.py:60`). `cli.py:157-165` does the same for `Watcher` (`src/review_agent/watch/watcher.py:39`). Pyright reports a protocol mismatch at both. Line 47 says a task is checked off only when the four checks pass. Line 114 says "the protocol and every implementation change together", which contradicts line 123. Task 6 also has no success-criteria bullet. Fix: move Task 7's `GitHubHost` methods into Task 6, or merge Tasks 6 and 7 and keep the commit at Task 8.

### [CONCERN] A `merging` marker can be left with no command that continues it

`merging` is written only after the loop is over, so a record can hold it on a round that pushed while the record is below the limit. That happens when a person raises `round_limit` after the marker, or after a killed run. Condition 7 of `check_loop_ended` (line 162; design line 154) then refuses with `round {n} waits for a review`, before Task 12's step 2 (line 192) can write the hand-off. Nothing else continues the marker. `respond` by hand is not refused by an outcome (Task 16 covers only unattended runs), and it leaves the marker on an earlier round, which the measure never reads (design line 241). The watcher also prints a false `no round: the pull request ended: merging`, because Task 16 (line 243) refuses every outcome with `pull_request_ended(result)`, `merging` included. Task 11 (line 179) names "outcome `merging` (returned)" without a record shape, so this path is untested. Fix: check `merging` before condition 7, and have the unattended refusal skip `merging`. The design has the same ordering (design lines 151-154 and 203).

### [CONCERN] Eight tasks have no success criteria

Tasks 6, 9, 10, 12, 14, 17, 21 and 23 end with their bullets and no "Success criteria" item. Every other task has one. The behaviour is specified, but nothing says when the task is done, and line 47 is the only exit test. Add a success-criteria item to each, naming the tests that must pass.

### [CONCERN] Task 17 adds a non-re-raising handler that the file's rule does not allow

Line 45 lists the only handlers that may not re-raise: the merge call's handler and the watcher's D4 handlers. Task 17 makes `_attend` catch `RoundRefusedError` from `check_loop_ended` and print the "no round" line. That is a new non-re-raising handler. `decide_watch` already does the same with a comment (`src/review_agent/watch/decide_watch.py:37-40`). Either add this handler to line 45's list with the same comment, or state the rule in Task 17.

### [CONCERN] Task 12 copies a private helper instead of sharing it

Line 197 says to build the writer "as `run_round._record_writer` builds it". That helper is private to `src/review_agent/round/run_round.py:124`. Copying it breaks the rule against duplicated logic. Make it a shared function and call it from both places.

### [CONCERN] The walkthrough's step 3 does not wait for the push's checks

The design says to run the real `end` only "once the push's workflow has finished" (design line 376). Task 25 leaves that out. Just after a push the head has no check state (design line 446; D2 row 5, design line 170), so the real run writes `handed_to_person` to `{pr1}`. The second run is then refused, and the step fails. Add the wait.

### [CONCERN] Steps 4 and 5 assume no other open scratch pull request is affected

Step 4 expects no `would end:` line. Step 5's live `watch --once` applies the rule to every open pull request in the scratch repository, not just `{pr2}`. DEVLOG.md:42 lists pull requests 1, 3 and 6 to 11 as open. With `round_limit = 1`, any of them whose loop is over and whose checks pass prints `would end:` in step 4. Step 5 also writes outcomes to them under D6's first-poll rule. Step 6 guards merges this way, but steps 4 and 5 do not. Add the same guard, and list the outcomes step 5 writes to other pull requests.

### [CONCERN] The fixture steps say nothing about an empty source

Task 2 takes the comment from a slice 102 or 103 pull request, but says nothing about a missing comment. Its `{n}` in the `gh api` path is never defined. Task 7 (line 138) needs a failing pull request and one with no check state, and gives no way to get either. With no stop rule, an executor can hand-write these fixtures, which defeats the replay tests. Add: if the source is empty, stop and report it, or name a push that creates the state.

### [CONCERN] Task 19's fixture names no repository or author and has no page-count check

Line 287 asks for "one author's pull requests in one public repository" holding `OPEN`, `CLOSED` and `MERGED`, with `pageSize` set to fill two pages. It names neither the repository nor the author, and gives no way to check the count against `issueCount`. The executor must guess, and cannot verify the two-page claim. Name the repository, or the rule for choosing it, and the author.

### [NOTE] Task 10 leaves two reasons unspecified

Rows 1 and 3 of D2 (design lines 166 and 168) each hand off with a reason. Task 10 gives text for neither: row 1 is "someone pushed after the round" in the design, and row 3 is the draft. Its "rows 4 to 7" bullet also omits row 3. Name both reasons as constants.

### [NOTE] Task 21 does not say where a missing hand-off reason is caught

`latest_hand_off_reason` raises `RoundRecordError`. Line 311 routes lookup errors to `unreadable`, but not this one. Production always writes a reason (`src/review_agent/round/hand_off.py:33`, `write_round.py:170`, `short_runs.py:29`), so this arises only from a damaged record. Such a record would abort the whole report. Route it to `unreadable`, or state that it aborts.

### [NOTE] Task 7 reads `headRefOid` and never uses it

`head_sha` is the commit's oid, so the query's `headRefOid` has no field to land in. Drop it, or say what it is for.

### [NOTE] The no-commit-node error has no test

Line 129 says a pull request with no commit node is a `HostError`. Task 8 (lines 145-150) does not test it.

### [NOTE] `github.py` will end near 305 lines, not 300

The file is 296 lines. Moving `_pull_request_of` saves about 11. Task 7's two methods with their imports, and Task 19's `list_pull_requests`, add about 20. Line 131's claim that the move "keeps github.py near 300" does not hold. Name what else moves, or accept about 305.

### [NOTE] The configuration hint may name a section differently from the one written

`Config` lowercases keys after validation, and `repository_key` is lowercase too. A person whose section is written in another case, and who follows the hint, adds a second section. `_check_keys` rejects that as the same repository (`config.py:41-45`). The hint cannot know the written case. Say so in the task, or name how the section is found.

### [NOTE] 26 tasks, two of them thin

Task 1 is one line (the branch). Task 26 repeats checks that earlier tasks already require, and adds one CHANGELOG line. Fold Task 1 into Task 2, and the CHANGELOG line into Task 25. The test lists are needed for the Test Cases, so they stay.

### [PASS] Every Test Cases line has a task

I checked each of the 43 lines against Tasks 3, 11, 13, 15, 16, 18, 22 and 24. None is uncovered.

### [PASS] The named existing-test changes match the code

`texts()` counts eight `_QUERY` constants today, so the 8 → 9 → 10 pins are right. The one existing watcher test whose expectation D1 reverses is `tests/test_watcher.py:96-117`. I found no other test that polls again after a no-push round. The renames and moves have no importers outside their modules: `_check_pull_request` (`src/review_agent/round/check_round_can_start.py:59,73`), `_pull_request_of` (`src/review_agent/host/github.py:287`) and `_checked_url` (`src/review_agent/host/github_open_pull_requests.py:47`).

### Run Digest

- Response length: 22238 chars
- Response is newline-free: no
- Tool calls made: 81
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 82
- Tokens — prompt / cached / cache write / completion / reasoning: 5381623 / 5118110 / 263443 / 171552 / not computed
- Duration: 727.6 s
- Cost: $0.79 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 18
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 18
- Finding-shaped matches — surviving validation: 18
