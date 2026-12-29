---
docType: tasks
slice: answer-squadron-reviews
project: review-agent
lld: user/slices/108-slice.answer-squadron-reviews.md
dependencies:
- 103
- 104
projectState: 'Slices 100 to 105 complete and merged; slice 107 deferred. `findings`,
  `respond`, `watch`, `end` and `report` work for reviews by allowed reviewers. Slice
  108 design written and revised (review: CONCERNS, resolved). Threads and reviews
  by the operator''s login are ignored.'
dateCreated: 20261222
dateUpdated: 20261222
status: complete
turns: 16
promptTokens: 1642150
cachedTokens: 1366713
cacheWriteTokens: 275419
completionTokens: 19956
durationSeconds: 156.7
costUsd: 2.876246
usageRounds: 1
pricedRounds: 1
usageByModel:
  claude-opus-5-6:
    rounds: 1
    costUsd: 2.876246499999999
    completionTokens: 19956
---

# Tasks: answer-squadron-reviews

## Context Summary

- Working on slice 108, `answer-squadron-reviews`. The design is `user/slices/108-slice.answer-squadron-reviews.md` ("the design"). D1 to D8, "Data Flow", "API Contracts", "Component Structure", "Test Cases" and "Verification Walkthrough" refer to its sections. Read the named section before each task.
- This slice makes a review that `sq review pr --post --inline` posted under the operator's own login count: its threads are findings, it starts one round, and the round record names it. Squadron's hidden thread marker is what tells such a thread or review from anything else the operator wrote, the agent's own replies included.
- Existing code it builds on: `select_findings` and `unanswered_findings` (`findings/select.py`), `answered_review` (`round/answered_review.py`) with its two callers in `run_round` and `Watcher._examine`, `check_unattended_round`, `decide_watch`, `validate_answer` (`worker/read_answer.py`), `render_findings_report`, and the tests' `RunStage`, `RecordingHost` and `add_review`.
- Prerequisites: none missing. `squadron-ai==0.26.0` is pinned and its `sq` is in the project's environment. No new package. Live `gh` reads, model spend, and writes on the scratch repository (`{operator}/review-agent-scratch`) are pre-authorized. `{operator}` is the output of `gh api user --jq .login`; stop if it is empty. Nothing writes to any other repository.
- Work on the slice branch `108-slice.answer-squadron-reviews` (Task 1). Commit only at the `**Commit**:` markers, from the repository root.
- No tool guide in `ai-project-guide/tool-guides/` covers this slice's tools (Python, Pydantic, `gh`); the existing code is the reference for how each is used.
- Decisions made in this breakdown, with the design updated to match:
  - `sq review pr` runs with `--cwd {clone}` (it refuses a pull request no remote of its checkout points at) and `--no-save`.
  - The walkthrough's configuration needs a `[watch]` table.
  - `Finding.from_squadron` is set only for a finding the operator's login started (D2). A marked thread by an allowed reviewer is that reviewer's finding.
  - The fixtures come from their own scratch pull request, with login and repository name replaced as in the listing fixtures.
- Rules that apply to every task:
  - `project-documents/ai-project-guide/project-guides/rules/python.md`. Source files near 300 lines, functions near 50. Every public module, class and function has a docstring.
  - Logins are compared with `login_in`. The marker prefix is written once, in `squadron_marker.py`. No code branches on printed text.
  - Nothing under `src/` outside `worker/child.py` imports Squadron (`tests/test_worker_imports.py` checks it). A test may.
  - "The four checks" are `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest`. All must pass before a task is checked off.
  - **Existing tests.** Mechanical updates (a changed signature, a new argument, a pinned set, count or text) are made in the task that makes the change, in every test and support file it breaks. A test changes what it asserts only where a named design decision reverses the behavior it pins; note each such test under the task, with the decision. Tests named below are examples, not the whole list.
  - No test sleeps or reaches the network. Tests of `gh` calls use `tests/support/replaying_runner.py`.
- Next slice: 106, the public release.

## Tasks

### Task 1: Slice branch
**Effort**: 1/5

- [x] **Read the target** with `cf config get git.integration_branch`; empty means `main`.
- [x] **Create the slice branch** `108-slice.answer-squadron-reviews` from the target, or switch to it if it exists.
- [x] **Success criteria**:
  - [x] `git branch --show-current` prints `108-slice.answer-squadron-reviews`, and the four checks pass on it before any change.
    Verified: `git branch --show-current` printed `108-slice.answer-squadron-reviews`; the four checks passed before any change (1041 passed, 19 skipped).

### Task 2: Fixtures recorded from a Squadron review
**Effort**: 2/5
**Objective**: Two responses from github.com that hold what the later tests need. This comes first so that the code is tested on what the host really returns.

- [x] **Open a scratch pull request** with the commands under "To run it again" in slice 102's walkthrough (`user/slices/102-slice.write-the-round.md`), on a new branch. `{clone}` is the clone they make, `{branch}` the branch, `{number}` the pull request's number and `{url}` its URL. Wait until the workflow's comment is listed.
- [x] **Post a Squadron review**: `uv run sq review pr {url} --cwd {clone} --no-save --post --inline --profile sdk --model claude-sonnet-5-5`. It must print a review URL as well as the summary's. A non-zero exit after the review URL is the review's verdict, not a failure.
- [x] **Reply on one Squadron thread** as the operator, the way the agent does: send `REPLY_TO_THREAD_MUTATION` from `host/github_mutations.py` with `gh api graphql`, `threadId` the thread's `id` as `REVIEW_THREADS_QUERY` returns it, and `body` `Fixture reply.`
- [x] **Post a review with no line comment**: `gh pr review {number} --repo {operator}/review-agent-scratch --comment --body "Fixture review."`
- [x] **Record the threads**: `REVIEW_THREADS_QUERY` from `host/github_queries.py`, unchanged, sent with `gh api graphql` and a `pageSize` of 100. Save the response as `tests/fixtures/github/squadron-threads.json`.
- [x] **Record the reviews**: `REVIEWS_QUERY` with its node changed to the one the design gives under API Contracts (`id author { login } submittedAt comments(first: 1) { nodes { body } }`). Send it from a temporary file outside the repository; Task 5 changes the constant. Save as `tests/fixtures/github/squadron-reviews.json`.
- [x] **Replace names** in both files, and nothing else: every `{operator}` by `example-owner`, every `review-agent-scratch` by `example-repo-1`.
- [x] **Clean up**: close the pull request and delete its branch, local clone and remote.
  Verified: `gh pr view 20` shows CLOSED; `git ls-remote --heads` shows no `fixture-108`; the temporary clone was removed.
- [x] **Success criteria**:
  - [x] `squadron-reviews.json` holds a `github-actions` review, a review whose first comment starts with `<!-- squadron-finding:`, a review whose first comment is `Fixture reply.` and whose `submittedAt` is set, and a review whose `comments.nodes` is empty.
  - [x] `squadron-threads.json` holds the workflow's thread and at least one thread whose first comment starts with the marker; one Squadron thread ends with `Fixture reply.`. No thread is resolved.
  - [x] `grep -c "{operator}"` on each file, with the real login in place of `{operator}`, prints 0.
  - [x] `reviews.json` and `threads.json` are unchanged, and the four checks pass.

If `sq` prints no review URL, Squadron opened no thread: run it again with another `--model`. If the task was cut short, close the pull request it left open (`gh pr list --repo {operator}/review-agent-scratch`) and start again with a new branch.

**Commit**: `test: record the host's responses for a Squadron review`

### Task 3: The marker module
**Effort**: 2/5
**Objective**: D1.

- [x] **`src/agent_review/squadron_marker.py`** (new), with the three names the design's API Contracts give: `THREAD_MARKER_PREFIX`, `pull_request_key(ref)` and `is_squadron_comment(body, ref)`. The module docstring names Squadron's `docs/PR-MARKERS.md` (tag `v0.26.0`), section 2, as the contract.
  1. `pull_request_key` returns `host/owner/repository#number`.
  2. `is_squadron_comment` reads the first line only and strips whitespace (a trailing `\r` included) from both ends. The line must start with `THREAD_MARKER_PREFIX`, else the answer is false. Remove the prefix, then a closing `-->`, and only then split the rest on any run of whitespace. The first token must equal the key, compared whole and without case. Of the `name=value` fields that follow, `sha` and `id` must be present and not empty; others are ignored.
- [x] It imports `agent_review.target` and nothing from Squadron.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 4: Tests for the marker module
**Effort**: 1/5

- [x] **`tests/test_squadron_marker.py`** (new): every line under "Marker" in the design's Test Cases, parametrized. The contract's example line is copied from there.
- [x] The line built by Squadron's own function: `squadron.review.pr_markers.thread_marker(pr_key, sha, finding_id)`, imported in the test, with `pull_request_key(ref)` as its key.
- [x] The first comment of a Squadron thread in `squadron-threads.json`, with a ref of `example-owner`, `example-repo-1` and the pull request number its marker names, is a Squadron comment; `Fixture reply.` is not.
- [x] **Success criteria**:
  - [x] The four checks pass, `tests/test_worker_imports.py` unchanged among them.

**Commit**: `feat: read Squadron's thread marker`

### Task 5: The first comment of each review
**Effort**: 2/5
**Objective**: The host row of Component Structure.

- [x] **`host/github_queries.py`**: the node of `REVIEWS_QUERY` becomes the one under API Contracts.
- [x] **New response models**, one class to a file as the package has it, exported from `host/github_responses/__init__.py`: a review's comment (`body: str`) and the list holding it (`nodes` only, no `pageInfo`; `readiness_commits.py` is the pattern).
- [x] **`ReviewNode.comments`**: that list or None, default None, so that `reviews.json` and hand-built nodes without the key still validate. Update its docstring.
- [x] **`SubmittedReview.first_comment_body: str | None = None`**, with the docstring saying when it is None.
- [x] **`to_submitted_reviews`** fills it: the first node's body, or None when `comments` is None or has no node.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 6: Tests for the first comment
**Effort**: 1/5

- [x] **`tests/test_github_host.py`**: `read_reviews` on `squadron-reviews.json` gives the body that starts with the marker for the Squadron review, `Fixture reply.` for the reply's review, and None for the review with no comment.
- [x] **`tests/test_github_host.py`**: `read_reviews` on `reviews.json`, which has no `comments` key, gives None for every review.
- [x] **`tests/test_github_responses.py`**: `squadron-reviews.json` and `squadron-threads.json` validate.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read the first comment of each review`

### Task 7: Which threads are findings, and when one is answered
**Effort**: 2/5
**Objective**: D2 and D3.

- [x] **`Finding.from_squadron: bool = False`**. Update the class docstring: a finding is started by an allowed reviewer, or by the operator with Squadron's marker, and `answered` follows D3.
- [x] **`select_findings(threads, reviewers, operator, ref)`**. For each unresolved thread, look at the first comment's author:
  1. The operator (checked first, whatever `reviewers` holds): a finding with `from_squadron=True` when `is_squadron_comment(body, ref)`, else left out.
  2. Any other login: a finding when it is in `reviewers`, else left out.
- [x] **Answered** (D3): the thread has more than one comment and the last one is the operator's. One rule for every finding.
- [x] **Caller**: `read_findings` in `review_state.py` passes `context.ref`.
- [x] The checks for a thread with no comments and for truncated comments stay as they are, and apply to Squadron findings too.
- [x] **Success criteria**:
  - [x] The four checks pass, with the new argument given in the existing tests that call `select_findings`.

### Task 8: Tests for finding selection
**Effort**: 2/5

- [x] **`tests/test_findings.py`**: every line under "Findings" in the design's Test Cases. Use the file's `thread` and `comment` helpers.
- [x] **From the recording**: the threads of `squadron-threads.json`, read through `GitHubHost`, with reviewers `["github-actions"]` and operator `example-owner`: every thread is a finding, the Squadron ones have `from_squadron`, and only the one ending with `Fixture reply.` is answered.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: take the operator's Squadron threads as findings`

### Task 9: Which review is answered
**Effort**: 2/5
**Objective**: D4, and Data Flow step 1.

- [x] **`round/answered_review.py`**:
  1. `is_squadron_review(review, operator, ref)`: the author is the operator, `first_comment_body` is not None, and it is a Squadron comment for `ref`.
  2. `answered_review(reviews, reviewers, operator, ref)`: a review by the operator is a candidate only when it is a Squadron review, whatever `reviewers` holds; any other when its author is in `reviewers`. The latest candidate, or None. The docstring is the one in API Contracts.
- [x] **Export** `is_squadron_review` from `round/__init__.py`.
- [x] **Callers**: `run_round` and `Watcher._examine` pass `context.operator` and `context.ref`.
- [x] `check_unattended_round`, `record_nothing_to_answer` and the round record do not change.
- [x] **Success criteria**:
  - [x] The four checks pass, with the new arguments given in the existing tests that call `answered_review`.

### Task 10: Tests for the answered review
**Effort**: 2/5

- [x] **`tests/test_answered_review.py`**: every line under "Answered review" in the design's Test Cases. The two that say whether a review is due call `check_unattended_round` on the result: with a record naming the Squadron review it raises `RoundRefusedError`; with no record it returns the review.
- [x] **From the recording**: the reviews of `squadron-reviews.json`, operator `example-owner`, reviewers `[]`: the answered review is the Squadron one, although the reply's review and the review with no comment are later.
- [x] **Test support**: `add_review` in `tests/support/host_setup.py` takes an optional first comment body, and `open_thread` in `tests/support/round_helpers.py` an optional author and body. Existing calls stay as they are.
- [x] **`tests/test_run_round_unattended.py`**, a whole round: a Squadron review and its marked thread, both by the operator, and a worker that answers `fixed`. One unattended run records round 1 as finished, naming that review, replies once and resolves the thread. Then add a later review by the operator whose first comment is the reply: a second unattended run raises `RoundRefusedError` and writes nothing.
- [x] **`tests/test_watcher.py`**: a dry-run poll on a pull request whose only review is a Squadron review by the operator prints a `would run:` line. This covers the watcher's call.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: start a round for the operator's Squadron review`

### Task 11: No reply carries a marker
**Effort**: 1/5
**Objective**: D5.

- [x] **`validate_answer`** in `worker/read_answer.py`: one more reason, naming the thread, when a reply contains `THREAD_MARKER_PREFIX` anywhere. The one retry and the failure after it are the existing paths; nothing else changes.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 12: Test for the reply check
**Effort**: 1/5

- [x] **`tests/test_worker_answer.py`**: a case in `test_each_validation_reason` whose reply holds the marker on its second line gives exactly one reason, and it names the thread.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: refuse a worker reply that holds a Squadron marker`

### Task 13: `reviewers` may be empty
**Effort**: 1/5
**Objective**: D6.

- [x] **`config/repository_config.py`**: `reviewers` loses `min_length=1` and stays required. A comment beside it says an empty list is for a repository only Squadron reviews (slice 108, D6). The checks on each login stay.
- [x] **`tests/test_config.py`**, the two tests that take `[]` as invalid:
  1. The "empty reviewers" entry of `ERROR_CASES` is removed (D6 reverses it). The "missing reviewers" entry stays.
  2. `test_error_names_key_as_written` uses `[""]` in place of `[]`, which still fails naming `reviewers`. What it asserts does not change.
- [x] **`findings_report.py`**: with no reviewers the summary reads `started by: nobody`, the word defined as a constant beside the others.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 14: Tests for empty `reviewers`
**Effort**: 1/5

- [x] **`tests/test_config.py`**: `reviewers = []` loads as an empty list.
- [x] **`tests/test_findings_report.py`**: with `reviewers = []` the summary holds `started by: nobody`.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: accept an empty reviewers list`

### Task 15: What `findings` prints
**Effort**: 1/5
**Objective**: D7, first point.

- [x] **`findings_report.py`**: a finding with `from_squadron` has the mark `[squadron]` in its heading, a constant beside `MARK_OUTDATED`. The summary line is the one D7 gives, ending `; Squadron threads by {operator})`, the login escaped as the others are.
- [x] **`tests/test_findings_report.py`**: the mark is on a Squadron finding's heading and not on a reviewer's; the summary names the operator. The Squadron thread's first comment is by `OPERATOR`'s login, and its body starts with a marker line built in the test from `pull_request_key(REF)`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 16: The watcher's run line
**Effort**: 1/5
**Objective**: D7, second point.

- [x] **`watch/decide_watch.py`**: when `is_squadron_review(due, context.operator, context.ref)`, the explanation starts `Squadron review` in place of `review`. The rest of the line is the same.
- [x] **`tests/test_decide_watch.py`**: a due Squadron review by the operator gives the whole line, `Squadron review {id} by {login}, submitted {time}`. The existing test of the plain line does not change.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: name Squadron reviews in findings and watch output`

### Task 17: Live walkthrough
**Effort**: 3/5
**Objective**: The design's Verification Walkthrough on the scratch repository. A step that fails because of this slice's code is a bug in this slice: fix it with a test, then run the step again. When a step fails, still run the steps that do not depend on it.

- [x] **Before**: the CLI reads only `~/.config/agent-review/config.toml`, so the walkthrough changes that file.
  1. If `config.toml.before-slice-108` exists beside it, an earlier attempt was cut short: copy it back over `config.toml` and keep it. Otherwise copy `config.toml` to that name.
  2. In `config.toml`, delete every `[repositories."…"]` table except the scratch repository's and its `worker` table.
  3. In the scratch section, set `reviewers = ["github-actions"]`, remove `request_review_from` and `request_review`, and raise `round_limit` to 2 if it is lower (step 8 runs round 2).
  4. Set `poll_seconds = 60` in the `[watch]` table; add the table only if the file has none.
  Run: backup made, `config.toml` trimmed to the scratch section with `[watch] poll_seconds = 60`, `request_review_from` removed, `round_limit` 3.
- [x] **Open `{pr1}`** as the walkthrough's Names paragraph says, and wait for the workflow's comment.
  Run: scratch pull request #21 opened; the workflow's comment was listed.
- [x] **Step 1**: the four checks.
  Run: the four checks passed (1087 passed, 19 skipped).
- [x] **Step 2**: Squadron's review is posted; record K.
  Run: `sq review pr` posted 2 threads; K = 2.
- [x] **Step 3**: K+1 findings, K marked `[squadron]`, no `Left out` line.
  Run: `findings` showed 3 findings, 2 marked `[squadron]`, no `Left out` line.
- [x] **Step 4**: with `reviewers = []`, K findings started by `nobody` and one thread left out. Set `reviewers` back.
  Run: with `reviewers = []`, 2 findings started by `nobody`, 1 thread left out; then restored.
- [x] **Step 5**: the `would run: Squadron review …` line; record the review id.
  Run: `would run: Squadron review PRR_kwDOV-kS5s8AAAABgekGhg`.
- [x] **Step 6**: one round, K+1 replies, and the record names that id.
  Run: round 1 finished with 3 replies, 3 fixed, pushed; the record names that id.
- [x] **Step 7**: the `no round:` line with the same id, although the replies are now reviews on the host.
  Run: `no round: no review is due; the round record names review PRR_kwDOV-kS5s8AAAABgekGhg`.
- [x] **Step 8**: a second Squadron review starts round 2, which names the new id.
  Run: round 2 finished, naming `PRR_kwDOV-kS5s8AAAABgek_RQ`.
- [x] **Step 9**: close `{pr1}` and delete its branch. Copy `config.toml.before-slice-108` back over `config.toml`, check with `cmp` that they are equal, then delete the copy. Do this whatever the earlier steps gave, and before ending for any reason with the walkthrough unfinished.
  Verified: `gh pr view 21` shows CLOSED, no `walk-108` branch, only `config.toml` is in the configuration directory (`cmp` passed before the copy was deleted).
- [x] **The design's walkthrough** is corrected to match what was run, and **`DEVLOG.md`** records `{pr1}`, K, each step's result and every fact that differed from the design.
- [x] **Success criteria**:
  - [x] Steps 1 to 8 gave the expected results, the configuration file is restored and the copy is gone, and the four checks pass.

If the worker judges a finding to need a person in step 6 or 8, the round ends handed to a person: that is correct behavior but not what the step shows. Close `{pr1}` and start again from a new pull request.

### Task 18: Final validation
**Effort**: 1/5
**Objective**: Confirm the checks earlier tasks made.

- [x] **Coverage**: each line of the design's Test Cases has a test (Tasks 4 to 16), and each Technical Requirement holds.
- [x] **Architecture**: the definition of a finding, Data Flow step 4 and the Configuration paragraph of `100-arch.review-loop.md` say what was built.
- [x] **`CHANGELOG.md`**, under `[Unreleased]`: in Added, that a Squadron review posted with `--post --inline` under the operator's login is answered like an allowed reviewer's; in Changed, that `reviewers` may be empty.
- [x] **The design's Success Criteria** are checked off where verified.
- [x] **Success criteria**:
  - [x] The four checks pass and every item above is confirmed.
    Verified again at close-out: `ruff check`, `ruff format --check`, `pyright` clean; `pytest` 1087 passed, 19 skipped.

**Commit**: `docs: record slice 108 walkthrough and complete validation`
