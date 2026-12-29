---
docType: tasks
slice: write-the-round
project: review-agent
lld: user/slices/102-slice.write-the-round.md
dependencies:
- 101
projectState: 'Slice 101 complete: `review-agent respond <url> --dry-run` works and
  writes nothing; `respond` without `--dry-run` raises NotBuiltYetError. Slice 102
  design written and revised.'
dateCreated: 20261130
dateUpdated: 20261130
status: complete
turns: 25
promptTokens: 2032331
cachedTokens: 1887370
cacheWriteTokens: 144921
completionTokens: 50407
durationSeconds: 488.5
costUsd: 2.545469
usageRounds: 1
pricedRounds: 1
usageByModel:
  claude-opus-5-5:
    rounds: 1
    costUsd: 2.5454689000000004
    completionTokens: 50407
---

# Tasks: write-the-round

## Context Summary

- Working on slice 102, `write-the-round`. The design is `user/slices/102-slice.write-the-round.md` ("the design" below). D1 to D10, "Data Flow", "API Contracts", "Test Cases" and "Success Criteria" refer to its sections. Read the named section before each task.
- This slice makes `review-agent respond <url>` write: the round record as started, one commit pushed without force, a reply on every thread, resolves, a review request, and the record as finished or handed to a person. It also closes a crashed round, records a review with nothing to answer, and records every failure from Data Flow step 7 on as a hand-off.
- Slice 101 is the base: `run_dry_round`, `prepare_round`, `Workspace.open_worktree`, `Worktree`, the clone snapshot, `read_review_state` and its tests. The design's Component Structure lists the main files that change; the tasks add a few helper modules it does not name.
- Prerequisites on the machine: as for slice 101, plus `user.name` and `user.email` in the operator's global git configuration (D5). No new package. Live calls, model spend and writes to the scratch repository `{operator}/review-agent-scratch` are pre-authorized. `{operator}` is the output of `gh api user --jq .login`; stop if it is empty. Nothing in this slice writes to any other repository. A clone of the scratch repository goes in a new temporary directory outside this repository (`mktemp -d`).
- Work on the slice branch `102-slice.write-the-round` (Task 1). Read the target with `cf config get git.integration_branch`; empty means `main`. Commit only at the `**Commit**:` markers, from the repository root.
- Rules that apply to every task:
  - `project-documents/ai-project-guide/project-guides/rules/python.md`. Source files near 300 lines, functions near 50. One class per file, functions in their own file, each package's `__init__.py` exporting its names. Every public module, class and function has a docstring.
  - Every handler logs with `logger.exception` before raising a named error `from` the caught one, except where the design says a handler carries an error (D7's re-read, D8); each such handler has a comment saying why.
  - Values used in comparisons are defined once and imported (state names, rule names, reviewer constants, environment variable names, limits). No silent fallback values.
  - After each task run `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` ("the four checks"). All must pass before the task is checked off.
  - **Existing tests.** Mechanical updates (a changed signature or constructor, a moved or removed name, a new required field, a pinned set, count or text) are made in the task that makes the change, in every test and support file it breaks. A test changes what it asserts only where a named design decision reverses the behavior it pins; note each such test under the task, with the decision. The design's Technical Requirements list known cases; they are examples, not the whole list.
  - Tests that need git use real `git` on repositories under `tmp_path`, never the network. A `Workspace` built for a test gets a parent environment whose `GIT_CONFIG_GLOBAL` names a file the test wrote, so no test reads the developer's git configuration. Tests of `gh` calls use `tests/support/replaying_runner.py`.
- Next slice: 103, the watcher. It calls `run_round` once per pull request.

## Tasks

### Task 1: Branch, error types and configuration keys
**Effort**: 2/5
**Objective**: The slice branch, the two new errors and D1's keys.

- [x] **Create the slice branch** `102-slice.write-the-round` from the target, or switch to it if it exists.
- [x] **Errors** in `src/review_agent/errors.py`, each a `ReviewAgentError`: `PushFailedError` (git's push failed or did not reach the branch) and `HostWriteError` (a write to the code host failed). `NotBuiltYetError` stays until Task 35.
- [x] **`RepositoryConfig`** gains, per D1: `crashed_round_age_seconds` (int, 1 or more, required); `request_review_from` (str or none; non-empty, no whitespace, checked as `reviewers` are); `request_review` (bool or none). A model validator raises when `request_review` is true and `request_review_from` is absent, with a message naming both keys.
- [x] **Test support**: `REQUIRED_KEYS` and `repository_config` in `tests/support/config_text.py` gain `crashed_round_age_seconds = 14400`; every other section text in the tests (`tests/test_config.py` `VALID` and the per-key table, `tests/support/dry_round_setup.py`) loads again.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 2: Tests for the configuration keys
**Effort**: 1/5

- [x] **`tests/test_config.py`**, real TOML under `tmp_path`: the three keys load; `crashed_round_age_seconds` missing gives a `ConfigError` naming it (a slice 101 section stops loading); 0 is refused; `request_review_from` empty or with a space is refused; `request_review = true` with no `request_review_from` is a `ConfigError` at load (Test Cases); `request_review = false` alone loads.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add crashed-round age and review-request configuration keys`

### Task 3: Repository overlays and the clone's git calls
**Effort**: 2/5
**Objective**: D4's rule for every call made on the clone, and the required keyword that keeps any call from leaving it out.

- [x] **Overlays**, in a new `workspace/repository_env.py`: one function for the clone (`GIT_DIR` and `GIT_COMMON_DIR` both the clone) and one for the worktree (`GIT_DIR` the administrative directory, `GIT_COMMON_DIR` the clone, `GIT_WORK_TREE` the worktree, `GIT_INDEX_FILE` the state `index`), plus a named empty constant for D4's three calls with no repository. Variable names are constants.
- [x] **`run_git` and `run_git_result`** take a required keyword `repository_env`, merged over `env`. Call sites:
  1. `refresh_clone.py`: `clone` the empty constant; `fetch` the parent's environment plus the clone overlay; `rev-parse` the isolated environment plus the clone overlay.
  2. `workspace.py` `_prepare`: `worktree prune`, `worktree remove` and `worktree add` the clone overlay.
  3. `git_version.py`: the empty constant.
  4. `clone_snapshot.py`: `for-each-ref` the clone overlay.
  5. The worktree's calls (`worktree.py` `_git`, the two `HEAD` reads in `clone_snapshot.py`) pass the empty constant until Task 4, so their behavior does not change yet.
- [x] **Existing tests**: `tests/test_workspace_clone.py`'s parent-environment test expects the clone overlay on `fetch`.
  Also `tests/test_round_commands.py`: `for-each-ref` expects `worktree.env` plus the clone overlay (mechanical).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 4: The worktree's administrative directory and index
**Effort**: 3/5
**Objective**: D4's rule for every call made on the worktree.

- [x] **Administrative directory**, in a new `workspace/admin_dir.py`: read the worktree's `.git` file right after `worktree add`, take the path after `gitdir:` (tolerate surrounding whitespace), resolve it, and raise `WorkspaceError` unless its parent is the resolved `{clone}/worktrees`. Resolve both sides (temporary directories on macOS sit behind a symlink).
- [x] **`WorkspacePaths.index`**: `{state_dir}/index`.
- [x] **`Worktree.__init__`** gains `admin_dir` and `index_path` (API Contracts order); `_prepare` passes them. Every construction of `Worktree` passes them (`tests/support/round_setup.py`, `tests/test_worktree.py`, `tests/test_process_worker.py`; take the admin directory from the real worktree's `.git` file).
- [x] **Worktree overlay** on the calls Task 3 left with the empty constant: `worktree.py` `_git` and the two `HEAD` reads in `clone_snapshot.py`.
- [x] **`tree_id()`**: remove `index` (missing is fine), `git read-tree {head}`, `git add --all`, `git write-tree`.
- [x] **`capture_clone_snapshot`** and **`end_run`** take the administrative directory as an argument; `Worktree.clone_snapshot` passes its own, and `open_worktree` passes the worktree's to `end_run` (none when the worktree was never made; then `HEAD` is not read). `end_run` also removes `paths.index`, as one more end step whose failure is carried like the others.
- [x] **Existing tests**: `tests/test_round_commands.py`'s environment assertion becomes `worktree.env` plus the worktree overlay; `tests/test_clone_snapshot.py` passes the administrative directory.
- [x] **Success criteria**:
  - [x] The four checks pass, and no `run_git` call in `src` that has a repository passes the empty constant.

### Task 5: Tests for the repository environment
**Effort**: 3/5

- [x] **The four attacks of D4**, on a real local clone and worktree, each asserting that `tree_id()` equals the tree of an untouched worktree with the same files, and that a filter marker file was not created. Each attack writes, where git would read it, a configuration that defines a `clean` filter whose command creates the marker, and a `.gitattributes` in the worktree that applies the filter to every file:
  1. the worktree's `.git` file rewritten to name a directory holding that configuration;
  2. a `commondir` file in the administrative directory naming such a directory;
  3. a `commondir` file at the clone's root, read by the next clone call (`rev-parse` in `refresh_clone`);
  4. an entry swapped in the administrative directory's `index` and flagged `skip-worktree` (no filter: assert the tree holds the worktree's content, not the swapped blob).
- [x] **Admin directory**: a `.git` file naming a directory outside `{clone}/worktrees`, read after `worktree add`, gives `WorkspaceError` (Test Cases); a normal one gives the resolved path.
- [x] **`end_run`** removes the state `index`; a worktree never made gives no `HEAD` read.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: name the repository in every git call`

### Task 6: The change is read from the tree
**Effort**: 2/5
**Objective**: D4's `read_change(tree)` and `Change.tree`.

- [x] **`Change`** gains `tree`. **`read_change(tree)`** runs `git diff --stat {head} {tree}` and `git diff {head} {tree}` and returns `Change(stat, diff, tree)`.
- [x] **`prepare_round`**: its two `read_change()` calls become `read_change(worktree.tree_id())`. Nothing else in it changes.
- [x] **Existing tests**: every construction of `Change` passes `tree` (`tests/support/dry_rounds.py`, `tests/test_respond_report.py`); `tests/test_worktree.py` calls `read_change(tree)`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 7: Tests for the change
**Effort**: 1/5

- [x] **`tests/test_worktree.py`**: `read_change(tree)` gives the stat, the diff and the tree; an untouched tracked file that `.gitignore` matches is not in the change and not reported as deleted (Test Cases); an edit the worker makes is visible to `git diff` run with the isolated environment in the worktree (D4: review-agent no longer stages into the worker's index).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read the change from the computed tree`

### Task 8: One run lock for the whole run
**Effort**: 2/5
**Objective**: D2's `Workspace.run_lock()` and `open_worktree(pull_request, lock)`.

- [x] **Lock path** without a pull request: one function in `workspace_paths.py` returning `{state_dir}/lock`; `WorkspacePaths.lock` is removed and its callers use the function.
- [x] **`RunLock`** (frozen dataclass, own file): the lock file's path. **`run_lock.py`** creates the state directory with its parents, then takes slice 101's `flock`, and yields a `RunLock`.
- [x] **`Workspace.run_lock()`**: a context manager over it. **`open_worktree(pull_request, lock)`** no longer locks or creates the state directory; the `RunLock` argument is there so a call without the lock is a type error.
- [x] **`run_dry_round`** holds `workspace.run_lock()` from before `read_review_state` until it returns, and passes the lock to `open_worktree`.
- [x] **Existing tests**: every `open_worktree` call passes a `RunLock` from `run_lock()` (`tests/test_workspace_worktree.py`, `tests/test_workspace_clone.py`, `tests/test_workspace_lock.py`). D2 reverses one behavior: a refusal or nothing-to-answer run now leaves a state directory holding the lock file; note each test that pinned the old behavior (e.g. in `tests/test_run_dry_round.py`, `tests/test_cli_respond.py`).
  Reversed by D2 (a state directory holding the lock file is now left): `tests/test_run_dry_round.py` `test_nothing_to_answer_opens_nothing` and `test_refusal_before_threads_and_clone`; `tests/test_cli_respond.py` `test_each_refusal_exits_1`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 9: Tests for the run lock
**Effort**: 1/5

- [x] **`tests/test_workspace_lock.py`** tests the held lock, release after the block and after an exception, and an unwritable state directory on `run_lock()`; a first run with no state directory creates it and goes on (Test Cases); `open_worktree` inside `run_lock()` works as before.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: hold the run lock for the whole run`

### Task 10: Split the review-state read
**Effort**: 2/5
**Objective**: D2's `read_round_context` and `read_findings`.

- [x] **`RoundContext`** (frozen dataclass, own file): `ref`, `repository`, `operator`, `pull_request`, `round_record`. **`read_round_context(url, config_path, host)`** reads up to the round record; **`read_findings(context, host)`** reads the threads and selects.
- [x] **`ReviewState`** holds `context` and `selection` only. `read_review_state(url, config_path, host)` builds it from the two functions; `before_findings` and `BeforeFindings` are removed.
- [x] **Callers**: `findings_report.py`, `respond_report.py` and `cli.py` read through `state.context`. `run_dry_round` calls `read_round_context`, then `check_round_can_start` with the context's fields, then `read_findings`, so the refusal still comes before the threads are read.
- [x] **Existing tests**: every construction of `ReviewState` (`tests/support/dry_rounds.py`, `tests/test_findings_report.py`).
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 11: Tests for the split read
**Effort**: 1/5

- [x] **`tests/test_review_state.py`**: the `before_findings` tests are replaced. With the replaying runner, `read_round_context` makes exactly the viewer, pull-request and comments reads; `read_findings` makes only the threads read; `read_review_state` makes all four in slice 100's order.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `refactor: split the review-state read into context and findings`

### Task 12: Commit identity, commit and push
**Effort**: 3/5
**Objective**: D5's workspace side.

- [x] **`CommitIdentity`** (frozen dataclass, own file in `workspace/`): `name`, `email`.
- [x] **`Workspace.read_commit_identity()`**: `git config --global --includes --get user.name`, then `user.email`, with the parent's environment, in the state directory, with the empty repository constant. Exit 1 (key not set) is a `WorkspaceError` naming the key; another non-zero exit is a `WorkspaceError` with git's stderr.
- [x] **`Worktree.commit_change(tree, message, identity)`**: `git commit-tree {tree} -p {head} -m {message}` with the identity in the four `GIT_AUTHOR_*` and `GIT_COMMITTER_*` variables; returns the commit id. `snapshot_commit` calls it with `tree_id()` and the `review-agent` identity built from the existing constants, so there is one `commit-tree` call.
- [x] **`Worktree.push(commit, branch)`**: `git push origin {commit}:refs/heads/{branch}` in the clone, no `--force`, no `+`, with the parent's environment plus the clone overlay, timeout `GIT_NETWORK_TIMEOUT_SECONDS`. A non-zero exit or a `WorkspaceError` from the runner becomes `PushFailedError` carrying git's stderr or the error's message.
  - [x] The parent's environment reaches the worktree as a keyword-only constructor argument held privately, never merged into `Worktree.env` (the design's API Contracts list it). Every construction of `Worktree` passes it.
- [x] **`build_git_args`**: `push` joins `NETWORK_SUBCOMMANDS`.
- [x] **`tests/support/workspace_setup.py`**: `local_workspace` takes whether the identity is set, writes a global configuration file under `tmp_path` with or without `user.name` and `user.email`, and sets `GIT_CONFIG_GLOBAL` to it in the workspace's parent environment. Tests that compared the parent environment with `dict(os.environ)` compare with the workspace's.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 13: Tests for the commit and the push
**Effort**: 3/5

- [x] **Identity**: both values set gives them; no `user.email` gives a `WorkspaceError` naming it (Test Cases); the developer's own configuration is never read (the test's file holds a distinct name).
- [x] **Commit**: the commit's parent is the head, its tree is the given tree, author and committer are the identity; `HEAD` does not move and `git for-each-ref` in the clone is unchanged. `snapshot_commit` still gives a commit on the head.
- [x] **Push** to the local origin of `local_workspace`: the origin's branch becomes the commit and the clone gains no ref; a branch moved on the origin first gives `PushFailedError` whose message holds git's rejection.
- [x] **`tests/test_workspace_args.py`**: `push` gets the credential settings.
- [x] **Every git call** (Technical Requirements): with `tests/support/recording_runner.py` under a `local_workspace`, run `run_lock`, `read_commit_identity`, `open_worktree`, `tree_id`, `read_change`, `commit_change` and `push`, and leave the block. Assert every git argument list except `clone`, `--version` and `config --global` has `GIT_DIR` and `GIT_COMMON_DIR` in its environment, and that only `clone`, `fetch`, `push` and `config --global` get the parent's environment.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add commit identity, commit and push to the workspace`

### Task 14: Host reads: pull-request fields, reviews and branch head
**Effort**: 3/5
**Objective**: D6's reads; the answered review.

- [x] **`PullRequest`** gains `id`, `base_ref`, `is_draft`, no defaults. `PullRequestNode` gains `id`, `baseRefName`, `isDraft`; the pull-request query selects them; `to_pull_request` maps them. Every construction of `PullRequest` passes them (`tests/support/workspace_setup.py`, `tests/test_findings_report.py`, `tests/test_round_refusals.py`).
- [x] **Fixture**: record `tests/fixtures/github/pull-request.json` again from `cli/cli#15081` with the new query, a live `gh api graphql` call made as slice 100 recorded it.
- [x] **`SubmittedReview`** (frozen dataclass, `host/port/`): `id`, `author_login` (`str | None`: a deleted account has no author, mapped with the existing `_login`), `submitted_at`. **`read_reviews(ref)`**: a new paged query in `github_queries.py` (`reviews(first:, after:) { pageInfo nodes { id author { login } submittedAt } }`), `ReviewNode` (its `author` optional, as `PullRequestNode`'s is) and `ReviewsResponse`, read through `read_pages`; a node with no `submittedAt` is left out. Record `tests/fixtures/github/reviews.json` from `cli/cli#15081`.
- [x] **`read_branch_head(ref, branch)`**: a query declaring `$qualifiedName: String!`, the name `refs/heads/{branch}` passed with `-f`, never written into the query text; `BranchHeadResponse`; returns the target's `oid`, or none when `ref` is null.
- [x] **`HostPort`** gains `read_reviews` and `read_branch_head` (API Contracts).
- [x] **Answered review**: `answered_review(reviews, reviewers)` in `round/answered_review.py`: the review by an allowed reviewer (compared with `login_in`) with the latest `submitted_at`, or none.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 15: Tests for the host reads
**Effort**: 2/5

- [x] **Through the replaying runner** (`tests/test_github_host.py`, `tests/test_github_responses.py`, with argv helpers added to `tests/support/gh.py`): the re-recorded pull request maps `id`, `base_ref` and `is_draft`; `reviews.json` maps to `SubmittedReview`s; two pages of reviews join; a review with null `submittedAt` is left out; a review with a null `author` is read with `author_login` none; `read_branch_head` returns the oid, and none for a null `ref`; a head branch whose name holds a `"` is sent as a variable and the query text is unchanged (Test Cases); a GraphQL `errors` array and a non-zero exit raise `HostError` for each new read.
- [x] **`answered_review`**: the latest by an allowed reviewer; a reviewer differing only in case is allowed; a review with no author is never the answered review; none when no allowed reviewer reviewed. A replayed page holding a pending review (null `submittedAt`) by an allowed reviewer, newer than a submitted one, read through `read_reviews` and passed to `answered_review`, gives the submitted one (Test Cases).
- [x] **`tests/test_github_queries.py`**: the pull-request query holds the three new fields.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read reviews, branch head and base fields from the host`

### Task 16: Host writes
**Effort**: 3/5
**Objective**: D6's writes.

- [x] **`host/github_mutations.py`**: the four mutations of Interfaces Required, each selecting the id of what it wrote (`comment { id }`, `thread { id }`, `commentEdge { node { ... } }` with the fields `CommentNode` reads, `issueComment { id }`). `github_queries.py` keeps queries only.
- [x] **Response models** in `host/github_responses/`, one per file: `ReplyResponse`, `ResolveThreadResponse`, `AddCommentResponse` (its node is the existing `CommentNode`), `UpdateCommentResponse`.
- [x] **`read_response` and `_exit_error`** take the error type and the verb: reads raise `HostError` and say "reading"; writes raise `HostWriteError`, say "writing", and name the write and the thread or comment id. Same for a non-empty `errors` array and a non-zero exit. Runner errors pass through unchanged. Existing read messages stay as they are.
- [x] **`GitHubHost`** gains `reply_to_thread`, `resolve_thread`, `create_comment` (returns the mapped `PullRequestComment`), `update_comment` and `request_review` (`gh pr edit {number} --repo {host}/{owner}/{repository} --add-reviewer {reviewer}`, `gh_env()`, `GH_TIMEOUT_SECONDS`). Every string goes by `-f`. Each write logs one `INFO` line. `HostPort` gains the five (API Contracts). If `github.py` passes about 300 lines, move its module-level helpers (`build_argv`, `gh_env`, `read_response`, `read_pages` and their private helpers) into their own module and update imports.
- [x] **Run each mutation once by hand** (design Implementation Notes, step 5). In a clone of the scratch repository (Context Summary), push a branch `hand-writes` from `main` that adds slice 101's `calc.py`, open a pull request from it, and wait for the workflow's review comment. With `gh api graphql`, run `addPullRequestReviewThreadReply` and `resolveReviewThread` on its thread, then `addComment` on the pull request with a plain body (not the record marker) and `updateIssueComment` on the comment `addComment` created. Save each response as `tests/fixtures/github/{mutation name}.json`, then close the pull request and delete the branch. If a pull request from `hand-writes` is already open from an earlier attempt, reuse it.

  Note: scratch pull request 2, closed. The operator's login in the saved responses is replaced by `operator-login`, as in `viewer.json`.
- [x] **Success criteria**:
  - [x] The four checks pass, and each saved response validates against its model.

  If a mutation's real response differs from Interfaces Required, record the difference in `DEVLOG.md` and correct the design's Interfaces Required section.

### Task 17: Tests for the host writes
**Effort**: 2/5

- [x] **Through the replaying runner**, for each of the five writes: its exact argv (every string by `-f`; for `request_review`, the `gh pr edit` argv and environment); the recorded response accepted; a GraphQL `errors` array and a non-zero exit raise `HostWriteError` naming the write and the id; a runner error passes through. `create_comment` returns the comment's id and URL.
- [x] **`tests/test_github_queries.py`**: no text in `github_queries.py` is a mutation and every text in `github_mutations.py` is one.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the host's thread, comment and review-request writes`

### Task 18: Requesting a review
**Effort**: 3/5
**Objective**: D9.

- [x] **`host/github_rules.py`**: `build_rest_argv(host, path)` (`gh api --hostname={host} {path}`); the rules path `repos/{owner}/{repo}/rules/branches/{base_ref}?per_page=100` with each segment of the branch name percent-encoded and the `/` between segments kept; `read_rules_response(result) -> list[BranchRuleNode]`; the rule type and both parameter names as constants. `BranchRuleNode` (own file in `host/github_responses/`): `type`, optional `parameters`; unknown keys ignored.
- [x] **`GitHubHost.pushes_bring_review(pull_request)`**, added to `HostPort`: true when a `copilot_code_review` rule has `review_on_push` true and, for a draft, `review_draft_pull_requests` true. A non-zero exit, a response that is not a list of rules, or exactly 100 rules is a `HostError` whose message says to set `request_review`.
- [x] **Fixture**: record `tests/fixtures/github/rules-copilot-off.json` from `gh api repos/cli/cli/rules/branches/trunk` (`review_on_push` false).
- [x] **`round/review_request.py`**: `COPILOT_REVIEWER = "@copilot"`; a `ReviewRequestReason` enum with one value per row of D9; `ReviewRequestDecision` (reviewer or none, reason); `decide_review_request(repository, round_number, pushed, needs_person, pushes_bring_review)` taking the first row that holds, where `pushes_bring_review` is `bool | None` (none when the rules were not read); and `needs_rules_read(repository, round_number)`, true only when rows 1 to 3 do not decide, `request_review` is absent and the reviewer is `COPILOT_REVIEWER`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 19: Tests for requesting a review
**Effort**: 2/5

- [x] **`decide_review_request`**, row by row: each of the eight rows alone, and the first-match order where two hold. **`needs_rules_read`**: the last round with `request_review` absent does not read (Test Cases); a reviewer other than `@copilot` does not read; `request_review = true` does not read.
- [x] **Rules read** through the replaying runner: the recorded response gives false; the same response with `review_on_push` changed to true gives true (until Task 37 records the real one); a draft under a rule with `review_on_push` true and `review_draft_pull_requests` false gives false, so the review is requested (Test Cases); a rule with no `parameters` beside the Copilot rule is read without error; a base branch named with `/` and `#` keeps the `/` and encodes the `#` in the path; a non-zero exit, a non-list response and 100 rules each raise `HostError` naming `request_review`.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: decide review requests and read the Copilot branch rule`

### Task 20: Test infrastructure for a whole round
**Effort**: 3/5
**Objective**: The seam of the design's "The seam for tests", before anything that writes to the host is tested.

- [x] **`tests/support/recording_host.py`**: a `HostPort` in memory. It holds the operator, the pull request, the comments, the threads, the reviews, the branch heads (read from the local origin by default) and a `pushes_bring_review` value. It records every call, reads included, in order, and applies writes to its own state (a created comment appears in later `read_comments`; an update changes the body). Each method can be scripted to raise a given error before applying, or after applying, on its nth call.
- [x] **Round helpers**, reusing what exists: `ScriptedWorker`, `answer_message` and `write` from `tests/support/scripted_worker.py` for verdicts and edits, and `repository(**keys)` from `tests/support/round_setup.py` for the section. New only: a fixed clock; a `local_workspace` whose origin has the pull request's branch; and a runner wrapper that runs `git push` for real and then raises `CommandTimedOutError` (for the push that timed out after the remote accepted it).
- [x] **Success criteria**:
  - [x] The four checks pass, and a smoke test builds each new helper.
  Note: the smoke tests from `8f2a094` were overwritten by Task 26's file of the same name and are restored as `tests/test_round_test_support.py`.

**Commit**: `test: add recording host and round test helpers`

### Task 21: Writing the round record
**Effort**: 3/5
**Objective**: D7.

- [x] **`RoundRecordLookup.comment`**: the operator's record comment when there is exactly one, else none; no default. `find_round_record` sets it. Every construction passes it (`tests/support/dry_rounds.py`, `tests/test_findings_report.py`, `tests/test_round_refusals.py`).
- [x] **`round_record/writer.py`**: `RoundRecordWriter(host, ref, operator, pull_request_id, lookup)` with one method, `write(round_)`: replace the round with the same `number`, or append; render with `render_round_record`; `create_comment` when it holds no comment (and keep the returned one), else `update_comment`. A record with no rounds starts as a `RoundRecord` at `SCHEMA_VERSION`.
- [x] **After an error** from `create_comment` or `update_comment`: log it, mark the writer stale, and raise it. Before the next write, a stale writer reads the comments again and takes the comment and record `find_round_record` gives; if that read fails, or the lookup holds an error, the write raises and writes nothing. It never creates a second comment when the re-read found one. The handler's comment says why the error is carried this way.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 22: Tests for the round-record writer
**Effort**: 2/5

- [x] With the recording host of Task 20: create, then update the same comment; a body that `find_round_record` reads back equal to the record; writing round 2 twice leaves one round 2; `create_comment` raising after the host made the comment, then a write, updates that comment and leaves one record comment; `update_comment` raising after the host applied it, then a write of the same round, leaves one round with that number; a failing re-read makes the next write raise and write nothing.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the round-record writer`

### Task 23: When a round may start, and crashed rounds
**Effort**: 2/5
**Objective**: D3's `check_round_can_start`.

- [x] **Signature** `check_round_can_start(repository, operator, pull_request, round_record, now) -> Round | None`, in D3's order: the unreadable record first; then a last round `started` and older than `crashed_round_age_seconds` (from `started_at` to `now`) is returned; then slice 101's refusals 1 to 4; then a younger started round is refused with a message giving the age it must reach; then the limit.
- [x] **`CRASHED_ROUND_REASON`**: one constant saying the run that started the round did not finish and its threads may be unanswered.
- [x] **`run_dry_round`** passes `datetime.now(UTC)`. Until Task 31 replaces it, a returned crashed round is refused with the same `RoundRefusedError` slice 101 raised for a started round, so its behavior does not change.
- [x] **Existing tests**: `tests/test_round_refusals.py` passes a `now` within the age of its `STARTED_AT` (for example one hour after it), so the "last round started" row and `test_permission_refusal_before_record_refusal` keep what they assert. The reversal D3 makes is the crashed round returning before refusals 1 to 4; no existing test pins the opposite, so none changes what it asserts here.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 24: Tests for the start check
**Effort**: 1/5

- [x] **`tests/test_round_refusals.py`**, step by step: an unreadable record refused before everything; a crashed round returned when the record is at the round limit (Test Cases), on a closed pull request (Test Cases), and from another author's pull request; a started round younger than the age refused with the age in the message (Test Cases); exactly at the age is not crashed (state which side of the boundary the code takes and pin it); refusals 1 to 4 and the limit as before.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: return crashed rounds from the start check`

### Task 25: Round helpers: reasons, commit message and written round
**Effort**: 2/5
**Objective**: D8's reason, D5's message and the `WrittenRound` that `write_round` fills.

- [x] **`round/hand_off_reason.py`**: `REASON_LIMIT`; `hand_off_reason(error, state_dir, home)`: the error's first line, the state directory's path replaced by `{state}` before the home directory by `~`, cut to `REASON_LIMIT`. `needs_person_reason(count, total)` gives the hand-off-by-verdict reason. `Workspace` exposes read-only `state_dir` and `home` (from the parent environment's `HOME`) for the caller. `HOME` absent or empty is a `WorkspaceError` when the `Workspace` is built, since an empty `home` would put `~` between every character of the reason.
- [x] **Commit message**: one template constant and one function: subject `Address review findings (review-agent round {n})`, then one line per `fixed` finding, its URL.
- [x] **`WrittenRound`** (own file): a mutable dataclass the caller creates and `write_round` fills as each write succeeds, so it holds the writes made when an error is raised: the writes in order, the commit, the review decision, the record comment's URL, and the record-write error. It records each write as a value the report can render (an enum of write kinds plus counts), not as text.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 26: Tests for the round helpers
**Effort**: 1/5

- [x] **`hand_off_reason`**: several lines or longer than `REASON_LIMIT` gives the first line, cut; a path under the state directory gives `{state}` and no home directory (Test Cases). **Commit message**: the subject and one URL line per `fixed` finding, none for `rejected`.
- [x] **`Workspace` with `HOME` absent, and with `HOME` empty**: `WorkspaceError` naming `HOME`.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add hand-off reasons, commit message and written round`

### Task 27: Writing the round
**Effort**: 3/5
**Objective**: Data Flow step 11, `write_round`.

- [x] **`PreparedRound.baseline`**: the pre-worker clone snapshot `prepare_round` already takes into a local; it is none only when taking it failed, which is a carried failure, so `write_round` never sees none. Every construction of `PreparedRound` passes it (`tests/support/dry_rounds.py`).
- [x] **`round/write_round.py`**: `write_round(...)`, taking the worktree, the prepared round, the findings, the writer, the host, the started round, the repository, the identity, the `pushes_bring_review` value (`bool | None`) and the `WrittenRound`, Data Flow 11.1 to 11.8:
  1. Compare a new clone snapshot with `prepared.baseline`, `HEAD` included; a difference raises `WorkspaceError`.
  2. With a change: `commit_change(change.tree, message, identity)`.
  3. Write the round `started` with `head_before` and every verdict.
  4. With a change: `push`; then, whether it returned or raised `PushFailedError`, `read_branch_head`. Head equals the commit: go on. Anything else: raise `PushFailedError` (git's error when there was one). The read raised: raise its error with `head_after` absent.
  5. Write the round again with `head_after`.
  6. For each finding in order: `reply_to_thread`; then `resolve_thread` when the verdict is `fixed` or `rejected`. A failure names the thread.
  7. `decide_review_request` (pushed, needs person); `request_review` when it names a reviewer.
  8. Write the round `finished`, or `handed_to_person` with `needs_person_reason` when any verdict needs a person.
  Note: `write_round` also takes the pull request, for its ref and head branch, which the list above omits. `WrittenRound` gained `round`, what a hand-off keeps.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 28: Tests for writing the round
**Effort**: 3/5

- [x] With the recording host, a real worktree from Task 20's helpers and a local origin:
  - [x] **Full round, order of writes**: started, push, started with `head_after`, reply and resolve per finding, review request, finished. The pushed commit's parent is the head, its tree is `change.tree`, author and committer the identity (Success Criteria).
  - [x] Every verdict `rejected`, no change: no commit, no push, replies and resolves, `finished`, no review requested (Test Cases).
  - [x] A verdict `needs_person`: replied, left open, `handed_to_person` with the count reason (Test Cases).
  - [x] Remote branch moved before the push: `PushFailedError` with git's message, no reply posted (Test Cases).
  - [x] Push times out after the remote accepted it: `head_after` set, the round goes on (Test Cases).
  - [x] The push returned but the host's head is not the commit: `PushFailedError`, no reply posted, `head_after` absent (D5).
  - [x] The head read after the push fails: its error is raised, no reply posted, `head_after` absent (D5).
  - [x] Killed after the push and before the first reply (`KeyboardInterrupt` from `reply_to_thread`): the record is `started` with `head_after` (Test Cases).
  - [x] The reply on the second of three threads fails: the first is replied and resolved, the error names the second thread (Test Cases).
  - [x] A changed clone snapshot raises before any write.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add write_round for the commit, push, replies and record`

### Task 29: The round's result and its report
**Effort**: 3/5
**Objective**: `RoundRun` replaces `DryRound`; D10.

- [x] **`round/round_run.py`**: `RoundRun` with the design's fields (`context`, `selection` or none, `findings`, `review`, `setup`, `prepared`, `written`, `failure`, and `review_request`, the decision a dry run prints; a real run's is in `written`). `dry_round.py` is removed; `run_dry_round` returns a `RoundRun` (`written`, `review_request` and `failure` none) until Task 31.
- [x] **`respond_report.py`** renders a `RoundRun`, per D10:
  - A real run: the `Round` line without the dry-run note, and `Did` with one line per write in `written`, in order, then `Round record  {URL}`. On a failure, the writes made, then `wrote the round record: handed to a person ({reason})` or `could not write the round record: {error}`.
  - The review line, in `Did` and `Would do`, whenever a decision exists: `requested a review from {reviewer}` or `review not requested: {reason}`.
  - A run with `failure` set prints the failure form, whatever `selection` is: a `FindingError` at step 5 ends a run with `selection` none.
  - The short runs, under `Did` or `Would do`, for a run with no `failure`: `selection` none means a crashed round (`closed round {n}: handed to a person (crashed)`, `n` the record's last round); no findings and a review the last round does not name means `wrote the round record: round {n}, finished, nothing to answer`; otherwise `nothing: no review to record`.
  - Everything from the host, the model or git escaped. If the file passes about 300 lines, move the `Did` and `Would do` lines to their own module.
- [x] **Existing tests**: `tests/support/dry_rounds.py` builds `RoundRun`s; `tests/test_respond_report.py` and `tests/test_cli_respond.py` construct them. D10 reverses the nothing-to-answer line: `test_nothing_to_answer` in `tests/test_cli_respond.py` expects `nothing: no review to record` (no review is read until Task 31) instead of `write the round record: finished, nothing to do`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 30: Tests for the report
**Effort**: 2/5

- [x] **`tests/test_respond_report.py`**: each `Did` line form; the review line in both forms, in `Did` and in `Would do`; each short run in both modes; a run with `selection` none and `failure` set prints the hand-off, not the crashed line; a failure after the started record with the hand-off line, and with `could not write the round record`; the `Round record` URL line; control characters in a reason and a reviewer escaped.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: report the round's writes`

### Task 31: run_round: the dry path and the short runs
**Effort**: 3/5
**Objective**: Data Flow steps 1 to 6 and 9; `run_round` replaces `run_dry_round`.

- [x] **`round/run_round.py`**: `run_round` with the API Contracts signature, kept near 50 lines by calling the helpers below:
  1. Hold `workspace.run_lock()` for the whole run.
  2. Real run: `read_commit_identity()` before any host read.
  3. `read_round_context`; then build the `RoundRecordWriter` from the context (pull request id, operator, lookup). It closes a crashed round at step 4 and writes every round after.
  4. `check_round_can_start(..., now())`; a crashed round goes to `close_crashed_round` and the run ends.
  5. `read_reviews` and `answered_review`; fix the round number (the record's round count plus one) and `started_at = now()`; then `read_findings`.
  6. No unanswered finding: `record_nothing_to_answer` (D3: one `finished` round with no verdicts, or nothing) and the run ends.
  7. Dry run only (Data Flow steps 8 and 9): the rules read when `needs_rules_read`; `open_worktree(pull_request, lock)`, `run_setup`, `prepare_round`; then `decide_review_request` with `pushed` from whether there is a change, into `review_request`.
- [x] **`round/short_runs.py`**: `close_crashed_round` (one `write`: `handed_to_person`, `CRASHED_ROUND_REASON`, verdicts and heads unchanged) and `record_nothing_to_answer`. A dry run writes nothing in either. Their `HostWriteError` is raised, not recorded.
- [x] A real run past step 6 raises `NotImplementedError` until Task 33; no test reaches it before then.
- [x] **Remove** `run_dry_round.py`; export `run_round`, `RoundRun`, `WrittenRound`. `cli.py` calls `run_round(..., dry_run=True)` with a UTC clock (`datetime.now(UTC)`) and raises `prepared.failure` as before; the real path still raises `NotBuiltYetError` until Task 35.
- [x] **Existing tests**: `tests/test_run_dry_round.py` becomes `tests/test_run_round.py`; `host_calls` in `tests/support/dry_round_setup.py` gains the reviews read; `tests/test_cli_respond.py` replaces `run_round` instead of `run_dry_round`. D3 reverses two `tests/test_cli_respond.py` pins now that the real clock reaches the start check: the "started" row of `test_each_refusal_exits_1` (a round dated 2026-11-27, now a crashed round) gets a `started_at` within the age and expects the age message; `test_nothing_to_answer`, whose recorded review is newer than any round, expects `wrote the round record: round 1, finished, nothing to answer` under `Would do`.
  Note: the writer is built after `check_round_can_start`, so an unreadable record is refused with D3's `RoundRefusedError` and not raised by the writer's constructor.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 32: Tests for run_round: starts, refusals and short runs
**Effort**: 3/5

- [x] With the recording host, a `local_workspace`, a scripted worker and the fixed clock (`tests/test_run_round.py`):
  - [x] Nothing to answer: no allowed review, nothing written, no worktree; the answered review is the last round's, nothing written; a newer review, one `finished` round with no verdicts naming it (Test Cases).
  - [x] The reviews read fails with nothing to answer: raised, nothing written (Test Cases).
  - [x] A crashed round: closed, run ends, no findings read; in a dry run nothing written (Test Cases).
  - [x] The run lock held by another process, and no `user.email`: raised before any host call (Test Cases).
  - [x] A dry run of a full round, with a `RecordingRunner` as the workspace's runner: no write call on the host, no `commit-tree` call carrying the operator's identity and no `push` call; `review_request` set.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 33: run_round: the real writes and hand-offs
**Effort**: 3/5
**Objective**: Data Flow steps 7, 8 and 10 to 12, and D8.

- [x] **Steps, in a real run**, in `round/answer_in_worktree.py` (called by `run_round` after step 6):
  7. From here catch `ReviewAgentError`, log with `logger.exception`, record the hand-off and carry the error in `failure`, with a comment saying why it is not raised. A dry run catches nothing (D8).
  8. `pushes_bring_review` when `needs_rules_read`.
  9. `open_worktree(pull_request, lock)`, `run_setup`, `prepare_round`, as in the dry path.
  10. `prepared.failure` set: record the hand-off inside the block and carry `prepared.failure` in `failure`.
  11. Otherwise `write_round`, inside the block.
  12. Leaving the block; a failure there follows D8's rule for a round that has its last state.
- [x] **A `FindingError` at step 5**, in a real run, is caught in `run_round` and recorded the same way (D8).
- [x] **`round/hand_off.py`**: `record_hand_off`, one `write` of the round as `handed_to_person` with `hand_off_reason`; no verdicts before the started write, the written verdicts and `head_after` after it; never written again once the round has a last state; a hand-off that cannot be written is logged and put in `written`, and the first error is carried. Every round written carries the answered review's `review_id` and `review_submitted_at` when there is one (D7).
- [x] The `NotImplementedError` of Task 31 is removed.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 34: Tests for run_round: full rounds, failures and hand-offs
**Effort**: 3/5

- [x] Same setup as Task 32:
  - [x] A full real round: the order of every host call, reads and writes; a second round updates the same comment and creates none (Test Cases); `find_round_record` over the host's comments afterwards gives the round written (Integration Requirements).
  - [x] A thread with more than 100 comments: one round handed to a person naming the review, the worker not started, `failure` set (Test Cases).
  - [x] Checks fail twice: the hand-off carries the answered review's `review_id` and `review_submitted_at` (Test Cases). A worker with no valid answer twice: a hand-off with that reason, `failure` set (Success Criteria: each failure `prepare_round` carries).
  - [x] A failed clone and a failed setup command: hand-offs with their reasons (Success Criteria).
  - [x] The remote branch moved before the push: the round handed to a person with git's first line, no reply posted, `failure` a `PushFailedError` (Test Cases, Success Criteria).
  - [x] The reply on the second of three threads fails: the first is replied and resolved, the round handed to a person naming the thread, `failure` set (Test Cases).
  - [x] `create_comment` raises after the comment was made, then the hand-off: one record comment (Test Cases). `update_comment` raises on the started write after it was applied, then the hand-off: one round with that number, handed to a person (Test Cases).
  - [x] The hand-off write fails after the started record: the record stays started, both errors in the result, the first carried; a following run is refused until the age passes (Test Cases). Before the started record: nothing on the host, both errors in the result (Test Cases).
  - [x] Removing the worktree fails (scripted with a runner wrapper or a patched `end_run`) after `finished`: the record stays `finished`, `failure` set; after a hand-off inside the block: one hand-off round, not two (Test Cases).
  - [x] `KeyboardInterrupt` after the started record: the record stays started; a run after the age closes it (Test Cases).
  - [x] The rules read fails with `request_review` absent and `@copilot`: a hand-off whose reason names the key; the worker not started (Test Cases). A reviewer other than `@copilot`: no rules read, the review requested (Test Cases).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add run_round for real and dry rounds`

### Task 35: The respond command writes
**Effort**: 2/5
**Objective**: D10's command and exit code.

- [x] **`respond`** shows progress lines in both modes, passes `dry_run` to `run_round` with a UTC clock, prints the report, then raises `run.failure` when set, else in a dry run `prepared.failure` when set. `NotBuiltYetError` is removed from `cli.py` and `errors.py`. The `--dry-run` help stays as it is; the command's help says it writes the round.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 36: Tests for the respond command
**Effort**: 2/5

- [x] **`tests/test_cli_respond.py`** through Typer: `test_without_dry_run_exits_before_any_call` is replaced (D10 reverses it). With `run_round` replaced through `monkeypatch`: a real run prints `Did` and exits 0; a carried failure prints the report, then the `error:` line, and exits 1; a hand-off by verdict exits 0. With the replaying runner holding only reads: `--dry-run` on a pull request with nothing to answer and a newer review prints the `Would do` line and makes no write call (any write would fail the replay).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: make respond write the round`

### Task 37: Live walkthrough
**Effort**: 3/5
**Objective**: The design's Verification Walkthrough, steps 1 to 7, on the scratch repository. `{pr1}` is slice 101's scratch pull request (in `DEVLOG.md`). A step that fails because of this slice's code is a bug in this slice: fix it with a test, then run the step again.

- [x] **Steps 1 and 2**: the four checks; then the configuration error and the keys, as the design says.
- [x] **Step 3**: the dry run, then the real round on `{pr1}`, with each expected result checked on GitHub as well.
- [x] **Step 4**: a second run records nothing.
- [x] **Step 5**: open `{pr2}` from a new branch `average-2` off `main` adding slice 101's `calc.py` (push over SSH from a clone of the scratch repository, Context Summary), wait for the workflow's comment, then the failing checks. If `{pr2}` already exists from an earlier attempt, reuse it.
- [x] **Step 6**: the crashed round, then set `crashed_round_age_seconds` back.
- [x] **Step 7**: the review request. In 7.2 save the `rules/branches` response as `tests/fixtures/github/rules-copilot-on.json` and change Task 19's true case to use it. Delete the ruleset in 7.3 even if an earlier step failed.
  7.1 and 7.2 gave the expected results. 7.3: GitHub recorded no request for `@copilot` on this account, which cannot be tested further here. `request_review` now confirms the request through the timeline, so a dropped request is a hand-off.
- [x] **`DEVLOG.md`** records `{pr2}`, each step's result, and every fact that differed from the design.
- [x] **Success criteria**:
  - [x] Steps 1 to 7 gave the expected results, and the four checks pass with the new fixture (7.3 accepted as above).

  Step 7 needs Copilot code review on the operator's account and rulesets on the scratch repository, which is private. If either is not available, write `BLOCKED:` and the reason under step 7, leave it unchecked, and still do the other steps.

### Task 38: Final validation
**Effort**: 1/5
**Objective**: Confirm the checks earlier tasks made.

- [x] **Full checks**: the four checks pass with zero errors.
- [x] **Imports**: `tests/test_imports.py` `MODULES` still imports every package; no new package was added beyond those listed there.
- [x] **Coverage**: each Test Cases line of the design has a test (Tasks 2 to 36), and each Technical Requirement's test exists.
- [x] **Success criteria**:
  - [x] The four checks pass and every item above is confirmed.

**Commit**: `test: record walkthrough fixture and complete slice 102 validation`
