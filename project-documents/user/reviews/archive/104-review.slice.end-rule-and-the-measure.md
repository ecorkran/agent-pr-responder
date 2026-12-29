---
docType: review
layer: project
reviewType: slice
slice: end-rule-and-the-measure
projectRules: [general.md]
project: review-agent
verdict: FAIL
verdictSource: derived
sourceDocument: project-documents/user/slices/104-slice.end-rule-and-the-measure.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: 85670d01e94acb77d13ea6b4ffe888c83383e7f5
reviewedBlob: 19a48927a8e95c159f445f0772bf91a8879c6127
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
    chars: 33431
    sha256: f8a363811bd7ebb0cc675b4f97859a3914c5d416eaaa8202f81975501571897a
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 14548
    sha256: e81a434b6232baa98536e992753430ede638b46e1b83428601c544ff17a0c6ab
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/render.py"
  - "src/review_agent/round_record/writer.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/parse.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round/check_unattended_round.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/round_context.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/watch/decide_watch.py"
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/watch/line_labels.py"
  - "src/review_agent/watch/watch_decision.py"
  - "src/review_agent/host/github_open_pull_requests.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "src/review_agent/host/port/review_thread.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/errors.py"
  - "tests/support/recording_host.py"
  - "tests/support/pull_request_hosts.py"
  - "tests/test_watcher_failures.py"
  - "tests/test_watcher.py"
  - "tests/test_round_record.py"
  - "tests/test_github_queries.py"
  - "tests/test_imports.py"
  - "src/review_agent/round/hand_off_reason.py"
  - "tests/support/watch_stage.py"
  - "tests/test_watch_loop.py"
  - "project-documents/user/slices/103-slice.notice-reviews.md"
  - "src/review_agent/findings_report.py"
  - "src/review_agent/round/write_round.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/run_lock.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/round/answered_review.py"
  - "tests/test_decide_watch_after_run.py"
  - "tests/test_cli_watch.py"
  - "src/review_agent/validation_message.py"
searches:
  - "list_files src/review_agent/**/*.py in ."
  - "list_files project-documents/user/slices/*.md in ."
  - "grep 104 in project-documents/user/architecture/100-slices.review-loop.md"
  - "grep check_pull_request|RoundRefusedError|RoundRecordLookup|read_round_context|check_unattended_round|hand_off_reason|def run_lock|def repository_key|def find_round_record|class RoundRecordWriter|class Watcher|class LineLabel|class WorkspaceError|class HostWriteError|class HostError|class ReviewAgentErro\u2026 in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep merge|may_merge|MergeMethod in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep def |class  in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep OPEN_PULL_REQUESTS_QUERY|pullRequests|states|orderBy|StatusState|statusCheckRollup|mergeStateStatus|headRefOid in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep class \\w*(Host|Fake|Recording)\\w*|HostPort\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep HostMethod|Protocol|get_type_hints|inspect|__annotations__|dir\\(HostPort|commands|--help|registered_commands in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep EXAMINATION\\s*=|schema_version|model_dump_json|render_round_record|\"rounds\"|rounds\":|head_after in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep schema_version|version 1|optional field|optional key|older records|unknown key|extra in /Users/manta/source/repos/manta/agent-kit/project-documents/user"
  - "grep --help|commands|findings|respond|watch|registered in /Users/manta/source/repos/manta/agent-kit/tests/test_cli.py"
  - "grep CommandTimedOutError|CommandStartError|def run\\b|timeout in /Users/manta/source/repos/manta/agent-kit/src/review_agent/process"
  - "grep PullRequestHosts|HostPort|EXAMINATION|round_limit|def repository_config in /Users/manta/source/repos/manta/agent-kit/tests/support"
  - "grep from review_agent\\.(config|round|watch|round_record|end|measure) in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep names review|no review is due|no round:|round_limit|finished in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep dateUpdated|frontmatter|docType|slice-design in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide"
  - "grep class RunLock|raise WorkspaceError|a run is in progress in /Users/manta/source/repos/manta/agent-kit/src/review_agent/workspace"
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "grep merge|round_limit|poll_seconds|reviewers|class RepositoryConfig in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config"
  - "list_files src/review_agent/{round_record,round,watch,host/port,end,measure,config}/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep def run_lock|def read_round_context|def run_round|def identify_operator|def find_round_record|def read_review_threads|def read_comments|def list_open_pull_requests|def read_reviews|def read_branch_head|def repository_key|def check_round_refusal|class RoundContext|def answered_review|def last_round|c\u2026 in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep class \\w*(Host|Port|Runner)\\w*\\b|HostPort\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep @app\\.command|def \\w+\\(|typer\\.Option|Typer\\(|add_typer|--once|--dry-run|--since in /Users/manta/source/repos/manta/agent-kit/src/review_agent/cli.py"
  - "grep \\breport\\b in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep HostMethod|HostPort|Protocol|get_type_hints|__annotations__|dir\\(HostPort|inspect in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep no round|limit|round_limit|has had|EXAMINATION|methods\\(\\) == in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep watch_line\\(|stage\\.lines ==|lines == \\[ in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep render_round_record|model_dump_json|schema_version|\\\"rounds\\\"|fixture|golden|== \"\"\"|== \\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep No rounds\\.|```json|DETAILS_TAG|ROUND_RECORD_MARKER|record_json|round-record|round_record.*fixture in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/fixtures/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep 104|end-rule|Future Work|103|102 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "list_files project-documents/user/slices/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^###? (D\\d+|Decision|.*D\\d)|^\\s*Status:|hand|crashed|started in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/103-slice.notice-reviews.md"
  - "grep schema_version|optional field|version 1|additive|add.*optional in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices"
  - "grep ^### D\\d+|^Status: in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep ConfigError\\(|describe_validation_error|ValidationError in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config"
  - "grep datetime|tzinfo|UTC\\)|astimezone|fromisoformat|strptime in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep def |CommandTimedOutError|HostWriteError|HostError|WRITE_CALL|READ_CALL in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/gh_calls.py"
  - "grep CommandTimedOutError|CommandStartError|raise  in /Users/manta/source/repos/manta/agent-kit/src/review_agent/process/subprocess_runner.py"
turns: 134
promptTokens: 7362824
cachedTokens: 6892285
cacheWriteTokens: 470419
completionTokens: 356241
durationSeconds: 1544.1
costUsd: 1.347842
runId: run-20261201-p4-e1418065
squadronVersion: 0.24.45
findings:
  - id: F001
    severity: concern
    category: integration
    summary: "A finished round with no push is ended below the limit, which breaks the \"below the limit unchanged\" requirement"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:372"
  - id: F002
    severity: concern
    category: architecture
    summary: "The watcher's end path re-reads the pull request, against D6's stated data source and cost"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:234"
  - id: F003
    severity: concern
    category: walkthrough
    summary: "Walkthrough step 4 expects a line the watcher cannot print"
    location: "src/review_agent/watch/decide_watch.py:25"
  - id: F004
    severity: concern
    category: correctness
    summary: "A person's respond cannot reopen a pull request whose rounds reached the limit, though D4 and a success criterion say it can"
    location: "src/review_agent/round/check_round_can_start.py:66"
  - id: F005
    severity: concern
    category: state
    summary: "A merged pull request whose outcome is never written is stranded and then counted as ended by a person"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:223"
  - id: F006
    severity: concern
    category: failure-handling
    summary: "A merge that times out or cannot start is not a hand-off and may be repeated"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:214"
  - id: F007
    severity: concern
    category: measure
    summary: "The share's denominator leaves out reviewed pull requests that the architecture counts"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:262"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F008
    severity: concern
    category: configuration
    summary: "`merge_method` replaces the architecture's \"whether the agent may merge\" key without saying so"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:211"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F009
    severity: concern
    category: measure
    summary: "D9's recommended answer contradicts the architecture's account of a pull request left ready"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:272"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F010
    severity: concern
    category: dependency
    summary: "`HostPort.merge` makes the host port depend on the configuration layer"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:112"
  - id: F011
    severity: concern
    category: duplication
    summary: "The all-states listing duplicates the existing open listing, and the watcher's listing and the paging bound are not stated"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:114"
  - id: F012
    severity: concern
    category: test-impact
    summary: "An existing test pins eight GraphQL query texts, and the design's new queries break it"
    location: "tests/test_github_queries.py:17"
  - id: F013
    severity: concern
    category: test-impact
    summary: "The design updates the recording host, but the watcher tests run on a different host class, and the write set omits merge"
    location: "tests/support/watch_stage.py:96"
  - id: F014
    severity: concern
    category: correctness
    summary: "Data Flow step 3 drops an unreadable record that D8 says is counted"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:150"
  - id: F015
    severity: concern
    category: failure-handling
    summary: "The report's host failures have no stated handling"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:146"
  - id: F016
    severity: concern
    category: tests
    summary: "Test Cases omit two decided behaviours that happen in normal use"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:413"
  - id: F017
    severity: concern
    category: risk
    summary: "Risk Assessment omits the merge of a pull request with threads from a review nobody answered"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:446"
  - id: F018
    severity: concern
    category: proportionality
    summary: "The design is heavier than its plan entry needs; the cuts are named here"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:263"
  - id: F019
    severity: fail
    category: correctness
    summary: "A pull request with no checks passes, and with `merge_method` set it is merged"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:195"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F020
    severity: concern
    category: under-specification
    summary: "Walkthrough steps 5 and 6 need `round_limit` 1 or a round that pushed nothing, and the walkthrough never sets either"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:399"
  - id: F021
    severity: concern
    category: correctness
    summary: "`--since` produces a naive datetime that the listing cannot compare"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:263"
  - id: F022
    severity: concern
    category: test-impact
    summary: "The fixture the tests require does not exist"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:366"
  - id: F023
    severity: concern
    category: correctness
    summary: "Turning on `merge_method` merges existing open pull requests on the next poll, which the design does not state"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:211"
  - id: F024
    severity: concern
    category: proportionality
    summary: "The design carries restated and cuttable scope"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:83"
  - id: F025
    severity: note
    category: docs
    summary: "Integration Points says the watcher's lines are unchanged, then lists the watcher as changed"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:342"
  - id: F026
    severity: note
    category: correctness
    summary: "HAS_HOOKS is handed to a person, which may refuse a merge the host would accept"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:191"
  - id: F027
    severity: note
    category: docs
    summary: "The watcher's hand-off line and the refusal texts are underspecified"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:235"
  - id: F028
    severity: note
    category: integration
    summary: "`findings` does not show how a pull request ended"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:156"
  - id: F029
    severity: note
    category: structure
    summary: "`host/github.py` passes the size guideline once the three methods are added"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:113"
  - id: F030
    severity: note
    category: verification
    summary: "The BLOCKED case is not verified the way the design says"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:99"
  - id: F031
    severity: note
    category: correctness
    summary: "A draft is recorded as a permanent hand-off"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:188"
  - id: F032
    severity: note
    category: docs
    summary: "Frontmatter `dateUpdated` is after today"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:12"
  - id: F033
    severity: note
    category: dependency
    summary: "The plan's slice 105 entry does not list 104, and the Amoeba line reads as a seam the architecture does not build"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:337"
  - id: F034
    severity: pass
    category: verification
    summary: "The symbols the design relies on exist, and `check_pull_request` is the one change it names"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:100"
  - id: F035
    severity: pass
    category: verification
    summary: "The optional `outcome` field follows slice 100's rule"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:326"
  - id: F036
    severity: note
    category: correctness
    summary: "The draft merge state is not verified"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:96"
  - id: F037
    severity: note
    category: correctness
    summary: "The `end` refusal for a merged outcome does not match D5"
    location: "src/review_agent/round/check_round_can_start.py:76-79"
  - id: F038
    severity: note
    category: under-specification
    summary: "The watch line templates do not cover the hand-off reasons"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:238"
  - id: F039
    severity: note
    category: architecture-alignment
    summary: "The import guard does not cover the new packages"
    location: "tests/test_imports.py:4-17"
  - id: F040
    severity: note
    category: proportionality
    summary: "`host/github.py` cannot take three methods within the file-size rule"
    location: "src/review_agent/host/github.py:296"
  - id: F041
    severity: note
    category: under-specification
    summary: "`decide_end` takes `last_round` but needs every round's verdicts"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:182"
  - id: F042
    severity: note
    category: error-handling
    summary: "A held run lock fails the poll for each waiting pull request"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:246"
  - id: F043
    severity: note
    category: correctness
    summary: "Merge, merge state and listing are unverified on ghe.com"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:99"
  - id: F044
    severity: note
    category: correctness
    summary: "The dependency note says the plan listed 102 only"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:76"
    conflictsWith: "project-documents/user/architecture/100-slices.review-loop.md"
  - id: F045
    severity: pass
    category: architecture-alignment
    summary: "Named existing code exists as described"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:100"
---

# Review: slice — slice 104

**Verdict:** FAIL
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 30 findings | $0.6964 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 26 findings | $0.6460 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 35 → 24 findings | $0.0054 |

## Findings

### [CONCERN] A finished round with no push is ended below the limit, which breaks the "below the limit unchanged" requirement

D1 (lines 163–164, 173) ends a pull request whose last round is finished with no `head_after`, whatever the count. Line 372 says slice 103's lines for pull requests below their limit are unchanged, and both cannot hold. The existing test `tests/test_watcher.py:96-117` (round_limit 2, `tests/support/config_text.py:30`) runs one nothing-to-answer round and expects `no round: no review is due; the round record names review PRR_1` on the next poll. Under D6 (lines 235–245) that poll prints an `end:` or `waiting:` line, so the test fails. The same change also writes outcomes on existing open pull requests at the first poll after an upgrade, which the design does not mention. The architecture does say to end here (`100-arch.review-loop.md:76`). Fix: amend line 372, update the test, and state the upgrade effect in the walkthrough.

Also raised in run 2: "The watcher change contradicts the integration requirement and breaks an existing test" (tests/test_watcher.py:96-117)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The watcher's end path re-reads the pull request, against D6's stated data source and cost

D6 says `check_loop_ended` "uses only what the examination read" and costs "two more host calls a poll." Data Flow line 144 has the watcher call `end_pull_request`, whose signature (lines 309–312) takes a URL and runs `read_round_context` again: identify_operator, read_pull_request, read_comments. The examination does not keep its context: `Watcher._examine` (`src/review_agent/watch/watcher.py:127-132`) returns only a `WatchDecision`. A waiting pull request therefore costs three more reads than stated, and the two paths can decide on different snapshots. Fix: pass the examination's `RoundContext` into `end_pull_request` and change `_examine`'s return, or state the real cost.

Also raised in run 2: "The watcher's end path re-reads the pull request, so D6's cost statement is wrong" (src/review_agent/watch/watcher.py:127-132)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Walkthrough step 4 expects a line the watcher cannot print

Line 395 expects `no round: the pull request ended: ready` for `{pr1}`. In step 3, round_limit is 1 and one round has pushed. `decide_watch` calls `check_round_can_start` first (line 25), which refuses at the limit (`src/review_agent/round/check_round_can_start.py:66-69`) with `… has had 1 rounds; the limit is 1`. `check_unattended_round` (line 36), where the outcome refusal goes, is never reached. D6 (line 233) says the outcome check runs "before its other checks," which holds only inside `check_unattended_round`. D6 also does not say which refusal's text is printed when two apply. Fix: change the expected line to the limit message, or check the outcome first in `decide_watch` and say so.

Also raised in run 2: "Walkthrough step 4's expected line cannot be produced" (src/review_agent/watch/decide_watch.py:25-36)

Reviewer: haiku-xhigh, run 1

### [CONCERN] A person's respond cannot reopen a pull request whose rounds reached the limit, though D4 and a success criterion say it can

D4 (line 222) says a person's respond after an outcome "puts the pull request back in the loop," and line 356 requires the outcome to be gone after a respond. `run_round` runs `check_round_can_start` on every run, manual or not (`src/review_agent/round/run_round.py:78-84`), and that refuses a record holding `round_limit` rounds or more (lines 66–69). A pull request ended by the limit (D1 rule 7) is exactly one a respond cannot reopen. The design says `check_round_can_start` changes only in visibility (line 118). Fix: state that reopening at the limit needs a higher `round_limit`, or change the rule and say so, and add a test line.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A merged pull request whose outcome is never written is stranded and then counted as ended by a person

Line 223 accepts a merge followed by a failed write, and test line 431 pins `ended_outside` for it. D8 (line 260) defines `ended_outside` as "A person ended it before the loop did," which is false here, since the agent merged it. Nothing continues the state. `check_loop_ended` refuses a merged pull request (row 2), and the watcher lists open pull requests only (`src/review_agent/watch/watcher.py:92`; `src/review_agent/host/github_queries.py:81`, `states: OPEN`), so no later poll examines it. A process killed between the merge and the write leaves the same state, and no started record exists for a later run to close (contrast the architecture's kill rule, `100-arch.review-loop.md:68`). D5 (line 229) also says a failed read is "raised with nothing written," which is false after a merge. Only a person editing the comment can end this. Fix: write a marker before the merge, as a started round is written, that the next poll closes; make classification read it; delete the "person ended" reading for this case; correct line 229.

Also raised in run 2: "A merged pull request with no outcome cannot be continued by any command" (project-documents/user/slices/104-slice.end-rule-and-the-measure.md:223)

Reviewer: haiku-xhigh, run 1

### [CONCERN] A merge that times out or cannot start is not a hand-off and may be repeated

Line 214 makes only `HostWriteError` a hand-off. The runner raises `CommandStartError` (`src/review_agent/process/subprocess_runner.py:87`) and `CommandTimedOutError` (`subprocess_runner.py:124`), and neither is a `HostWriteError` (`src/review_agent/errors.py`). A timed-out `gh pr merge` may already have merged. Under D5 the error propagates with nothing written, the next poll tries again, and that contradicts "It is not tried again" (line 214; test line 429). Fix: map a runner error on the merge call to a hand-off at the head judged, and say what is recorded when the merge may have applied (see the stranded-state finding).

Also raised in run 2: "A failed or timed-out merge is not a hand-off, and a merge that landed can be recorded as one" (src/review_agent/process/subprocess_runner.py:124)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The share's denominator leaves out reviewed pull requests that the architecture counts

The architecture defines the measure as the "share of reviewed pull requests that reached a person" (`100-arch.review-loop.md:79-81`). D8 (line 262) computes handed / (handed + merged + ready) and removes `in_loop` and `ended_outside` from both sides. `ended_outside` includes pull requests a person ended, which the architecture would count as reaching a person. `in_loop` includes reviewed pull requests that never get a review (line 173), and those drop out silently. Fix: use every reviewed pull request as the denominator and print the excluded classes beside the share, or change the architecture's definition.

Also raised in run 2: "The measure's denominator is not the architecture's share" (project-documents/user/slices/104-slice.end-rule-and-the-measure.md:262)

Reviewer: haiku-xhigh, run 1

### [CONCERN] `merge_method` replaces the architecture's "whether the agent may merge" key without saying so

Architecture subsystem 2 (line 32) lists "whether the agent may merge" as a key of each section, and Open item 1 (line 117) says merging is "opt-in per repository through the existing 'whether the agent may merge' key." The design adds `merge_method` (lines 60, 205–211) and does not mention that key. The default is the same, but the configuration the architecture names is not the one the design builds. Fix: say that `merge_method` replaces the boolean and update subsystem 2 and Open item 1, or keep the boolean and add the method key.

Also raised in run 2: "`merge_method` replaces the architecture's "whether the agent may merge" key without saying so" (project-documents/user/slices/104-slice.end-rule-and-the-measure.md:205)

Reviewer: haiku-xhigh, run 1

### [CONCERN] D9's recommended answer contradicts the architecture's account of a pull request left ready

Architecture Open item 1 (line 117) says that with merging off, "a passing pull request is marked ready and left for a person." D9's recommendation ("No") keeps `ready` out of the numerator, so a pull request the architecture describes as reaching a person does not count. The PM decides this, and I am not asking for a decision. But the recommended reading disagrees with the architecture's wording, and D8 implements it. Fix: align the recommendation with the architecture, or revise the architecture's wording.

Reviewer: haiku-xhigh, run 1

### [CONCERN] `HostPort.merge` makes the host port depend on the configuration layer

`MergeMethod` lives in `config/merge_method.py` (line 111), and `HostPort.merge` takes it (line 282). Nothing under `src/review_agent/host/` imports the configuration layer today; `host/port/host_port.py` imports only host modules and `target`. The merge strategy is a host concept, and the port sits below configuration. Fix: define the strategy type under `host/port` and have config import it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The all-states listing duplicates the existing open listing, and the watcher's listing and the paging bound are not stated

`read_open_pull_requests` (`src/review_agent/host/github_open_pull_requests.py:23-44`) already pages `viewer.pullRequests` through `read_pages`. Line 114 adds `github_pull_request_listing.py` with its own pages and stop, and line 115 adds a query. `read_pages` has no stop (`src/review_agent/host/gh_calls.py:95-112`), so a second loop is needed, but the cleaner change is one read with a states argument and a stop. The watcher's `list_open_pull_requests` (`watcher.py:92`; `github.py:92`) is not mentioned. `MAX_PAGES` is 10 (`gh_calls.py:21`), so an unbounded `report` over more than 1,000 pull requests raises a `HostError`, and the design does not say so. Fix: extend the existing read; state the watcher's listing and the bound.

Also raised in run 2: "`list_pull_requests` duplicates the existing open-pull-request listing" (src/review_agent/host/github_open_pull_requests.py:23-54)

Reviewer: haiku-xhigh, run 1

### [CONCERN] An existing test pins eight GraphQL query texts, and the design's new queries break it

`test_both_modules_define_texts` asserts `len(texts(github_queries)) == 8`. Line 115 adds two query texts, so pytest fails as written. The test plan (line 364) does not mention updating the pin. Fix: list the pin in the change set and update it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The design updates the recording host, but the watcher tests run on a different host class, and the write set omits merge

Line 129 says "the tests' recording host … gains the three host methods." The watcher tests run on `PullRequestHosts` (`watch_stage.py:96`; `tests/support/pull_request_hosts.py:30`), a second `HostPort` that routes calls. Pyright strict fails on it until it has the three methods. `HostMethod` (`tests/support/recording_host.py:24-39`) and `WRITE_METHODS` (`recording_host.py:42-50`) need the new methods too. If `merge` is left out of `WRITE_METHODS`, `writes()` is empty after a merge, and the "no write" dry-run checks (lines 353, 363) pass vacuously. Fix: list all three in the change set, and have the dry-run test assert on the merge call.

Also raised in run 2: "Test doubles beyond the recording host need the new methods" (tests/support/pull_request_hosts.py:30-131)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Data Flow step 3 drops an unreadable record that D8 says is counted

Step 3 says "No record, or a record with no round: … left out." `find_round_record` returns `record=None` with `error` set for an unreadable record (`src/review_agent/round_record/find.py:31-35`), so a reader of the step cannot tell it from "no record." D8 (line 265) says the unreadable record is counted, listed, and exits 1. Read literally, step 3 undercounts silently. Fix: make step 3 test `error` first, as D8 does.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The report's host failures have no stated handling

`collect_measure` makes one listing call per host and two reads per pull request (lines 148–150). Only the unreadable record is specified (line 265). A host error on the listing or a read is not: whether the report stops, prints partial counts, or continues, and which exit code. Each new I/O path needs an explicit strategy. Fix: one sentence in D8, for example "a host error stops the report with an `error:` line and exit 1, and nothing is printed."

Also raised in run 2: "A host read failure while `report` reads each pull request has no handling" (project-documents/user/slices/104-slice.end-rule-and-the-measure.md:150)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Test Cases omit two decided behaviours that happen in normal use

(a) `check_loop_ended` row 3, a record with no round (line 168). This refusal is the common result on every poll for every operator pull request the tool has not answered, and no line in 415–444 covers it. (b) D6's rule that the end rule is never applied in the poll that ran the round (line 245). The merge-safety mitigation (line 454) depends on it, and no line covers it. Fix: add one line each: a pull request with no round record is refused with nothing read; a pull request whose round ran in this poll gets no end line until the next poll.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Risk Assessment omits the merge of a pull request with threads from a review nobody answered

D2's recommended reading (lines 179, 195) passes a pull request whose unresolved threads came from a review after the last round (test line 422). At the limit the watcher never answers that review (`check_round_can_start.py:66`), and with `merge_method` set the pull request is merged with those threads open. The architecture defines a finding as any unresolved thread by an allowed reviewer (`100-arch.review-loop.md:27`). The PM's sentence (`100-arch.review-loop.md:117`) supports the literal reading, so I am not asking for a change to D2. The design does not name this risk. Fix: add it to Technical Risks with a mitigation, or accept it in writing.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The design is heavier than its plan entry needs; the cuts are named here

The plan entry (`100-slices.review-loop.md:22`) asks for the end rule through the watcher and a command, and for the share. The design has nine decisions, sixteen new modules, and several response models. Cut:
- `--since` (line 263), its test (line 444), and the stop-at-date loop it needs. The plan asks for the share, not a window.
- The separate listing module (line 114): extend the existing read instead.
- Module splits: fold `end/end_run.py` into `end_pull_request.py`, `end/end_decision.py` into `decide_end.py`, and `measure/ending.py` into `classify_ending.py`.
- Prose that repeats a test line: line 195 (test 428), line 214 (test 429), line 229 (test 432), line 265 (test 442).
- Sections that restate other documents: Value (lines 47–51) restates the concept's third step; Interfaces Required (lines 83–98) gives the GraphQL and introspection output in full, which belongs with the fixture or the query text; the Amoeba line (337) restates Future Work.

Reviewer: haiku-xhigh, run 1

### [FAIL] A pull request with no checks passes, and with `merge_method` set it is merged

Row 7 of D2 (line 192) passes a pull request whose head has a `null` rollup and whose merge state is `CLEAN`, on the reasoning that "there is nothing to be green" (line 195). The architecture records the PM's definition of ready as "the host's checks are green" (arch line 117). With no check, that condition is not met. Treating absent check data as success is a silent fallback, which the general rules forbid. The Risk section concedes the outcome is "a merge of unchecked code" (line 450), and its only mitigation is timing (line 454). That mitigation does not cover `end` run by hand, or a repository that never has a check. Decide the case in D2: a missing check state waits or hands off, with the reason named. Change Test Cases line 428 to match.

Also raised in run 1: "The merge-before-checks mitigation does not hold in a fresh watch process, and walkthrough step 5 already runs that path" (project-documents/user/slices/104-slice.end-rule-and-the-measure.md:454)

Reviewer: haiku-xhigh, run 2

### [CONCERN] Walkthrough steps 5 and 6 need `round_limit` 1 or a round that pushed nothing, and the walkthrough never sets either

Under D1, a round that pushes below the limit ends nothing: `round {n} waits for a review` (line 172). Step 6 runs round 1 of `{pr3}` and expects `waiting:` and then `end: merged at …`. Round 1 normally pushes its fixes, and with `round_limit = 3` (step 2) that line never appears. Step 5's `end: handed to a person` for `{pr2}` has the same dependency. Both work only if step 3's `round_limit = 1` is still in place, which no step says. Fix: set `round_limit = 1` explicitly in steps 5 and 6, restore it in step 8, or name the rounds that must push nothing.

Reviewer: haiku-xhigh, run 2

### [CONCERN] `--since` produces a naive datetime that the listing cannot compare

`--since YYYY-MM-DD` is a Typer `datetime` option, which yields a naive datetime. The listing compares it with `createdAt`, which the design maps to an aware `datetime` (line 297). Every existing datetime in the code is aware UTC (`src/review_agent/round_record/round.py:30-31`, `src/review_agent/utc_time.py:10-12`). Comparing naive with aware raises `TypeError`, which is not a `ReviewAgentError`, so `report --since <date>` would traceback on every use. The design says "(UTC)" but not where the conversion happens. Fix: name the conversion (midnight UTC, made aware at the CLI) and add a Test Cases line that runs `report --since` through Typer.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The fixture the tests require does not exist

Line 366 requires "the fixture of a record written by slice 102 still parses". `tests/fixtures/` holds GitHub, worker and `gh`-version fixtures only, and record tests build records in code (`tests/test_round_record.py`). Slice 100 makes the optional-field rule the compatibility guarantee (`project-documents/user/slices/100-slice.project-scaffold-and-findings.md:256`), and the general rules require parser tests to use real output. Fix: name the fixture to create (a comment body as slice 102's writer produced it, recorded from github.com, with no `outcome`) and its path.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Turning on `merge_method` merges existing open pull requests on the next poll, which the design does not state

On an installation that already runs rounds, setting `merge_method` takes effect on the next poll for every open pull request whose last round finished without a push (D1, lines 163-164, and D6 line 233). Those pull requests merge once their checks are green and the merge state is `CLEAN`. That includes pull requests a person is still discussing, because under D2's recommended reading an unresolved thread the agent did not start does not hold a pass (line 179). The walkthrough enables the key only on the scratch repository (lines 385-399). Fix: say in D3 and in the slice 105 operator documentation that enabling the key merges existing pull requests, and name how to preview that with a dry run.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The design carries restated and cuttable scope

Cut or defer, in order of weight:
- The GraphQL text and the introspection lists (lines 83-96) copy what `src/review_agent/host/github_queries.py` will hold. Keep one line that the queries were checked, and the date.
- `--since` (lines 57, 263, 283-285, 316) is in neither the architecture nor the plan's entry for 104, which asks for "a report of the share". It adds the naive-datetime conversion, a stop condition and a CLI option. Defer it, or keep it as one line of Future Work.
- "Future work (the Amoeba room)" (line 337) restates the plan's Future Work item.
- The prose on the unreadable record (line 265) and on failed reads (line 229) repeats Test Cases lines 442 and 432.

Do not cut the merge path. The concept says "merged if it passes".

Reviewer: haiku-xhigh, run 2

### [NOTE] Integration Points says the watcher's lines are unchanged, then lists the watcher as changed

Line 342 lists "the watcher's loop and its lines" as unchanged. Line 343 lists `Watcher` and `LineLabel` as changed, and D6 adds three labels (lines 235–242). Drop "and its lines" from line 342.

Reviewer: haiku-xhigh, run 1

### [NOTE] HAS_HOOKS is handed to a person, which may refuse a merge the host would accept

Row 6 hands off every merge state other than `CLEAN`, and test line 427 names `HAS_HOOKS`. As I recall GitHub's GraphQL reference, `HAS_HOOKS` means mergeable with passing status and pre-receive hooks. I could not check that offline. If it is right, the design hands off pull requests the merge button accepts, and the share counts them. Verify before listing it as a hand-off reason.

Reviewer: haiku-xhigh, run 1

### [NOTE] The watcher's hand-off line and the refusal texts are underspecified

The format (lines 237–242) gives one hand-off parenthetical, `(merge state {state})`, which fits row 6 only. Rows 1, 2, 3 and 5 have other reasons, and walkthrough step 5 expects a line naming one unresolved thread (line 397). The refusal texts for `check_loop_ended` rows 1, 2, 3, 5 and 6 are not given (lines 165–172); row 4's text is at line 227 and row 7's at line 172. Fix: give the parenthetical for each hand-off reason and each refusal text.

Reviewer: haiku-xhigh, run 1

### [NOTE] `findings` does not show how a pull request ended

`findings` prints each round through `_round_line` (`src/review_agent/findings_report.py:82-94`), which does not read an outcome. After an outcome, `findings` shows the rounds without how the pull request ended, though the architecture requires the record to hold that (`100-arch.review-loop.md:39`). Say whether `findings` shows the outcome.

Reviewer: haiku-xhigh, run 1

### [NOTE] `host/github.py` passes the size guideline once the three methods are added

`github.py` is 296 lines. Three delegating methods with docstrings add about 15, past the ~300-line guideline. Line 113 says the methods "only call these" without counting. Name where the added lines go.

Reviewer: haiku-xhigh, run 1

### [NOTE] The BLOCKED case is not verified the way the design says

Line 99 says the pending check, the unreported required check, and `BLOCKED` "are met in the walkthrough or in recorded fixtures." The walkthrough excludes a blocked merge state (line 411), and the fixture list (line 364) covers a passing, failing, pending and check-less pull request, not `BLOCKED`. Correct the claim or add the fixture.

Reviewer: haiku-xhigh, run 1

### [NOTE] A draft is recorded as a permanent hand-off

Row 3 hands off any draft. The outcome then stops rounds (D6), and the share counts the draft as having reached a person (D8). A draft its author has not finished is recorded as a hand-off and counted. Say whether that is intended, or make a draft a wait.

Reviewer: haiku-xhigh, run 1

### [NOTE] Frontmatter `dateUpdated` is after today

`dateUpdated: 20261201`; today is 2026-11-30.

Reviewer: haiku-xhigh, run 1

### [NOTE] The plan's slice 105 entry does not list 104, and the Amoeba line reads as a seam the architecture does not build

Provides-to-105 (line 336) and the frontmatter interface (line 10) assume 105 gets this slice's watcher and merge, but the plan's 105 entry lists Dependencies [103] (`100-slices.review-loop.md:23`). Line 337 calls Outcome and the hand-off "the two places a hand-off is decided," which reads as the seam the architecture says is not built (`100-arch.review-loop.md:103`). Add 104 to 105's dependencies in the plan, and reword line 337 as a note.

Reviewer: haiku-xhigh, run 1

### [PASS] The symbols the design relies on exist, and `check_pull_request` is the one change it names

Checked: `read_round_context` (`review_state.py:24`), `HostPort.read_review_threads` and `read_comments` (`host/port/host_port.py:30,34`), `find_round_record` (`round_record/find.py:15`), `RoundRecordWriter` (`round_record/writer.py:19`), `check_round_can_start` (`round/check_round_can_start.py:31`), `check_unattended_round` (`round/check_unattended_round.py:11`), `hand_off_reason` (`round/hand_off_reason.py:14`), `Workspace.run_lock` (`workspace/workspace.py:78`), `Watcher` (`watch/watcher.py:29`), `repository_key` (`config/load.py:65`), `RoundRefusedError` (`errors.py:54`). `check_pull_request` is private (`_check_pull_request`, line 73), so "becomes public" is the change the design needs.

Reviewer: haiku-xhigh, run 1

### [PASS] The optional `outcome` field follows slice 100's rule

`RoundRecord` and `Round` both set `extra="ignore"` (`round_record/round_record.py:15`, `round_record/round.py:16`), so a reader that predates `outcome` ignores it, as line 326 says. `schema_version` stays 1. Slice 100's rule (`100-slice.project-scaffold-and-findings.md:256`) allows an optional field this way.

Reviewer: haiku-xhigh, run 1

### [NOTE] The draft merge state is not verified

Row 3 (line 188) and Test Cases line 424 hand a draft to a person. The design's introspection lists seven `MergeStateStatus` values and none for a draft. If a draft's readiness read returns a value the enum does not hold, `read_merge_readiness` raises `HostError` (line 322), and `end` on a draft fails instead of handing off. Record what a draft's read returns before the test is written. I did not check this live.

Reviewer: haiku-xhigh, run 2

### [NOTE] The `end` refusal for a merged outcome does not match D5

D5 (line 227) says `end` refuses a record with an outcome with `the pull request ended: {result}`. D1 checks the pull request first (step 2, line 167), and for a merged pull request that check refuses with `is merged, not open` (`check_round_can_start.py:76-79`). The `ready` case in the walkthrough is correct. State which message wins for merged pull requests.

Reviewer: haiku-xhigh, run 2

### [NOTE] The watch line templates do not cover the hand-off reasons

`waiting:` always reads "the host's checks are pending", but `wait` (row 4, line 189) also covers a merge state of `UNKNOWN` with passing checks (Test Cases line 425). The `handed to a person (merge state {state})` template fits row 6 only. Rows 1, 2, 3 and 5 hand off for other reasons: the head moved, threads are unresolved, the pull request is a draft, checks failed. Walkthrough step 5 expects "naming one unresolved thread" (line 397), which the template does not produce. Give the reason text for each row.

Reviewer: haiku-xhigh, run 2

### [NOTE] The import guard does not cover the new packages

`tests/test_imports.py:4-17` keeps listed library packages free of typer and the CLI, and the list does not include the design's new `end` and `measure` packages (lines 120-126). Add them to the list in the implementation step.

Reviewer: haiku-xhigh, run 2

### [NOTE] `host/github.py` cannot take three methods within the file-size rule

`src/review_agent/host/github.py` is 296 lines. Three delegating methods with docstrings (design line 113) add about 12 lines, past the ~300-line guideline. Name where the helpers go, or accept the overage.

Reviewer: haiku-xhigh, run 2

### [NOTE] `decide_end` takes `last_round` but needs every round's verdicts

Row 2 needs the verdict thread ids of every round, but `decide_end` receives only `last_round`. The record is available through `context.round_record` (`src/review_agent/round_context.py:14-21`). Say that row 2 reads `context.round_record`, or drop `last_round` from the signature.

Reviewer: haiku-xhigh, run 2

### [NOTE] A held run lock fails the poll for each waiting pull request

`end_pull_request` takes the run lock for every pull request the rule applies to, waiting ones included (lines 234, 252). While a person's `respond` holds the lock, each poll that reaches such a pull request logs an error and marks the poll failed (`src/review_agent/watch/watcher.py:117-125`), and `watch --once` exits 1. Slice 103 D4 accepts this for rounds. Here it recurs on every poll of a waiting pull request. Decide whether a held lock skips that pull request's end check for the poll, and say so.

Reviewer: haiku-xhigh, run 2

### [NOTE] Merge, merge state and listing are unverified on ghe.com

The design defers the ghe.com check to the first run there (line 99), and the architecture names ghe.com (arch line 119). Merging is the first irreversible write, so say that `merge_method` is not set on that host until the walkthrough has run there.

Reviewer: haiku-xhigh, run 2

### [NOTE] The dependency note says the plan listed 102 only

The plan's entry for 104 already reads "Dependencies: [102, 103]" (`project-documents/user/architecture/100-slices.review-loop.md:22`). Remove the sentence saying the plan listed 102 only and the "now lists both" note.

Reviewer: haiku-xhigh, run 2

### [PASS] Named existing code exists as described

I checked the named items: `read_round_context` (`src/review_agent/review_state.py:24`), `read_review_threads` and `read_comments` (`src/review_agent/host/port/host_port.py:30,34`), `find_round_record` (`src/review_agent/round_record/find.py:15`), `RoundRecordWriter` (`src/review_agent/round_record/writer.py:19`), `check_unattended_round` (`src/review_agent/round/check_unattended_round.py:11`), `hand_off_reason` (`src/review_agent/round/hand_off_reason.py:14`), `Workspace.run_lock` (`src/review_agent/workspace/workspace.py:78`), `Watcher` (`src/review_agent/watch/watcher.py:29`), and `repository_key` (`src/review_agent/config/load.py:65`). `check_pull_request` is `_check_pull_request` today (`src/review_agent/round/check_round_can_start.py:73`), so "becomes public" is accurate. `RoundRecord` and `Round` ignore extra keys (`round_record.py:15`, `round.py:16`), which supports slice 100's optional-field rule for `outcome`. Dependency direction is correct as designed: `end/` and `measure/` depend on `round/`, `host/` and `workspace/`, `watch/` depends on `end/`, and nothing depends back.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 30689 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 134
- Tokens — prompt / cached / cache write / completion / reasoning: 7362824 / 6892285 / 470419 / 356241 / not computed
- Duration: 1544.1 s
- Cost: $1.35
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
