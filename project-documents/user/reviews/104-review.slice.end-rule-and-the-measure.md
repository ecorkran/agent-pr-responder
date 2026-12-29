---
docType: review
layer: project
reviewType: slice
slice: end-rule-and-the-measure
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/slices/104-slice.end-rule-and-the-measure.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261201
dateUpdated: 20261201
reviewedSha: fef847392546f4c920e7312c4a4e46f864421e9d
reviewedBlob: 1ebf2a17e6fabd216e19705f02cdd722898918d1
reviewedBlobCurrent: false
revision_number: 1
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 68
injected:
  - key: input
    path: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
    chars: 36391
    sha256: 8621f4655a77d27c2b47288e381151d8fbc2d63878cf1da05878a8d5c4e805f6
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 14548
    sha256: e81a434b6232baa98536e992753430ede638b46e1b83428601c544ff17a0c6ab
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "project-documents/user/slices/103-slice.notice-reviews.md"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/gh_calls.py"
  - "src/review_agent/host/github_open_pull_requests.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/round_record/writer.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/parse.py"
  - "src/review_agent/round_record/render.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/round/check_unattended_round.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/round_context.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/round/short_runs.py"
  - "src/review_agent/round/hand_off_reason.py"
  - "src/review_agent/round/record_facts.py"
  - "src/review_agent/watch/decide_watch.py"
  - "src/review_agent/watch/line_labels.py"
  - "tests/test_watcher.py"
  - "tests/support/recording_host.py"
  - "tests/support/gh.py"
  - "tests/support/replaying_runner.py"
  - "tests/support/watch_stage.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/host/github.py"
  - "tests/support/pull_request_hosts.py"
  - "tests/test_decide_watch_after_run.py"
  - "tests/test_watcher_failures.py"
  - "tests/test_round_record_writer.py"
  - "tests/test_round_record.py"
  - "tests/test_imports.py"
searches:
  - "list_files project-documents/user/**/*.md in ."
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "grep ^#+ |D[0-9]+ \u2014|^\\| ?[0-9]+ ?\\| in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/103-slice.notice-reviews.md"
  - "grep ^#+ |D[0-9]+ \u2014 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep def read_round_context|def find_round_record|class RoundRecordWriter|def check_round_can_start|def check_pull_request|def _check_pull_request|def check_unattended_round|def hand_off_reason|def run_lock|class Watcher|def repository_key|MAX_PAGES\\s*=|WRITE_METHODS|class HostMethod|def read_review_thre\u2026 in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep WRITE_METHODS|class HostMethod|class PullRequestHosts|class RecordingHost in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep merge|may_merge|poll_seconds|rounds_limit|round_limit|re_review|reviewers in /Users/manta/source/repos/manta/agent-kit/src/review_agent/config"
  - "grep . in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep pageSize|page_size|PAGE_SIZE in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep from review_agent\\.config|import review_agent\\.config in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep 8|QUERY|len\\(|count|==  in /Users/manta/source/repos/manta/agent-kit/tests/test_github_queries.py"
  - "grep model_dump|render_round_record|\\\"\\\"\\\"|No rounds|outcome in /Users/manta/source/repos/manta/agent-kit/tests/test_round_record.py"
  - "grep no review is due|no round:|def test_|LineLabel in /Users/manta/source/repos/manta/agent-kit/tests/test_watcher.py"
  - "grep fixtures|round-record|\\.md|\\.json in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep schema_version|\\\"rounds\\\"|rounds\\\\\\\\\\\"|model_dump|head_after in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep EXAMINATION|methods\\(\\) ==|calls ==|== EXAMINATION|OPEN_PULL_REQUESTS_QUERY|states: OPEN|states=OPEN in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep HAS_HOOKS|mergeStateStatus|MergeStateStatus|DRAFT\\b|UNSTABLE|statusCheckRollup in /Users/manta/source/repos/manta/agent-kit"
  - "grep @app\\.command|def [a-z_]+\\(|add_typer|dry_run|Option\\(|Argument\\( in /Users/manta/source/repos/manta/agent-kit/src/review_agent/cli.py"
  - "grep open_pull_requests_argv|read_open_pull_requests|list_open_pull_requests|class \\w+(Host|Hosts)\\b|def read_merge|def merge in /Users/manta/source/repos/manta/agent-kit"
  - "grep RoundState\\.FINISHED|nothing|record_nothing|state=RoundState|FINISHED in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep import|model_fields|model_dump in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/__init__.py"
  - "grep model_fields|model_dump|extra|outcome|== \\{ in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep exit(s|ed)? (0|zero)|dropped|104|optional field|version 1|schema_version|never removed|add an optional|optional key in /Users/manta/source/repos/manta/agent-kit/project-documents/user"
  - "grep ready|merge in /Users/manta/source/repos/manta/agent-kit/project-documents/user/project-guides/000-concept.review-agent.md"
  - "grep --help|commands|HostMethod\\)|len\\(list\\(HostMethod|len\\(HostMethod|WRITE_METHODS in /Users/manta/source/repos/manta/agent-kit/tests"
sectionsInDocument: 38
sectionsCovered: 36
sectionsNotCovered:
  - "Technical Decisions"
  - "D3 \u2014 What a pass does: merge, or ready"
effort: xhigh
turns: 69
promptTokens: 3114204
cachedTokens: 2888634
cacheWriteTokens: 225520
completionTokens: 158486
durationSeconds: 691.8
costUsd: 0.588861
costBasis: provider
runId: run-20261201-p4-e1418065
squadronVersion: 0.24.46
findings:
  - id: F001
    severity: concern
    category: design-gap
    summary: "`check_loop_ended` is assigned a write it cannot make"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:121"
  - id: F002
    severity: concern
    category: data-loss
    summary: "An end-rule hand-off disappears from the measure after the person's next round"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:204"
  - id: F003
    severity: concern
    category: design-gap
    summary: "Setting `merge_method` cannot merge the pull requests the first poll has already marked ready"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:193"
  - id: F004
    severity: concern
    category: external-claim
    summary: "`MergeState` may be missing GitHub's `DRAFT` value, so a draft's readiness read would fail"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:275"
  - id: F005
    severity: concern
    category: contract
    summary: "`HAS_HOOKS` is handed off, but the architecture defines a green merge button as ready"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:175"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F006
    severity: concern
    category: scale
    summary: "The listing bound counts every pull request the operator ever opened, so `report` will stop working over time"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:246"
  - id: F007
    severity: concern
    category: tests
    summary: "Changing the listing query fails tests the design does not name"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:100"
  - id: F008
    severity: concern
    category: tests
    summary: "Test Cases omit rows the design says are tested row by row"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md#test-cases"
  - id: F009
    severity: concern
    category: scope
    summary: "The design restates itself at length and splits the measure across more modules than one report needs"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - id: F010
    severity: note
    category: existing-code
    summary: "`host/github.py` is 259 lines, not at the size limit"
    location: "src/review_agent/host/github.py"
  - id: F011
    severity: note
    category: tests
    summary: "The watcher test the design names quotes the wrong line"
    location: "tests/test_watcher.py:116-117"
  - id: F012
    severity: note
    category: external-claim
    summary: "The ruling date is wrong, and the update date is in the future"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:162"
  - id: F013
    severity: note
    category: under-specification
    summary: "`report`'s output for an unreadable record is not specified"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:247"
  - id: F014
    severity: note
    category: design-gap
    summary: "A crashed round on an open pull request is left for `end` to refuse"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:155"
  - id: F015
    severity: note
    category: error-handling
    summary: "A failed `merging` write may still have reached the host, leaving a false reason"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:205"
  - id: F016
    severity: note
    category: error-handling
    summary: "A timed-out merge can be read as open before the host applies it"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:195"
  - id: F017
    severity: note
    category: scope
    summary: "The share counts pull requests closed by a person as reaching a person, with no stated reason"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:243"
  - id: F018
    severity: note
    category: dependency
    summary: "Configuration takes a dependency on the host port"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:96"
  - id: F019
    severity: note
    category: design-gap
    summary: "A repository without a review request never ends a pull request that pushed below the limit"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:158"
  - id: F020
    severity: note
    category: under-specification
    summary: "The watcher prints one more line after each ended pull request"
    location: "project-documents/user/slices/104-slice.end-rule-and-the-measure.md:217"
---

# Review: slice — slice 104

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] `check_loop_ended` is assigned a write it cannot make

Data Flow step 2 says `check_loop_ended` closes a record whose outcome is `merging` "as a hand-off, with no further read and no merge". Its signature (lines 283–286) takes no writer and no dry-run flag, and D1 (line 150) defines it as deciding "from the record and the pull request alone" and returning the last round. D1 item 4 (line 154) lets `merging` through. The design therefore names no function that writes this hand-off. A dry run must write nothing (line 335), and step 2 does not say it holds to that. Move the hand-off into `end_pull_request`, after the refusal and gated on `dry_run`, and say so in step 2.

### [CONCERN] An end-rule hand-off disappears from the measure after the person's next round

The end rule records its hand-off only as the outcome `handed_to_person` (step 8, line 127), and the rounds stay as they were. D4 (line 204) says a new round drops the outcome, and D4 presents a person's `respond` as the normal way back into the loop. After that `respond`, no round is `handed_to_person`, so D8 rule 1 (line 240: "any round is handed_to_person, or the outcome is") no longer fires. A later pass is then counted `ready` or `in_loop`. D5 (line 210) says the one-application rule exists to prevent exactly this loss, and line 240 says "a hand-off stays counted when the pull request passed later". Keep the hand-off in the rounds, or make it survive a new round, and add a test line: outcome `handed_to_person`, then a finished round by `respond` that passes, gives `handed_to_person`.

### [CONCERN] Setting `merge_method` cannot merge the pull requests the first poll has already marked ready

Line 193 says setting the key "acts on pull requests already open": every open pull request with no outcome whose loop is over is merged if it passes. But line 216 has the first poll after install record an outcome on every open pull request whose loop is over, and without `merge_method` that outcome is `ready` (line 126). D5 (line 209) refuses any record with an outcome. So every pull request whose loop was over at install is never merged after the key is set. The walkthrough (step 6, line 381) sets the key and runs a real `watch` with no dry run, though line 193 says to dry-run first. Any other open pull request in `{name}` that is still waiting at step 5 is merged by step 6's first poll if it passes by then. Either state that already-marked pull requests are merged by hand, or change the rule. Make step 6 run `watch --once --dry-run` first.

### [CONCERN] `MergeState` may be missing GitHub's `DRAFT` value, so a draft's readiness read would fail

The design says `MergeState` is "GitHub's seven values" but never lists them. The names the tests use (lines 408–410) are CLEAN, UNKNOWN, UNSTABLE, BLOCKED, BEHIND, DIRTY and HAS_HOOKS. My understanding of GitHub's GraphQL `MergeStateStatus` is that it also has `DRAFT`, for a pull request that is a draft. I could not check the schema offline. If that is right, step 3 reads readiness (line 122) before row 3 (line 171) can hand off a draft. Line 304 turns the unknown value into a `HostError`, so `end` fails for any draft with a finished round, and the watcher marks every poll failed (line 228). Confirm with an introspection query before the enum is written. Then list every value in the design, and add a test line for a draft's readiness read.

### [CONCERN] `HAS_HOOKS` is handed off, but the architecture defines a green merge button as ready

Row 7 hands off every merge state except `CLEAN`, and line 410 names `HAS_HOOKS` as a hand-off. The architecture (line 117) defines "ready" as "GitHub's merge button is green with nothing left for a person to clear". As I understand GitHub's reference, `HAS_HOOKS` means mergeable with passing status and pre-receive hooks. That leaves the button green with nothing for a person to clear, so the design would hand off a pull request the architecture passes. I could not verify this offline, and the ghe.com host (architecture line 119) is unchecked. Decide whether `HAS_HOOKS` passes, state the reason in D2, and verify the enum's description first.

### [CONCERN] The listing bound counts every pull request the operator ever opened, so `report` will stop working over time

`MAX_PAGES` is 10 and `PAGE_SIZE` is 100 (`src/review_agent/host/gh_calls.py:21`, `src/review_agent/host/github.py:58`), so `read_pages` raises after 1,000 nodes (`gh_calls.py:112`). The all-states listing (lines 68, 245) counts every pull request the operator has on that host in any repository. The configured-repository filter (line 134) runs only after the listing. An operator with more than 1,000 pull requests gets an error from every `report`, and line 68 rules out any window to narrow it. The Value (line 48) needs the whole history, and the cost (line 249) grows with it. List each configured repository's pull requests instead, so the bound applies per repository, or state the limit and test it with more than one page.

### [CONCERN] Changing the listing query fails tests the design does not name

Lines 99–100 change the listing query to take `states` and return `state`, and name only `tests/test_github_queries.py` as a test that changes. But `tests/support/gh.py:28–38` builds the listing argv from the full `OPEN_PULL_REQUESTS_QUERY` text, and `ReplayingCommandRunner` compares argv exactly (`tests/support/replaying_runner.py:77`). Every caller of `open_pull_requests_argv` fails until it is updated: `tests/test_github_open_pull_requests.py`, `tests/test_cli_watch.py` (lines 68, 140) and `tests/load/test_open_pull_requests_load.py` (lines 30, 38). Success Criteria require `uv run pytest` to pass (line 343). List these in the change set, and say whether `states` stays a literal or becomes a variable, since that decides the argv.

### [CONCERN] Test Cases omit rows the design says are tested row by row

Line 344 says `check_loop_ended`, `decide_end` and `classify_ending` are "tested row by row". Missing: D1 item 1, a record that cannot be read (line 151); D1 item 4, an outcome other than `merging` refused (lines 154, 209); D8 rule 1 in its outcome form (line 240); D8 rule 2, `ready` (line 241). The second `end` run that D5 refuses is normal use, and walkthrough step 3 depends on it, so it needs a unit line. The first poll after install (line 216), which writes outcomes to existing pull requests, has no line either. Add one line per missing row, for example: "record with outcome `ready`: `end` refused with `the pull request ended: ready`, nothing written."

### [CONCERN] The design restates itself at length and splits the measure across more modules than one report needs

The slice plan entry (slice plan line 22) covers the measure, so the scope is right. The size is not:
- Data Flow steps 6–8 (lines 125–127) restate D3 and D4 (lines 195–205). Replace each with a reference.
- Special Considerations (line 463) restates D3's merge conditions (lines 185–195).
- "Consumes from Other Slices" (lines 323–324) repeats "Interfaces Required" (lines 79–85).
- D9 (lines 252–255) restates architecture Open item 1. One sentence and a reference will do.
- Technical Scope (lines 56–60) repeats the D headings.
- The measure is spread over `measure/classify_ending.py`, `measure/collect_measure.py`, `measure/measure.py` and `measure_report.py` (lines 109–111). `classify_ending` and `Measure` are small enough to share one module with the report.

### [NOTE] `host/github.py` is 259 lines, not at the size limit

Line 98 says `host/github.py` is "at the file-size limit", and slice 103 says the same. The file is 259 lines, and the rule is about 300. The split is still reasonable, since three more delegating methods bring it near the limit, but the stated reason is wrong.

### [NOTE] The watcher test the design names quotes the wrong line

Line 354 says the case "expects `no round: no review is due`". The test at `tests/test_watcher.py:96–117` expects `no round: no review is due; the round record names review PRR_1`. Its second poll will now print an end line, so the recording host and `PullRequestHosts` need defaults for the new reads. Quote the real text so the change is found.

### [NOTE] The ruling date is wrong, and the update date is in the future

Lines 162 and 184 cite "Project Manager's ruling, 20261201", and line 12 has `dateUpdated: 20261201`. The ruling is dated 20261130, and today is 20261130. Correct the dates.

### [NOTE] `report`'s output for an unreadable record is not specified

Line 247 says a host error stops the report with no counts. Line 429 says an unreadable record is "listed on its own line, on neither side of the share, exit 1", which implies counts are printed. Both exit 1. Say what the operator sees for each case and where the unreadable line goes.

### [NOTE] A crashed round on an open pull request is left for `end` to refuse

Row 5 refuses a last round that is `started`, at any age. Architecture line 55 closes a started round older than the configured age as handed to a person. Slice 103's watcher does this through `decide_watch` (slice 103, D2 row 1), but `end` does not. So `end` says "still recorded as started" and does nothing, and the measure counts the pull request `in_loop` until the watcher or `respond` runs. Say so in D1.

### [NOTE] A failed `merging` write may still have reached the host, leaving a false reason

`RoundRecordWriter.write` treats the host's state as unknown after a failed write, because the host may have applied it (`src/review_agent/round_record/writer.py:71–74`). If the `merging` write raises before the merge call, the record may still hold `merging`. The next poll then writes "a merge was started at {head}", though none was attempted. The outcome is safe (a hand-off, no merge), but the reason is false and the measure reads it. Use wording that is true either way, such as "a merge at {head} was not confirmed; the pull request is not merged".

### [NOTE] A timed-out merge can be read as open before the host applies it

The confirming read runs straight after a timed-out merge (line 195; test line 413). The host may apply the merge a moment later, so the read shows `OPEN`, the outcome becomes `handed_to_person`, and the measure counts a merged pull request as a hand-off. Name this case and what the measure should count.

### [NOTE] The share counts pull requests closed by a person as reaching a person, with no stated reason

Line 245 says the share is "the architecture's", but the architecture's measure is "the share of reviewed pull requests that reached a person" (architecture, "The Measure"). `ended_outside` covers abandoned pull requests and pull requests merged by hand before the loop ended. The design counts them in the numerator without a reason. D9 argues the parallel question for `ready`. Justify it in D8, or print it beside the share and leave it out of the numerator.

### [NOTE] Configuration takes a dependency on the host port

`RepositoryConfig` will import `MergeMethod` from `host/port` (lines 96–97, 262). Today configuration imports nothing from the host, and the host port imports nothing from configuration. The values are configuration vocabulary, so put `MergeMethod` in configuration or in a neutral module that both import.

### [NOTE] A repository without a review request never ends a pull request that pushed below the limit

D1 (line 158) says a finished round that pushed below the limit is never over when nothing requests a review and no push brings one. `request_review` off is a valid setting (architecture subsystem 2). Such a pull request stays `in_loop` for good, `merge_method` never acts on it, and the watcher prints "waits for a review" indefinitely. The Risk Assessment (lines 436–442) does not name this. Add it as a risk with its effect on the measure, and say what the operator does.

### [NOTE] The watcher prints one more line after each ended pull request

A pull request recorded `ready` stays open. On the next poll, the refusal `the pull request ended: ready` is printed as `no round:` (`src/review_agent/watch/watcher.py:134–144`, which prints whatever body changed). So each ended pull request gets its `end:` line and then one `no round:` line. Lines 217–224 do not say so. Decide whether that line should print.

### Run Digest

- Response length: 25741 chars
- Response is newline-free: no
- Tool calls made: 68
- Tool calls failed: 1
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 69
- Tokens — prompt / cached / cache write / completion / reasoning: 3114204 / 2888634 / 225520 / 158486 / not computed
- Duration: 691.8 s
- Cost: $0.59 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 20
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 20
- Finding-shaped matches — surviving validation: 20

## Resolution

Resolved 20261201 in `project-documents/user/slices/104-slice.end-rule-and-the-measure.md`.

- [concern] `check_loop_ended` is assigned a write it cannot make: changed. The `merging` hand-off is now its own Data Flow step in `end_pull_request`, after the refusal and skipped in a dry run; a dry-run case joins the test line.
- [concern] An end-rule hand-off disappears from the measure after the person's next round: changed. The outcome moves from the record to the round it was applied after (`Round.outcome`, D4). A new round has none and the earlier round keeps its own, so D8 rule 1 still finds the hand-off; the "write drops the outcome" rule is gone, and the requested test line is added.
- [concern] Setting `merge_method` cannot merge the pull requests already marked ready: changed. D3 now says the key acts only on open pull requests with no outcome and that one recorded `ready` is merged by hand; walkthrough step 6 runs `watch --once --dry-run` first.
- [concern] `MergeState` may be missing `DRAFT`: changed. Introspection with `includeDeprecated: true` (20261201) confirms a deprecated eighth value, `DRAFT`. The design lists all eight, `MergeState` holds them, and a test line covers a readiness response with `DRAFT`. What a live draft returns is still listed as not checked.
- [concern] `HAS_HOOKS` is handed off: changed. The enum's description is "Mergeable with passing commit status and pre-receive hooks", so rows 7 and 8 of D2 pass it with `CLEAN`, with the reason stated and the test lines split. Not checked on `ghe.com`, as the design already says of that host.
- [concern] The listing bound counts every pull request the operator ever opened: changed. `report` now lists per configured repository with a search by author (checked on github.com, 20261201), so the bound applies to one repository; a search that holds more than was read raises a `HostError`, with a test line.
- [concern] Changing the listing query fails tests the design does not name: resolved by removal. The open listing, its query and its tests are no longer changed; the report's listing is a separate query, and the query-text pin becomes 10.
- [concern] Test Cases omit rows tested row by row: changed. Lines added for an unreadable record, the refusal of a `ready` outcome, `classify_ending` on the outcomes `handed_to_person` and `ready`, and the first poll after install.
- [concern] The design restates itself and splits the measure: changed. Data Flow's pass steps refer to D3 and D4; Special Considerations is removed; "Consumes" keeps only what changes; D9 is one bullet; Technical Scope is shortened; the measure is `measure.py` plus `measure_report.py`.
- [note] `host/github.py` is 259 lines: rejected. `wc -l` gives 296 lines in this checkout, so the stated reason stands.
- [note] The watcher test quotes the wrong line: changed. The integration requirement quotes the full expected text.
- [note] The ruling date is wrong, and the update date is in the future: changed in part. D2 and D3 now read "ruling of 20261130, recorded 20261201". `dateUpdated` stays 20261201, which is today's date.
- [note] `report`'s output for an unreadable record is not specified: no change; a note, and nothing in the design is wrong. Left to the task breakdown.
- [note] A crashed round on an open pull request is left for `end` to refuse: no change; D1 row 5 already states the refusal, and the watcher or `respond` closes the round.
- [note] A failed `merging` write may leave a false reason: changed. The reason now reads `a merge at {head} was not confirmed; the pull request is not merged`.
- [note] A timed-out merge can be read as open before the host applies it: no change; a note. The record then says `handed_to_person` on a merged pull request and the measure counts it as a hand-off.
- [note] The share counts pull requests closed by a person with no stated reason: no change; a note. D8 defines `ended_outside` as "a person ended it before the loop did", and the count is printed beside the share.
- [note] Configuration takes a dependency on the host port: rejected. The first review asked for exactly this direction, so that the host port does not import configuration.
- [note] A repository without a review request never ends a pull request that pushed below the limit: no change; D1 states it and says a person requests each review there.
- [note] The watcher prints one more line after each ended pull request: no change; a note. The line is slice 103's "printed when it changes" behaviour.

