---
docType: review
layer: project
reviewType: code
slice: end-rule-and-the-measure
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: PASS
verdictSource: derived
sourceDocument: project-documents/user/slices/104-slice.end-rule-and-the-measure.md
aiModel: haiku-line-pass
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261201
dateUpdated: 20261201
reviewedSha: 7770c874452b8f4f490b7857b61e61187f39e2e8
reviewedBlob: c96d4b69504d321118a5f337cd7d48078dd41828
reviewedBlobCurrent: true
revision_number: 2
injected: []
filesRead:
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/watch/decide_watch.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round_record/writer.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/measure.py"
  - "src/review_agent/end/end_pull_request.py"
  - "src/review_agent/host/github_responses/status_check_rollup.py"
  - "src/review_agent/end_report.py"
  - "src/review_agent/watch/end_line.py"
  - "tests/load/test_open_pull_requests_load.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/cli.py"
searches:
  - "grep RepositoryData|HostError|_pull_request_of|headRefOid in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files **/{merge-readiness-*.json,authored-pull-requests-page-*.json,round-record-slice-102.md,viewer.json,updateIssueComment.json} in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^from|^import|def block|def comment\\( in /Users/manta/source/repos/manta/agent-kit/tests/test_round_record.py"
  - "grep def (load_fixture|run_lock|identify_operator)|class ReplayingCommandRunner in /Users/manta/source/repos/manta/agent-kit"
  - "grep def labelled|def listed|def _workspace|def report_errors|^PAGE_SIZE|request_review_from|REPOSITORIES_KEY = |def next_round_number|def last_round|def hand_off_reason in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep request_review_from|round_limit in /Users/manta/source/repos/manta/agent-kit"
  - "grep def repository_key|def lookup_repository|split\\(|partition\\(|def _key|lower\\(\\) in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config"
  - "grep ^## |^### |slice 10[1-4]|watch|respond in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep CHANGELOG in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/104-tasks.end-rule-and-the-measure.md"
  - "grep review-agent end|review-agent report|merge_method in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "list_files tests/load/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep load|tests/load|pytest -m in /Users/manta/source/repos/manta/agent-kit/.github"
  - "grep def test_|import|authored|list_pull_requests|merge in /Users/manta/source/repos/manta/agent-kit/tests/load"
  - "grep extra=|SCHEMA_VERSION = |class RoundRecord\\(|schema_version in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round_record"
  - "grep Unreadable round records|def state_dir|def home|self\\.home|hand_off_reason\\(|def _record_with|return self\\._write\\(OutcomeResult\\.READY\\)|headRefOid mergeStateStatus in /Users/manta/source/repos/manta/agent-kit/src"
turns: 31
promptTokens: 2236706
cachedTokens: 1967472
cacheWriteTokens: 269204
completionTokens: 107836
durationSeconds: 468.4
costUsd: 0.394346
runId: run-20261201-p6-ad31ae49
squadronVersion: 0.24.48
findings:
  - id: F001
    severity: note
    category: correctness
    summary: "`_record_with` silently drops an outcome when a round is rewritten"
    location: "src/review_agent/round_record/writer.py:102-110"
  - id: F002
    severity: note
    category: correctness
    summary: "READY is recorded on the judged head, after a window in which the head can move"
    location: "src/review_agent/end/end_pull_request.py:117-131"
  - id: F003
    severity: note
    category: architectural-decay
    summary: "`merge_readiness_pull_request.py` declares a field nothing reads"
    location: "src/review_agent/host/github_responses/merge_readiness_pull_request.py:17"
  - id: F004
    severity: note
    category: architectural-decay
    summary: "The outcome-to-text branches are written twice"
    location: "src/review_agent/end_report.py:100-121"
  - id: F005
    severity: note
    category: consistency-rot
    summary: "\"Unreadable round records\" also lists hand-offs that have no reason"
    location: "src/review_agent/measure_report.py:23"
  - id: F006
    severity: note
    category: other
    summary: "`report` cannot complete for an operator above the search result cap"
    location: "src/review_agent/host/github_authored_pull_requests.py#read_authored_pull_requests"
  - id: F007
    severity: note
    category: type-contract-debt
    summary: "Fallbacks and an unchecked Optional in `_result`"
    location: "src/review_agent/end_report.py:97-112"
  - id: F008
    severity: pass
    category: correctness
    summary: "The merge call is safe as written"
    location: "src/review_agent/host/github_merge.py#merge"
  - id: F009
    severity: pass
    category: correctness
    summary: "The watcher cannot run a round on an ended pull request"
    location: "src/review_agent/watch/decide_watch.py#decide_watch"
  - id: F010
    severity: note
    category: architectural-decay
    summary: "`HostError` may be left unused in `github.py` after `_pull_request_of` moved out"
    location: "src/review_agent/host/github.py"
  - id: F011
    severity: note
    category: correctness
    summary: "`test_an_outcome_time_is_converted_to_utc` uses `timedelta` and `timezone` without a visible import"
    location: "tests/test_round_record.py#test_an_outcome_time_is_converted_to_utc"
  - id: F012
    severity: note
    category: architectural-decay
    summary: "`headRefOid` is requested and modelled but never read"
    location: "src/review_agent/host/github_responses/merge_readiness_pull_request.py"
---

# Review: code — slice 104

**Verdict:** PASS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 11 findings | $0.3532 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 3 findings | $0.0412 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | test-debt | CONCERN | src/review_agent/host/github_authored_pull_requests.py\#read_authored_pull_requests | No load test for the new network paths |
| haiku-xhigh | performance-resource | CONCERN | src/review_agent/measure.py:132-134 | `report` reads comments for every authored pull request, one at a time |

## Findings

### [NOTE] `_record_with` silently drops an outcome when a round is rewritten

`_record_with` replaces a round with the same number by the caller's `Round`. A caller's round is built fresh, so `outcome` is `None`, and writing an existing round drops any outcome it held. No current path does this. The end rule writes to the last round, attended runs start a new number, and a crashed round is `STARTED`, which cannot carry an outcome. But the "no second end" guarantee (D5) depends on outcomes surviving later writes. Carry `existing.outcome` forward here, or refuse to replace a round that has one.

Reviewer: haiku-xhigh

### [NOTE] READY is recorded on the judged head, after a window in which the head can move

`apply()` reads the threads and the merge readiness, decides, and then writes `ready` with the judged head (`_pass`, line 131). A push between those reads and the write records `ready` for an older commit. The watcher will not judge the new head, because `check_loop_ended` refuses any recorded outcome. The merge path is protected by `--match-head-commit`. The READY path is not. Re-read the head before the write, or record the window as accepted in the design.

Reviewer: haiku-xhigh

### [NOTE] `merge_readiness_pull_request.py` declares a field nothing reads

`headRefOid` is requested in `MERGE_READINESS_QUERY` (`github_queries.py:108`) and declared here, but `github_merge.read_merge_readiness` takes the head from `commit.oid`. Remove the field and the query term, or use it as an explicit cross-check.

Reviewer: haiku-xhigh

### [NOTE] The outcome-to-text branches are written twice

`end_report._result` and `_would` (lines 100–121) and `watch/end_line._would` and `_did` (`end_line.py:32-51`) each branch on dry run, on the decision, and on the outcome, with the same cases in each. The wording differs, and only `ready_hint` is shared. A new outcome or a wording change needs two edits. Map the decision and outcome to one structured value, and let each renderer format it.

Reviewer: haiku-xhigh

### [NOTE] "Unreadable round records" also lists hand-offs that have no reason

`collect_measure` puts a hand-off with no reason into `unreadable` (`measure.py:143-149`), so the report lists it under "Unreadable round records:". That record is readable, and the heading misleads the reader. Rename the section, or give these cases their own list.

Reviewer: haiku-xhigh

### [NOTE] `report` cannot complete for an operator above the search result cap

The new guard fails correctly when the search matched more pull requests than it read. I believe GitHub search returns at most 1,000 results per query. I could not verify the GraphQL limit from this session. If the limit applies, an operator with more than 1,000 authored pull requests in one repository gets the same error on every run, and nothing documents it. Document the limit next to the guard, or narrow the query so each stays under the cap.

Reviewer: haiku-xhigh

### [NOTE] Fallbacks and an unchecked Optional in `_result`

The `MERGED` branch formats `repository.merge_method`, which is typed `MergeMethod | None`, with no None check. A violated invariant would print `(None)`. The hand-off branch uses `reason or ""` and then `if reason else label`, which silently drops a missing reason. The `Outcome` validator makes that unreachable, and the rule against silent fallbacks says to fail rather than print. The decision line also derives its display text with `.replace('_', ' ')` on an enum value (line 97), so renaming a value would change user-visible output silently.

Reviewer: haiku-xhigh

### [PASS] The merge call is safe as written

The argv is a list, so there is no shell. The call passes `--match-head-commit` with the judged head, and it sets neither `--delete-branch` nor `--auto`. It runs only when the section sets `merge_method`. The merged state is read back from the host after the call, not inferred from the exit code.

Reviewer: haiku-xhigh

### [PASS] The watcher cannot run a round on an ended pull request

`decide_watch` calls `check_unattended_round`, which now refuses any outcome on the last round (`decide_watch.py:36`). So `_run_due_round` never runs `run_round` for a pull request whose loop has ended. The end rule runs only on a poll where `decision.run` is false, as the `_attend` docstring says.

Reviewer: haiku-xhigh

### [NOTE] `HostError` may be left unused in `github.py` after `_pull_request_of` moved out

The diff removes `_pull_request_of`, which was the only use of `HostError` in the shown hunks, but leaves `from review_agent.errors import HostError, HostWriteError` in place. If no other method in the file uses `HostError`, ruff will flag F401. I could not read the rest of the file to confirm.

Reviewer: haiku

### [NOTE] `test_an_outcome_time_is_converted_to_utc` uses `timedelta` and `timezone` without a visible import

The test calls `timezone(timedelta(hours=2))`. The shown hunk does not include the file's import block (lines 1–5). If `timedelta` or `timezone` is not imported there, the test fails with a NameError.

Reviewer: haiku

### [NOTE] `headRefOid` is requested and modelled but never read

`MERGE_READINESS_QUERY` fetches `headRefOid`, and `MergeReadinessPullRequest` declares it. `read_merge_readiness` takes the head from `commits.nodes[0].commit.oid` instead, so the field is dead weight in the response. Removing it from the query and the model would make the one source of the head explicit. This is a cleanup, not a defect.

Reviewer: haiku

### Run Digest

- Response length: 6290 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 31
- Tokens — prompt / cached / cache write / completion / reasoning: 2236706 / 1967472 / 269204 / 107836 / not computed
- Duration: 468.4 s
- Cost: $0.39
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
