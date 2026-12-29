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
reviewedSha: 5675570eb3468af9eaf7cb065e41b73003e8c97b
reviewedBlob: d30cd3939d08a7e159de582505288b32832707bc
reviewedBlobCurrent: true
revision_number: 1
injected: []
filesRead:
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/round_record/writer.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/host/github_responses/connection.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/host/github_open_pull_requests.py"
  - "src/review_agent/round/hand_off_reason.py"
  - "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "tests/load/test_open_pull_requests_load.py"
  - "tests/load/test_github_paging_load.py"
  - "src/review_agent/host/github.py"
  - "tests/test_decide_watch.py"
  - "src/review_agent/measure.py"
  - "src/review_agent/host/github_authored_pull_requests.py"
  - "src/review_agent/watch/end_line.py"
  - "src/review_agent/host/github_responses/merge_readiness_pull_request.py"
searches:
  - "grep def repository_key|def lookup_repository|lower\\(\\)|def load_config in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config"
  - "grep _check_pull_request|_record_writer\\b|_pull_request_of|_summary_line\\b|_checked_url|_examine\\(|_print_decision in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/fixtures/{authored-pull-requests-page-1.json,authored-pull-requests-page-2.json,merge-readiness-passing.json,merge-readiness-failing.json,merge-readiness-pending.json,merge-readiness-no-checks.json,round-record-slice-102.md,updateIssueComment.json,viewer.json} in /Users/manta/source/repos/manta/agent-kit"
  - "grep def load_fixture in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/fixtures/github/*.{json,md} in /Users/manta/source/repos/manta/agent-kit"
  - "grep HostError|HostWriteError|RepositoryData|PullRequestRef\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github.py"
  - "list_files project-documents/user/**/104-*design*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^from datetime|^from functools|^from review_agent\\.errors|UTC|def _workspace|partial in /Users/manta/source/repos/manta/agent-kit/src/review_agent/cli.py"
  - "grep def run_lock|def home|def state_dir|class Workspace in /Users/manta/source/repos/manta/agent-kit/src/review_agent/workspace"
  - "list_files project-documents/**/*104*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep D2|D1\\b|D5|D6|D8|D9|row in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "grep ^def (labelled|listed)|^def escape_control_characters|^from review_agent|^import in /Users/manta/source/repos/manta/agent-kit/src/review_agent/report_layout.py"
  - "grep review_agent\\.(config|end|round|measure|watch|round_record)\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep class \\w+\\(|raise \\w+Error\\(|timed out|could not start|FileNotFound|OSError in /Users/manta/source/repos/manta/agent-kit/src/review_agent/process.py"
  - "grep class \\w+\\(ReviewAgentError\\)|class ReviewAgentError in /Users/manta/source/repos/manta/agent-kit/src/review_agent/errors.py"
  - "grep CommandTimedOutError\\(|CommandStartError\\( in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep class PullRequestState|OPEN|CLOSED|MERGED in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/port/pull_request_state.py"
  - "list_files tests/load/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep load|tests/load in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "grep . in /Users/manta/source/repos/manta/agent-kit/src/review_agent/cli.py"
  - "grep tests/load|load test|load-test|test_.*_load in /Users/manta/source/repos/manta/agent-kit"
  - "grep load in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/103-tasks.notice-reviews.md"
  - "grep tests/load|pytest in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^def (rounds_written|fixed_clock|open_thread|seed_record|add_review|recorded_rounds|watch_line|watch_stage|run_stage|recorded_round|empty_threads|host_calls|mutation_argv|threads_argv|viewer_argv|comments_argv|result|section|repository_config|pull_request|open_pull_requests_argv)\\(|^(RUN_URL|URL|OPE\u2026 in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def fail\\(|def methods\\(|def writes\\(|on_call|after: bool|def seed\\(|def review\\(|def answers\\(|def run\\(|def rounds\\(|local: |def local|class LocalRepo|head: str|workspace|UPDATE_COMMENT_MUTATION =|def recorded\\(|def lookup\\(|def review\\(|def round_\\(|def writer_over|def record_on|def host\\(|STARTE\u2026 in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep RoundRecordWriter|HostPort|HostPort\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/run_round.py"
  - "grep ^from review_agent\\.round_record import|Outcome|RoundState|RoundRecordLookup|find_round_record|last_round in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round_record/__init__.py"
  - "grep UPDATE_COMMENT_MUTATION|def update_comment|mutation_argv in /Users/manta/source/repos/manta/agent-kit"
  - "grep recorded_rounds|REPOSITORY_KEY|^from datetime|^import pytest|^from tests\\.support\\.host_setup|^from tests\\.support\\.watch_stage in /Users/manta/source/repos/manta/agent-kit/tests/test_watcher.py"
  - "grep ^from datetime|^import pytest|timezone|timedelta in /Users/manta/source/repos/manta/agent-kit/tests/test_round_record.py"
  - "grep ^\\s+(id|head_ref|head_sha|is_draft|author_login|is_cross_repository|viewer_permission|base_ref|url|state|ref|repository|operator|pull_request|round_record)\\s*: in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep ^def (ready_hint|_would|_result|_did|_ready_sentence|end_line|render_end_report)\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
turns: 55
promptTokens: 4312121
cachedTokens: 4022314
cacheWriteTokens: 289755
completionTokens: 131442
durationSeconds: 567.3
costUsd: 0.59235
runId: run-20261201-p6-ad31ae49
squadronVersion: 0.24.48
findings:
  - id: F001
    severity: concern
    category: correctness
    summary: "A reason-less hand-off drops out of both sides of the share"
    location: "src/review_agent/measure.py:143-151"
  - id: F002
    severity: note
    category: architectural-decay
    summary: "`headRefOid` is requested and validated but never read"
    location: "src/review_agent/host/github_responses/merge_readiness_pull_request.py:17"
  - id: F003
    severity: note
    category: correctness
    summary: "Empty hand-off reason would escape the watcher's handler"
    location: "src/review_agent/round/hand_off_reason.py:25"
---

# Review: code — slice 104

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 5 findings | $0.5520 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 1 findings | $0.0404 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | test-debt | FAIL | src/review_agent/host/github_authored_pull_requests.py:24 | New paged listing has no load test |
| haiku-xhigh | architectural-decay | CONCERN | src/review_agent/watch/end_line.py:8 | Watch module imports from the report module, and the outcome-to-text mapping is written twice |
| haiku | test-debt | CONCERN | tests/test_end_report.py\#test_waiting_says_why_and_writes_nothing | Test name claims "writes nothing" but the test never checks writes |

## Findings

### [CONCERN] A reason-less hand-off drops out of both sides of the share

When `latest_hand_off_reason` raises for a handed round with no reason, the pull request is added to `unreadable`, and `continue` skips `counts[ending] += 1`. It therefore counts on neither side: it is missing from `handed_to_person` and from `reviewed`. D8 (slice doc, line 237) defines a reviewed pull request as one "whose round record holds at least one round", and the share (line 244) is `(handed_to_person + ended_outside) / reviewed`. This record holds a round and reached a person, so the share uses a set the design does not define. The report does list the pull request, so the omission is visible, but the record parses (`Round.reason` is optional, `round.py:26`), so the "Unreadable round records" label is also inaccurate. `test_a_hand_off_with_no_reason_is_listed_apart_not_raised` pins this behavior, so it was deliberate. Either count it as handed, with a visible "no reason recorded" line rather than placeholder text in the reason column, or amend D8 and rename the section.

Reviewer: haiku-xhigh

### [NOTE] `headRefOid` is requested and validated but never read

`MERGE_READINESS_QUERY` selects `headRefOid`, and `MergeReadinessPullRequest` requires it. `github_merge.read_merge_readiness` takes the head from `commit.oid` and never reads `headRefOid`. Remove the selection and the field, or use it as a consistency check against the commit.

Reviewer: haiku-xhigh

### [NOTE] Empty hand-off reason would escape the watcher's handler

`hand_off_reason` returns the error's first line, which is `""` when the message is empty or starts with a newline. `_Ending._pass` passes that to `_write_hand_off`, and `Outcome` rejects an empty reason (`round_record/outcome.py`, `_hand_off_has_reason`) with a pydantic `ValidationError`. That is not a `ReviewAgentError`, so `Watcher._attend` (`watch/watcher.py:114`) does not catch it, and the error escapes `poll`. Every error the merge path raises today has a non-empty first line (`exit_error` collapses whitespace, and runner errors carry text), so this is latent. An explicit placeholder such as "the host gave no message" would avoid it without a silent fallback.

Reviewer: haiku-xhigh

### Run Digest

- Response length: 3170 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 55
- Tokens — prompt / cached / cache write / completion / reasoning: 4312121 / 4022314 / 289755 / 131442 / not computed
- Duration: 567.3 s
- Cost: $0.59
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
