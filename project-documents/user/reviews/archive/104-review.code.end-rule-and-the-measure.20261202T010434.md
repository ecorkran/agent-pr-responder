---
docType: review
layer: project
reviewType: code
slice: end-rule-and-the-measure
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/104-slice.end-rule-and-the-measure.md
aiModel: haiku-line-pass
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261201
dateUpdated: 20261201
reviewedSha: 28a444c48c67719356f279303a7d4c4be3652322
reviewedBlob: 3388a2af0ab2485bb1332e3996ce2f22e2af0489
reviewedBlobCurrent: true
injected: []
filesRead:
  - "src/review_agent/end/end_pull_request.py"
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/measure.py"
  - "src/review_agent/round_record/writer.py"
  - "src/review_agent/watch/decide_watch.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "src/review_agent/config/config.py"
  - "tests/load/test_open_pull_requests_load.py"
  - "tests/load/test_github_paging_load.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/repository_config.py"
searches:
  - "list_files **/*104* in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "grep D1|due|unanswered|no further round|merge_method|D2|D9 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "grep HANDED_TO_PERSON|hand_off_reason\\( in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep ^from review_agent|^import review_agent in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/port"
  - "grep lower\\(\\)|casefold|duplicate in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config"
  - "list_files **/* in /Users/manta/source/repos/manta/agent-kit/tests/load"
  - "list_files **/{merge-readiness-passing,merge-readiness-failing,merge-readiness-pending,merge-readiness-no-checks,authored-pull-requests-page-1,authored-pull-requests-page-2,round-record-slice-102,viewer,updateIssueComment}.* in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def next_round_number|def last_round in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/record_facts.py"
  - "grep def exit_error|def read_call|def build_argv|GH_TIMEOUT_SECONDS|WRITE_CALL in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep def labelled|def listed|def escape_control_characters in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep HostError|TargetError|logger|logging in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github_open_pull_requests.py"
  - "grep HostError in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github.py"
  - "grep def ready_hint|merge_method_hint\\(|def _pass|def read_authored_pull_requests|def classify_ending|has_outcome|def check_loop_ended|raise RoundRefusedError\\(f\"round \\{last.number\\} waits|def latest_hand_off_reason|def _reason|def collect_measure|sections_without_merge=|def _end_or_idle|def merge\\(|def\u2026 in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep _pull_request_of|_checked_url|_record_writer|_print_decision|_examine\\(|_attend\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep REPOSITORY_KEY\\s*=|REF\\s*=|PullRequestRef\\( in /Users/manta/source/repos/manta/agent-kit/tests/support"
turns: 39
promptTokens: 2433909
cachedTokens: 2126698
cacheWriteTokens: 307179
completionTokens: 120252
durationSeconds: 510.2
costUsd: 0.499894
runId: run-20261201-p6-ad31ae49
squadronVersion: 0.24.48
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "Hints name the lowercased section, not the one the file has"
    location: "src/review_agent/end_report.py:128-130"
  - id: F002
    severity: concern
    category: error-handling-observability
    summary: "One hand-off without a reason aborts the whole report"
    location: "src/review_agent/measure.py:139-141"
  - id: F003
    severity: concern
    category: correctness
    summary: "A `merging` marker on a merged pull request is refused and never closed"
    location: "src/review_agent/end/check_loop_ended.py#check_loop_ended"
  - id: F004
    severity: note
    category: architectural-decay
    summary: "`has_outcome` is always False in `classify_ending`"
    location: "src/review_agent/measure.py:49-50"
  - id: F005
    severity: note
    category: architectural-decay
    summary: "`headRefOid` is fetched and required but never read"
    location: "src/review_agent/host/github_responses/merge_readiness_pull_request.py:17"
  - id: F006
    severity: note
    category: performance-resource
    summary: "`report` makes one serial comments read per authored pull request"
    location: "src/review_agent/measure.py:131"
  - id: F007
    severity: note
    category: consistency-rot
    summary: "Two classes in one file"
    location: "src/review_agent/end/end_pull_request.py:37-86"
  - id: F008
    severity: pass
    category: correctness
    summary: "Decision logic follows the design's order"
    location: "src/review_agent/end/decide_end.py#decide_end"
  - id: F009
    severity: pass
    category: security-hygiene
    summary: "The merge call is pinned to the judged head"
    location: "src/review_agent/host/github_merge.py#merge"
  - id: F010
    severity: note
    category: test-debt
    summary: "A test named \"writes nothing\" never checks for writes"
    location: "tests/test_end_report.py#test_waiting_says_why_and_writes_nothing"
  - id: F011
    severity: note
    category: dependency-config-debt
    summary: "Removed imports and helpers may leave unused imports or dangling references"
    location: "src/review_agent/host/github.py"
  - id: F012
    severity: note
    category: test-debt
    summary: "Test fixtures referenced by the new tests do not appear in the diff"
    location: "unverified"
---

# Review: code — slice 104

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 9 findings | $0.4546 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 5 findings | $0.0453 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | test-debt | CONCERN | src/review_agent/host/github_authored_pull_requests.py:24 | No load test for the new network paths |
| haiku | test-debt | CONCERN | tests/test_watcher_end.py\#test_an_ended_pull_request_below_its_limit_gets_no_round_line | A watcher test named "gets no round line" asserts that a "no round" line is printed |

## Findings

### [CONCERN] Hints name the lowercased section, not the one the file has

`ready_hint` passes `repository_key(run.context.ref)`, which lowercases (`config/load.py:65-67`). The measure's "not merging" list does the same with `Config.repositories` keys, which are lowercased (`config/config.py:49-54`, `measure.py:150-152`). `merge_method_hint` (`config/merge_method_hint.py:11-20`) then prints `[repositories."<lowercase key>"]`.

Lookup is case-insensitive, so a section written `[repositories."github.com/Azure/repo"]` works today. A person who follows the hint creates a second section, and `_check_keys` rejects it with "name the same repository" (`config/config.py:40-46`). The failure is loud, not silent, but the hint is wrong for every repository with capitals in its name. The tests only use lowercase keys (`tests/support/watch_stage.py:21`, `tests/test_end_report.py`), so nothing catches it. Fix: keep the key as the file wrote it (the loader has the originals before lowercasing) and pass that to the hint. Add a mixed-case test.

Reviewer: haiku-xhigh

### [CONCERN] One hand-off without a reason aborts the whole report

`latest_hand_off_reason` raises `RoundRecordError` when a `handed_to_person` round has no reason (`measure.py:181-186`). `collect_measure` does not catch it, so `report` prints no counts and exits 1. Every other per-record problem is listed apart under `unreadable`, "apart from every count" (`measure.py:85`). The `collect_measure` docstring (`measure.py:113-118`) names only configuration and host errors.

`Round` has no validator that requires a reason (`round_record/round.py:17-29`). The production writers always set one (`round/hand_off.py:31-33`, `round/write_round.py:170`, `round/short_runs.py:29-30`), so the trigger is an edited or corrupt record. Fix: catch it per record and add it to `unreadable`, or document it in `Raises`. The existing test calls `latest_hand_off_reason` directly and never reaches `collect_measure`, so add a test that does.

Reviewer: haiku-xhigh

### [CONCERN] A `merging` marker on a merged pull request is refused and never closed

`check_loop_ended` calls `check_pull_request(operator, pull_request)`, which refuses any pull request that is not open, before it reaches the `OutcomeResult.MERGING` branch. The docstring says a `merging` marker is "closed by the end rule", but that only holds while the pull request is open. The case `test_a_failed_write_of_merged_raises_and_the_record_holds_merging` leaves exactly this state: the merge succeeded on the host, the `merged` write failed, and the record holds `merging` on a merged pull request. Every later `end` run is then refused with "not open", so the marker is never turned into `merged`. `measure` still counts it as merged through `classify_ending`. Checking the `merging` branch before the open-state check, or stating the limitation in the docstring, would make the intent explicit.

Reviewer: haiku

### [NOTE] `has_outcome` is always False in `classify_ending`

By line 49, `_was_handed` has already returned for any hand-off outcome, and READY and MERGED have returned too. So the outcome is `None` or `MERGING`, and `has_outcome` is always False. Line 50 is equivalent to `if state is not PullRequestState.OPEN:`. The behaviour is right, and `no-outcome-closed` and `merging-on-closed` cover it, but the variable says the opposite of what happens. Simplify it and keep the D4 comment.

Reviewer: haiku-xhigh

### [NOTE] `headRefOid` is fetched and required but never read

`MERGE_READINESS_QUERY` requests `headRefOid` (`host/github_queries.py:108`), and the model requires it. `read_merge_readiness` takes the head from `commits.nodes[0].commit.oid` instead. Either drop the field from the query and the model, or use it as the cross-check. As written, a missing field fails the whole read for no benefit.

Reviewer: haiku-xhigh

### [NOTE] `report` makes one serial comments read per authored pull request

`collect_measure` calls `read_comments` for every pull request the operator opened in each configured repository, one after another. The listing bound is per repository, as the design says, so the total is not bounded across repositories. Each call is a `gh` subprocess with a 60-second timeout. That is acceptable for a report, but per the profiling rule, measure a realistic count before optimizing.

Reviewer: haiku-xhigh

### [NOTE] Two classes in one file

`EndRun` (a model) and `_Ending` (a service) share a file. `measure.py` does the same with `Measure` and `Ending` (lines 23 and 74). The Python rules ask for one class per file for models and services. Enums may be exempt, so this is a note. Moving `EndRun` to its own module would match the rule.

Reviewer: haiku-xhigh

### [PASS] Decision logic follows the design's order

`decide_end` checks D2's rows 1 to 8 in order, and `check_loop_ended` checks D1's conditions 1 to 7 in order. A `merging` marker skips conditions 5 to 7, as D1 says. I checked both against the slice text (`project-documents/user/slices/104-slice.end-rule-and-the-measure.md`, lines 145-173) and the working-tree code.

Reviewer: haiku-xhigh

### [PASS] The merge call is pinned to the judged head

The argv is a list, so there is no shell. The method is an enum, and `--match-head-commit` pins the merge to the head that was judged. There is no `--admin`, `--auto` or `--delete-branch`. The `merging` marker is written before the call, and the read after the call decides between `merged` and a hand-off (`end/end_pull_request.py:127-139`).

Reviewer: haiku-xhigh

### [NOTE] A test named "writes nothing" never checks for writes

The test asserts only on the rendered `Result` line. It never inspects `stage.host.writes()`, so the name promises a property the test does not check. Adding `assert stage.host.writes() == []` would close the gap.

Reviewer: haiku

### [NOTE] Removed imports and helpers may leave unused imports or dangling references

`_pull_request_of` moved out of `github.py`, and its `HostError` and `RepositoryData` dependencies were removed from that file. The visible hunks do not show whether `HostError` is still used elsewhere in `github.py`. The same applies to `HostError` in `src/review_agent/host/github_open_pull_requests.py`, which keeps its import after `_checked_url` was removed. An unused import would fail `ruff check`, which the project requires in CI. I could not confirm either way from the diff.

Reviewer: haiku

### [NOTE] Test fixtures referenced by the new tests do not appear in the diff

The new tests load `merge-readiness-passing.json`, `merge-readiness-failing.json`, `merge-readiness-pending.json`, `merge-readiness-no-checks.json`, `authored-pull-requests-page-1.json`, `authored-pull-requests-page-2.json` and `round-record-slice-102.md`. None of these files is in the diff, and I could not check whether they exist. If any is missing, the tests that load it fail before they assert anything.

Reviewer: haiku

### Run Digest

- Response length: 7756 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 39
- Tokens — prompt / cached / cache write / completion / reasoning: 2433909 / 2126698 / 307179 / 120252 / not computed
- Duration: 510.2 s
- Cost: $0.50
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
