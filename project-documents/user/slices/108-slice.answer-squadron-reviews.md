---
docType: slice-design
slice: answer-squadron-reviews
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies:
- 103
- 104
interfaces: []
dateCreated: 20261222
dateUpdated: 20261222
status: complete
turns: 30
promptTokens: 2265083
cachedTokens: 2135658
cacheWriteTokens: 129377
completionTokens: 33970
durationSeconds: 403.3
costUsd: 3.856704
usageRounds: 1
pricedRounds: 1
usageByModel:
  claude-fable-5-2:
    rounds: 1
    costUsd: 3.8567042000000007
    completionTokens: 33970
---

# Slice Design: answer-squadron-reviews

## Overview

`sq review pr <pr> --post --inline` (Squadron 0.26.0) posts its review under the login of whoever runs it. For a person reviewing their own pull request that login is the operator's, and today agent-review ignores everything the operator's login starts: the threads are left out and the review is not seen. This slice makes such a review count. A thread Squadron opened under the operator's login is a finding, the review that opened it starts one round, and the round record names it.

Squadron marks what it writes with hidden HTML comments. Its `docs/PR-MARKERS.md` is the contract this slice reads; only the thread marker (section 2 of that file) is used. The file is in Squadron's repository at tag `v0.26.0`, not in the installed package.

Strategic context: `user/architecture/100-arch.review-loop.md`, subsystem 8 and the second point under "Authority".

The command is written `agent-review` here. The package was renamed from `review-agent` on 20261207; the earlier designs and the slice plan still use the old name.

## Value

- **A person without Copilot gets the loop.** Squadron can stand in for the host's own reviewer: the person runs one command to review, and the watcher answers it.
- **The trust given is the operator's own.** A marker counts only from the operator's own login, which only the operator's sign-in can write under. Squadron's text then reaches the worker as the operator's comment, on the same terms as an allowed reviewer's model-written text does today.

## Technical Scope

**Included:**

- Reading Squadron's thread marker: one small module with the match rule.
- Finding selection: a Squadron thread the operator's login started is a finding.
- One rule for "answered" that also works when the operator wrote the first comment.
- The answered review: a Squadron review by the operator is a candidate, and the agent's own replies are not.
- One host read change: the reviews query also returns the first comment of each review.
- `reviewers` may be an empty list, for a repository that only Squadron reviews.
- A check that no reply the worker writes carries a marker.
- What `findings` and the watcher print for these.

**Excluded:**

- Running Squadron after a push. A person runs it again until Squadron's `sq pr watch` (its slice 388) does.
- Findings Squadron could not place on a line. They stay in its summary comment for a person; the unthreaded list (contract section 3) is not read. This matches the architecture: a review's summary is not a finding.
- A Squadron review that opened no thread (D8), and with it the summary marker and the reviewed marker (contract sections 1 and 4).
- Any change to the round record's format, to the end rule, or to the measure.
- Importing Squadron outside the worker module.

## Dependencies

### Prerequisites

- Slice 103 (the watcher and the watch decision) and slice 104 (the end rule in the watcher), both complete.
- `squadron-ai==0.26.0`, already pinned. Its `sq` is in the project's environment and is used only in the walkthrough.

### Interfaces Required

- `HostPort.read_reviews` and `HostPort.read_review_threads` (slices 100 and 102).
- `select_findings`, `Finding` (slice 100); `answered_review`, `check_unattended_round`, `run_round` (slices 102 and 103); `decide_watch` and `Watcher._examine` (slice 103); `validate_answer` (slice 101).
- Squadron's `docs/PR-MARKERS.md`, thread marker, as of 0.26.0.

## Architecture

### Component Structure

| Module | Change |
|---|---|
| `agent_review/squadron_marker.py` (new) | The marker prefix, `pull_request_key(ref)`, `is_squadron_comment(body, ref)`. No I/O, no import of Squadron. |
| `host/github_queries.py`, `host/github_responses/review_node.py`, `host/github_mapping.py`, `host/port/submitted_review.py` | The reviews query asks for `comments(first: 1) { nodes { body } }`. `ReviewNode` gains `comments`, a new model holding only `nodes` (the existing `Connection` requires `pageInfo`), required: a response without it is an error, not a review with no comment. `SubmittedReview` gains `first_comment_body: str \| None = None`. |
| `findings/select.py`, `findings/finding.py` | `select_findings` takes the pull request's ref; `Finding` gains `from_squadron: bool = False`; the answered rule (D3). |
| `round/answered_review.py` | `answered_review(reviews, reviewers, operator, ref)` and `is_squadron_review(review, operator, ref)` (D4). |
| `review_state.py`, `round/run_round.py`, `watch/watcher.py` | Pass the operator and the ref to the two functions above. |
| `watch/decide_watch.py` | The run line says `Squadron review` for one (D7). |
| `worker/read_answer.py` | `validate_answer` refuses a reply that holds the marker prefix (D5). |
| `config/repository_config.py` | `reviewers` may be empty (D6). |
| `findings_report.py` | A mark on Squadron findings and the summary line (D7). |

### Data Flow

Nothing is added to the order of a round or of a poll. Two existing steps read more. In both, the operator's login is checked first: for the operator's login only the marker counts, whatever `reviewers` holds.

1. **Which review is answered** (watcher `_examine`, and `run_round` after the start checks). `read_reviews` returns each review with its first comment's text. A review by the operator is a candidate only when its first comment is a Squadron comment for this pull request. A review by any other login is a candidate when that login is an allowed reviewer. The latest candidate is the answered review, as now. `check_unattended_round` and the round record use it unchanged: it has a host review id and a submitted time like any other.
2. **Which threads are findings** (`read_findings`). An unresolved thread whose first comment the operator wrote is a finding only when that comment is a Squadron comment for this pull request. One whose first comment another login wrote is a finding when that login is an allowed reviewer. Every other unresolved thread is left out, as now.

A round then judges, fixes, replies and resolves exactly as for any finding. One round answers every unanswered finding, whoever opened it, so a pull request with a Copilot review and a Squadron review gets one round that names the later of the two.

**On upgrade** a Squadron review the operator posted before this slice is a candidate like any other. On a pull request with no round record it is due, and the watcher runs a round for it. This is intended: an allowed reviewer's earlier review does the same on a pull request the watcher sees for the first time.

### State Management

None added. The round record keeps its format: `review_id` holds the host's id of Squadron's review, and `review_submitted_at` its time.

## Technical Decisions

### D1 — How the thread marker is read
Status: decided
- A comment is a Squadron comment for a pull request when its first line, after leading whitespace, starts with `<!-- squadron-finding:`, the next whitespace-separated token equals the pull request's key, and the fields `sha` and `id` are both present and not empty. A closing `-->` and a trailing `\r` are ignored. Unknown fields are ignored. Only the first line is read, so a marker quoted further down is not one.
- The key is `host/owner/repository#number`, built from the `PullRequestRef`. The token is compared whole, so `#4` does not match `#42`. Host, owner and repository are compared without case, because the host treats them so and a person can type the URL in any case.
- `sha` and `id` are required because Squadron's own parser requires them. Their values are not used.
- agent-review has its own check, in `squadron_marker.py`. Importing `squadron.review.pr_markers` was rejected: the architecture lets only the worker module import Squadron, and that module is internal to Squadron while the document is the contract.
- One test builds the line with Squadron's own `thread_marker` function and checks it, so a format change in a later pin fails a test. A test may import Squadron; the source may not.

### D2 — Which threads the operator's login starts are findings
Status: decided
- A thread whose first comment the operator wrote is a finding only when that comment is a Squadron comment for this pull request (D1). This holds even when the operator's login is listed in `reviewers`: for the operator's own login the marker decides, not the list.
- A thread an allowed reviewer started is a finding as before, with or without a marker.
- A marked thread from any other login is left out and shown under `Left out`, as the architecture's Authority section says.
- Rejected: treating the operator as an allowed reviewer. Every comment a person leaves on their own pull request would become a finding.

### D3 — When a finding is answered
Status: decided
- A finding is answered when its thread has more than one comment and the last one is the operator's.
- Today the rule is "the last comment is the operator's". For a thread a reviewer started the two rules give the same result. For a Squadron thread the first comment is the operator's, and the old rule would call it answered before anyone replied.
- One rule for every finding; no branch on who started the thread.

### D4 — Which reviews by the operator count
Status: decided
- A review by the operator is a candidate for the answered review only when its first comment is a Squadron comment for this pull request. Squadron posts all its threads in one review and every comment in it carries the marker, so the first one is enough.
- This is what keeps the agent's replies from being taken for a review. Each reply the agent posts appears on the host as a separate review by the operator (checked on a scratch pull request: a reply shows as a `COMMENTED` review whose first comment is the reply). Such a review's first comment has no marker (D5), so it is never a candidate. The same holds for a review the person writes by hand.
- As in D2, this holds even when the operator's login is in `reviewers`.
- The first comment comes with the reviews query (`comments(first: 1) { nodes { body } }`), so the watcher makes no new host call per poll. Rejected: reading the review threads in the watcher and matching each thread's first comment to its review. It costs one more paged read per pull request per poll and needs a review id on every thread comment.
- A review with no comment has `first_comment_body` None and is not a Squadron review.

### D5 — No reply carries a marker
Status: decided
- `validate_answer` adds a reason when a reply contains the marker prefix `<!-- squadron-finding:`. The worker gets it back on the one retry like any other reason; a second invalid answer fails the round as now.
- Why: the contract says a reply must not copy a marker, and D4 depends on it. A reply that began with a marker would make the agent's own reply look like a Squadron review and start another round.
- The check and the marker rule use the same constant, so a reply that could be read as a marker always fails the check.
- Rejected: hiding the marker line from the worker. It does not stop a worker from writing one.

### D6 — No new configuration key; `reviewers` may be empty
Status: decided
- No key is added. The operator is known from the sign-in, and the marker under that login is the whole rule. A person who does not want Squadron's threads answered does not post them with `--inline`.
- `reviewers` must still be present, and may now be `[]`. A repository that only Squadron reviews has no other login to name. Without this a person would have to list a reviewer that never reviews there. The existing "empty reviewers" error case in `tests/test_config.py` becomes a case that loads.
- `request_review_from` is not affected: Squadron cannot be requested through the host, and a person runs it again.

### D7 — What is printed
Status: decided
- `findings`: the heading of a finding the operator's login started (D2) carries the mark `[squadron]`; a marked thread by an allowed reviewer is that reviewer's finding and does not. The summary line becomes `Findings: N   (unresolved threads started by: {reviewers}; Squadron threads by {operator})`. With `reviewers = []` the first part reads `started by: nobody`.
- The watcher's run line: `Squadron review {id} by {login}, submitted {time}` in place of `review {id} by ...`.
- Nothing else changes. The round record's summary and the `respond` report print the review id as they do now.

### D8 — A Squadron review that opens no thread does not count
Status: decided
- When Squadron reviews a head and finds nothing to put on a line, it posts no review; only its summary comment says which head it reviewed. agent-review does not read that. Only a review that opened a thread counts, which is what the slice plan describes ("a review that ... posted").
- What follows: after a round that pushed and a clean Squadron re-review, the pull request stays at `round N waits for a review`, and the person who ran Squadron merges it by hand. That is what happens today when any reviewer does not review again.
- Counting the clean re-review needs the reviewed marker, the summary comment's edit time and a settle time. That is scope the plan does not give; it is deferred to https://github.com/ecorkran/agent-review/issues/1.

### Patterns and Conventions

- The marker prefix is defined once, in `squadron_marker.py`, and used by the marker rule and by `validate_answer`.
- `SubmittedReview.first_comment_body` is the host port's field and says nothing about Squadron. What the text means is decided outside the host package.

## Implementation Details

### API Contracts

```python
# agent_review/squadron_marker.py
THREAD_MARKER_PREFIX = "<!-- squadron-finding:"

def pull_request_key(ref: PullRequestRef) -> str: ...
def is_squadron_comment(body: str, ref: PullRequestRef) -> bool:
    """Whether `body` starts with Squadron's thread marker for `ref` (D1)."""

# round/answered_review.py
def is_squadron_review(review: SubmittedReview, operator: Operator, ref: PullRequestRef) -> bool: ...
def answered_review(
    reviews: Sequence[SubmittedReview], reviewers: Sequence[str],
    operator: Operator, ref: PullRequestRef,
) -> SubmittedReview | None:
    """The latest candidate review, or None.

    A review by the operator is a candidate only when it is a Squadron review,
    whatever `reviewers` holds. Any other review is one when its author is in
    `reviewers`.
    """

# findings/select.py
def select_findings(
    threads: Sequence[ReviewThread], reviewers: Sequence[str],
    operator: Operator, ref: PullRequestRef,
) -> FindingSelection: ...
```

The reviews query's node becomes `id author { login } submittedAt comments(first: 1) { nodes { body } }`.

## Integration Points

### Provides to Other Slices

- Nothing a planned slice depends on.

### Consumes from Other Slices

- The watcher, the watch decision and the round from slices 101 to 104, unchanged in order.
- Squadron's marker contract. If a later Squadron changes the thread marker, the test in D1 fails when the pin moves; until then Squadron's threads are left out like any thread of the operator's, which is the behavior before this slice.

## Success Criteria

### Functional Requirements

- [x] `agent-review findings <pr>` lists an unresolved Squadron thread the operator's login opened as a finding, marked `[squadron]`, and not under `Left out`.
- [x] A Squadron thread with only its first comment is unanswered; after the operator's reply it is answered.
- [x] `agent-review watch --once --dry-run` prints `would run: Squadron review ...` for a pull request whose latest candidate review is a Squadron review the round record does not name.
- [x] `agent-review respond <pr>` answers the Squadron threads in one round, and the round record names Squadron's review id.
- [x] After that round, with no new review, the watcher starts no round: the reviews the agent's replies created are not candidates.
- [x] A second Squadron review that opens a thread starts one more round, which names the new review.
- [x] A marked thread from a login that is neither the operator nor an allowed reviewer is left out.
- [x] A worker reply that contains the marker prefix is an invalid answer.
- [x] A configuration with `reviewers = []` loads; one without the key still fails naming it.

### Technical Requirements

- [x] `ruff format --check`, `ruff check`, strict `pyright` and `pytest` pass.
- [x] Only the worker module imports Squadron in `src/`.
- [x] The marker tests include a line built by Squadron's `thread_marker`, the example line of the contract (copied into the test; it is under Test Cases), and the first line of a real thread comment recorded from the host.
- [x] Two new fixture files, `tests/fixtures/github/squadron-reviews.json` and `squadron-threads.json`, hold the responses recorded from a pull request Squadron reviewed. The operator's login and the repository's name are replaced by `example-owner` and `example-repo-1`, as in the listing fixtures. `threads.json` is not changed; `reviews.json` is recorded again with the new query, so that it holds the `comments` key.

### Integration Requirements

- [x] The architecture's definition of a finding (Overview), Data Flow step 4 and Configuration paragraph say what this slice built (edited with this design).
- [x] Pull requests reviewed only by Copilot or another allowed reviewer behave as before. The new fields of the port and finding types default (`first_comment_body` None, `from_squadron` False), so existing constructions stay valid. `ReviewNode.comments` has no default. The tests that call `answered_review` or `select_findings` gain the new arguments: `test_answered_review.py`, `test_decide_watch.py`, `test_decide_watch_after_run.py`, `test_findings.py`, `test_findings_report.py`. `test_config.py`'s "empty reviewers" case is inverted (D6), and its `test_error_names_key_as_written` takes another invalid value.

### Verification Walkthrough

Run on 20261222 against scratch pull request #21 (K = 2); every step gave the result below. Caveats found:

- `watch` examines every open pull request of the repository, so `--once --dry-run` can also print `would run:` lines for older scratch pull requests. Read only the line for `{pr1}`, and always pass `--dry-run`.
- Squadron can put some findings in its summary comment only (`N in the summary only`). Those open no thread and are not findings.
- The `sq` output wraps its lines, so read the review URL from the lines ending `#pullrequestreview-…`.

Names: `{name}` is `{operator}/review-agent-scratch`, where `{operator}` is the output of `gh api user --jq .login` (stop if it is empty). The configuration file is `~/.config/agent-review/config.toml`; copy it to `config.toml.before-slice-108` first and put it back afterwards. In the scratch section, `reviewers` is `["github-actions"]` (the login the scratch workflow posts under), `round_limit` is at least 2, and `request_review_from` and `request_review` are not set. The file has a `[watch]` table with `poll_seconds = 60`, which `watch` requires. Open `{pr1}` with the commands under "To run it again" in slice 102's walkthrough, and wait for the workflow's comment: `{clone}` is the clone those commands make, `{branch}` the new branch they create, and `{number}` the number of `{pr1}`. Steps 2, 6 and 8 spend on a model. `sq` runs with `--cwd {clone}` because it refuses a pull request no remote of its checkout points at; its exit code follows the review's verdict, so a non-zero exit after a printed review URL is not a failure. Reports go to stdout and log lines to stderr.

1. **Build and checks.**
   ```bash
   uv run ruff format --check . && uv run ruff check . && uv run pyright && uv run pytest
   ```
   Every command exits 0. Run result: `All checks passed!`, `333 files already formatted`, `0 errors, 0 warnings, 0 informations`, `1087 passed, 19 skipped`.

2. **Post a Squadron review.**
   ```bash
   uv run sq review pr {pr1} --cwd {clone} --no-save --post --inline --profile sdk --model claude-sonnet-5-5
   gh api repos/{name}/pulls/{number}/comments \
     --jq '.[] | select(.user.login == "{operator}") | .body | split("\n")[0]'
   ```
   The first command prints the summary comment's URL, then a review URL, then its counts line. The second prints one or more lines of the form `<!-- squadron-finding: github.com/{name}#{number} sha=... id=... -->`; call their number K. If the first command prints no review URL, Squadron opened no thread: run it again with another `--model` before going on. Run result: `Threads: 2 posted, 0 already on the pull request, 0 in the summary only`, so K = 2.

3. **The threads are findings.**
   ```bash
   uv run agent-review findings {pr1}
   ```
   `Findings:` is K+1 (the workflow's thread and Squadron's K), the summary line ends `; Squadron threads by {operator})`, K headings carry `[squadron]`, and there is no `Left out` line. No finding is marked `[answered by the operator]`. Run result: `Findings: 3   (unresolved threads started by: github-actions; Squadron threads by {operator})`.

4. **A repository only Squadron reviews.** Set `reviewers = []` in the scratch section and run step 3's command again: `Findings:` is K, started by `nobody`, and `Left out: 1 unresolved thread started by: github-actions`. Set `reviewers` back to `["github-actions"]`.

5. **The watcher sees the review.**
   ```bash
   uv run agent-review watch --once --dry-run 2>/dev/null
   ```
   The line for `{pr1}` reads `would run: Squadron review {id} by {operator}, submitted {time}`.

6. **One round answers it.**
   ```bash
   uv run agent-review respond {pr1}
   uv run agent-review findings {pr1}
   ```
   The first prints the round's report (`Round 1 of {round_limit}`, `replied on {K+1} threads and resolved {n}`): K+1 replies, a push when a verdict is fixed. The run gave three `fixed` verdicts. The second prints `round 1  finished  review {id}` with the id from step 5, and `Findings: 0` or every finding marked `[answered by the operator]`.

7. **The agent's replies are not a review.**
   ```bash
   uv run agent-review watch --once --dry-run 2>/dev/null
   ```
   The line for `{pr1}` reads `no round: no review is due; the round record names review {id}`, with the same id.

8. **A second Squadron review starts one more round.** In `{clone}`, on `{branch}`, pull the round's commit, add a second defect in a new file and push it. A new file, because Squadron opens no thread within three lines of one it already has on the same file. Then, from the project directory, review and look again:
   ```bash
   # in {clone}
   git pull origin {branch}
   printf 'def median(values):\n    return sorted(values)[len(values) // 2 + 1]\n' > median.py
   git add median.py && git commit -m "Add median" && git push origin {branch}
   # in the project directory
   uv run sq review pr {pr1} --cwd {clone} --no-save --post --inline --profile sdk --model claude-sonnet-5-5
   uv run agent-review watch --once --dry-run 2>/dev/null
   uv run agent-review respond {pr1}
   ```
   `sq` prints a review URL; if it prints none, run it again with another `--model`. The watcher line reads `would run: Squadron review {id2} ...` with a new id. `respond` runs round 2, and `agent-review findings {pr1}` then shows `round 2  finished  review {id2}` and `Findings: 0`. Run result: two threads on `median.py`, both `fixed`.

9. **Clean up.** Close `{pr1}`, delete its branch, and restore the configuration file.

A marked thread from another login cannot be produced from this machine's one sign-in; the tests cover it.

### Test Cases

Marker (`is_squadron_comment`):
- The contract's example line, `<!-- squadron-finding: github.com/acme/widgets#83 sha=b67cf55495f01bc2da843d8f96c767a11770e330 id=966b6656e9a7 -->`, for `github.com/acme/widgets#83` → true.
- A line built by Squadron's `thread_marker` → true.
- Extra spaces between fields, an unknown field, a trailing `\r`, leading spaces → true.
- No `sha`, or no `id`, or an empty value → false.
- The marker on the second line of the body → false.
- The key for pull request 42 against pull request 4 → false.
- The key in another letter case → true.
- The summary marker or the reviewed marker at the start → false.

Findings (`select_findings`):
- Operator's thread with the marker, one comment → finding, unanswered.
- The same with the operator's reply last → finding, answered.
- The same with a reply by the operator and then a comment by another login → unanswered.
- Operator's thread with no marker → left out.
- Operator's thread with the marker for another pull request → left out.
- Marked thread by a login that is not the operator or a reviewer → left out.
- Marked thread by an allowed reviewer → finding (as before, by the reviewer rule).
- Operator's login in `reviewers`, own thread with no marker → left out.
- Resolved Squadron thread → not a finding. Outdated one → finding, marked outdated.
- A reviewer's thread whose only comment is the reviewer's → unanswered; with the operator's reply last → answered (unchanged).

Answered review (`answered_review`):
- Squadron review newer than an allowed reviewer's → the Squadron review. Older → the reviewer's.
- Operator's review whose first comment is a reply with no marker → not a candidate.
- Operator's review with no comment → not a candidate.
- Operator's login in `reviewers`, review with no marker → not a candidate.
- Only the agent's reply reviews after a named Squadron review → the Squadron review is still the answered one, and no review is due.
- `reviewers = []` and one Squadron review → that review.
- A Squadron review posted before this slice, on a pull request with no round record → due.

Other:
- A reply containing `<!-- squadron-finding:` → `validate_answer` gives a reason naming the thread.
- `decide_watch` with a due Squadron review → the explanation starts `Squadron review`.
- The reviews response in `squadron-reviews.json` maps to `first_comment_body` for a review with comments and None for one without.
- A reviews response without the `comments` key → the host read fails, naming `comments`.
- `reviewers = []` loads; a section without the key fails naming `reviewers`.
- With `reviewers = []`, the `findings` summary reads `started by: nobody`.

## Implementation Notes

### Development Approach

1. Post a Squadron review on a scratch pull request of its own, not the walkthrough's, add one reply on a Squadron thread through the agent's own reply mutation and one review with no comment, and save the raw reviews and threads responses as the two new fixtures. The marker rule and the mapping are then tested on what the host really returns.
2. `squadron_marker.py` and its tests.
3. The host change: query, response model, mapping, `SubmittedReview`.
4. `select_findings` with the ref, D2 and D3; `Finding.from_squadron`; `findings_report`.
5. `answered_review` and `is_squadron_review`; the two callers; `decide_watch`'s line.
6. `validate_answer` (D5) and `reviewers = []` (D6).
7. The walkthrough.

Relative effort: 3/5.

### Special Considerations

- **Trust.** The first comment of a Squadron thread is model output, posted under the operator's login by the operator's own run of Squadron. It reaches the worker as the operator's comment, like anything else the operator writes. Comments by other logins on that thread are still not given to the worker.
- **The first-comment text is read for every review on every poll.** It is one string per review in a query already made; no new call.
