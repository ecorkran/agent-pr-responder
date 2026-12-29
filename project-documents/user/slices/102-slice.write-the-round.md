---
docType: slice-design
slice: write-the-round
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies:
- 101
interfaces:
- 103
- 104
dateCreated: 20261130
dateUpdated: 20261130
status: complete
turns: 35
promptTokens: 3287901
cachedTokens: 3032388
cacheWriteTokens: 255471
completionTokens: 90510
durationSeconds: 906.2
costUsd: 8.315081
usageRounds: 2
pricedRounds: 2
usageByModel:
  claude-fable-5-2:
    rounds: 2
    costUsd: 8.315081400000002
    completionTokens: 90510
revision_number: 1
---

# Slice Design: write-the-round

## Overview

This slice makes the second command write:

```
review-agent respond <pull-request-url>
```

Without `--dry-run` it does all thirteen steps of the architecture's round. It prepares the round as slice 101 does, then writes the round record as started, pushes one commit without force, replies on every thread, resolves the fixed and rejected ones, requests a review where one is needed, and writes the record as finished or handed to a person. It also closes a crashed round, records a review that left nothing to answer, and records every failure of a round as a hand-off.

Strategic context: `user/architecture/100-arch.review-loop.md`. This slice builds the host port's writes, the round record's writes (subsystem 7), the commit and the push of subsystem 4, and the submitted-reviews read.

## Value

- **The concept's first step is done:** one command, one pull request, one round, by hand.
- **Writing to the host is proven by itself,** the third of the slice plan's three proofs.
- **Slice 103 gets one function to call per pull request** (`run_round`), and slices 103 and 104 get a round record that exists on the host.

## Technical Scope

**Included:**

- `respond` without `--dry-run`, and `run_round`, which replaces `run_dry_round` for both modes.
- The host port's writes: reply on a thread, resolve a thread, create and update the round-record comment, request a review.
- New reads: submitted reviews, a branch's head, the pull request's node id, base branch and draft state, and whether a push already brings a review.
- The round record's life: started, finished, handed to a person, a crashed round closed, a review with nothing to answer.
- The commit and the push.
- Closing the worktree's `.git` file, its administrative directory and `commondir` as ways to change what git does (slice plan note, 20261125 and 20261127).
- Configuration keys `crashed_round_age_seconds`, `request_review_from` and `request_review`.
- The run lock held for the whole run.

**Excluded:**

- The watcher (slice 103), and the end rule, the merge and the measure (slice 104).
- Refusing a new round after a hand-off. A person may run `respond` again by hand; whether the watcher does is slice 103's decision.
- Signed commits. A repository that requires them rejects the push, which is a recorded hand-off.
- Forks, other provider types and extra environment variables: as slice 101 left them.

## Dependencies

### Prerequisites

- Slice 101, complete.
- On the machine, as for slice 101, plus the operator's `user.name` and `user.email` in git's global configuration (D5).
- No new package.

### Interfaces Required

Checked on 20261130 with `gh` 2.102.0 and `git` 2.50.1, on github.com.

- **Mutations, read from the GraphQL schema by introspection. None was run; each is first run by hand on a throwaway pull request (Implementation Notes, step 5).**
  - `addPullRequestReviewThreadReply(input: {pullRequestReviewThreadId, body})`
  - `resolveReviewThread(input: {threadId})`
  - `addComment(input: {subjectId, body})`, whose payload has `commentEdge`
  - `updateIssueComment(input: {id, body})`
- **Submitted reviews.** `pullRequest { reviews(first:, after:) { pageInfo nodes { id author { login } submittedAt } } }` returned the reviews of `cli/cli#15081`, the first by `copilot-pull-request-reviewer`.
- **Pull-request fields.** `pullRequest { id baseRefName isDraft }` exists.
- **A branch's head.** `repository { ref(qualifiedName:) { target { oid } } }`, run with the name `refs/heads/{branch}` written into the query, returned the scratch pull request's head, and `null` for a branch that does not exist. The code passes the name as a variable (D6); that form was not run.
- **Branch rules.** `gh api repos/{owner}/{repo}/rules/branches/{branch}` returns the active rules that apply to the branch, from repository and organization rulesets.
  - GitHub's OpenAPI description defines the rule type `copilot_code_review` with two boolean parameters: `review_on_push` ("Copilot automatically reviews each new push to the pull request") and `review_draft_pull_requests` ("Copilot automatically reviews draft pull requests before they are marked as ready for review").
  - For `cli/cli` and the branch `trunk`, a login with only read permission got that rule, with `review_on_push` false. No response with `review_on_push` true has been read; walkthrough step 7 makes one.
  - For the scratch repository it returned `[]`.
  - A branch name with a `/` works unencoded, and one with `%23` for `#` works. `?per_page=100` is accepted.
  - A repository that does not exist gives HTTP 404 and a non-zero exit.
- **Requesting a review.** `gh pr edit <number> --repo [HOST/]OWNER/REPO --add-reviewer <login>` adds or re-requests a reviewer, and `@copilot` requests Copilot (`gh pr edit --help`). Not run here.
- **git.** D4 and D5 list what was run in a throwaway repository.

## Architecture

### Component Structure

Under `src/review_agent/`:

| Module | Responsibility |
|---|---|
| `cli.py` (changed) | `respond` passes `dry_run` to `run_round`, prints the report, raises the failure. `NotBuiltYetError` is removed. |
| `config/` (changed) | The three new keys (D1). |
| `host/port/` (changed) | `HostPort` gains the reads and writes of D6. `PullRequest` gains `id`, `base_ref` and `is_draft`. New `SubmittedReview`. |
| `host/github.py`, `host/github_mapping.py` (changed) | The GitHub implementation of D6, and the mapping of the new fields and of `SubmittedReview`. |
| `host/github_mutations.py` | The mutation texts, so `github_queries.py` still holds only queries. |
| `host/github_rules.py` | The rules read: its argv, its parser and the Copilot rule (D9). |
| `host/github_responses/` (changed) | The Pydantic models of the new responses (D6). |
| `review_state.py` (changed) | Split into `read_round_context` and `read_findings` (D2). `before_findings` is removed. |
| `round_record/` (changed) | `RoundRecordLookup.comment`; `RoundRecordWriter` (D7). |
| `round/check_round_can_start.py` (changed) | Takes the time, and returns a crashed round (D3). |
| `round/prepare_round.py` (changed) | Its two `read_change()` calls pass the tree (D4). Nothing else. |
| `round/run_round.py`, `round/round_run.py` | `run_round` and its result `RoundRun`. They replace `run_dry_round.py` and `dry_round.py`. |
| `round/write_round.py` | Architecture steps 9 to 13: `write_round` and `WrittenRound` (Data Flow). |
| `round/review_request.py` | `decide_review_request` and `ReviewRequestDecision` (D9). |
| `workspace/` (changed) | See below. |
| `respond_report.py` (changed) | The report for a real run (D10). |

Changes inside `workspace/`:

- `workspace.py`: `run_lock` and `read_commit_identity` on `Workspace`; `open_worktree` takes the lock token, reads the administrative directory, and passes the `Worktree`'s `admin_dir` to `end_run` (D2, D4).
- `run_lock.py`: creates the state directory; yields a `RunLock`.
- `worktree.py`: the constructor gains `admin_dir` and `index_path`; `tree_id`, `read_change(tree)`, `commit_change`, `push` (D4, D5). `changed` and `changed_paths` keep their signatures.
- `change.py`: `Change.tree`.
- `run_git.py`, `refresh_clone.py`, `clone_snapshot.py`, `end_run.py`: every git call gets the repository environment of D4. `capture_clone_snapshot` and `end_run` take the administrative directory as an argument, so the worktree's `HEAD` is never read through the `.git` file. `end_run` also removes the state `index`.
- `workspace_paths.py`: the `index` path.
- `build_git_args.py`: `push` joins `NETWORK_SUBCOMMANDS`.

New errors in `errors.py`: `PushFailedError` and `HostWriteError`, both `ReviewAgentError`s.

**The seam for tests.** `run_round` takes the host, the workspace, the worker and the clock. Tests pass a recording host that implements `HostPort` in memory, a `Workspace` whose clone URL is a local repository (so the push is a real `git push`), a scripted `Worker` and a fixed time. The `Workspace`'s parent environment sets `GIT_CONFIG_GLOBAL` to a file the test wrote, with an identity or without one, so no test reads the developer's own git configuration. `GitHubHost`'s writes are tested through the replaying runner.

### Data Flow

`run_round(url, config_path, host, workspace, worker, now, *, dry_run)` returns a `RoundRun`. Architecture step numbers are in brackets.

1. Take the run lock (D2). Held by another run: `WorkspaceError`, and nothing is read.
2. Real run only: read the commit identity (D5). Missing: `WorkspaceError`, and nothing is read from the host.
3. `read_round_context`: the configuration, the operator, the pull request, the comments and the round record [1, 2].
4. `check_round_can_start` [3]. A refusal is raised and nothing is written. When it returns a crashed round, the round is closed as handed to a person and the run ends (D3).
5. Read the submitted reviews and pick the answered review (D6). Then read the findings [4]. A `FindingError` here is recorded as a hand-off (D8).
6. With no finding to answer: D3 decides whether a round is recorded, and the run ends.
7. **The round starts here, at the architecture's step 5.** Until here every error but that `FindingError` is raised and nothing is recorded. From here a failure of a real run is recorded as a hand-off (D8).
8. Read whether a push already brings a review, when D9 needs it.
9. Open the worktree, run the setup command, `prepare_round` [5 to 8]. These are slice 101's steps; `prepare_round` changes only in how it reads the change (D4). A dry run returns after this step.
10. `prepared.failure` set: record the hand-off (D8), inside the `open_worktree` block.
11. Otherwise `write_round`, inside the block:
    1. Compare the run's clone snapshot, the worktree's `HEAD` included. A difference is a failure.
    2. When there is a change: make the commit from `change.tree` (D5). It is local and creates no ref.
    3. Write the round to the record as `started`, with the head and every verdict [9].
    4. When there is a change: push the commit, then read the branch's head from the host (D5) [10].
    5. When the push is done: write the round again, still `started`, with `head_after`. A run killed after this leaves a record that names the pushed commit.
    6. For each finding, in order: reply; then resolve when the verdict is `fixed` or `rejected` [11].
    7. Request a review when D9 says so [12].
    8. Write the round as `finished`, or as `handed_to_person` when any verdict needs a person [13].
12. Leaving the block removes the worktree and compares the snapshot, as in slice 101. A failure there is handled by D8's rule for a round that has its last state.

### State Management

- **On the host:** the round record, one comment (D7). It is the only state that outlives a run.
- **On disk,** added to slice 101's layout: `index`, a file in the state directory. It is the git index review-agent stages into (D4). It is removed before each use, and by `end_run`. Its `index.lock` is removed before each use too: the run lock is held, so only a killed git can have left one.
- **In the program:** `RoundRun`, built once and printed.

## Technical Decisions

### D1 — Configuration keys
Status: decided
- Three keys join the repository's section:

  ```toml
  crashed_round_age_seconds = 14400
  request_review_from = "@copilot"
  request_review = true
  ```

  The values are this example's.
- **`crashed_round_age_seconds`** is required, 1 or more. A round recorded as started for longer than this is a crashed round (D3). It must be longer than a round can last: the worker's four calls, the commands and the pushes. Nothing checks that.
- **`request_review_from`** is optional: the reviewer a review is requested from, as `gh pr edit --add-reviewer` takes it. Non-empty, no whitespace. Absent: this repository never has a review requested.
- **`request_review`** is optional, `true` or `false`. It is the explicit setting. Absent: a review is requested, except that for the reviewer `@copilot` the branch's rules decide (D9). `request_review = true` with no `request_review_from` is a `ConfigError` at load.
- As in slice 101, the keys are validated at load, so a configuration written for slice 101 stops loading until `crashed_round_age_seconds` is added, and the error names it.

### D2 — One function for both modes, and one lock for the whole run
Status: decided
- `run_round` replaces `run_dry_round`. A dry run is the same function with every write left out, so the dry run cannot differ from the round it previews. `DryRound` becomes `RoundRun`.
- **The run lock moves out of `open_worktree`.** `Workspace.run_lock()` is a context manager with slice 101's `flock`. It creates the state directory first, and yields a `RunLock`. `run_round` holds it from before the first host read until after the last write.
  - Reason: two runs on one machine could each read "no record" and each create a record comment. Two record comments is the state only a person can clear (slice 100, D6). With the lock held across the read and the write, that cannot happen on one instance.
  - A lock that is held now fails before the round starts, so it is never recorded as a hand-off.
  - Runs on two machines are still not excluded, as the architecture's Risks section says.
- **`open_worktree(pull_request, lock)` takes the `RunLock`.** It deletes a clone when it finds a marker, which is safe only under the lock; the argument makes a call without the lock a type error. The workspace remembers the `RunLock` its `run_lock()` yielded until the block ends, and `open_worktree` accepts only that object: a released, hand-built or other workspace's lock is a `WorkspaceError` before anything is touched.
- **`read_review_state` is split.**
  - `read_round_context(url, config_path, host) -> RoundContext` reads up to the round record. `RoundContext` has `ref`, `repository`, `operator`, `pull_request` and `round_record`.
  - `read_findings(context, host) -> FindingSelection` reads the threads.
  - `ReviewState` becomes `context` and `selection`; it no longer repeats the five fields. `read_review_state` builds it from the two functions, for `findings`, and loses its `before_findings` argument.
- This changes `open_worktree`, which slice 101's design said slice 102 would not need to change. D4 changes it as well, and `prepare_round` in one call.

### D3 — When a round is recorded
Status: decided
- **`check_round_can_start(repository, operator, pull_request, round_record, now)`** runs in this order:
  1. The round record cannot be read: refused (slice 101's refusal 5, moved first).
  2. The last round is `started` and older than `crashed_round_age_seconds`, measured from its `started_at` to `now`: it returns that round.
  3. Slice 101's refusals 1 to 4: not open, not the operator's, a fork, no push permission.
  4. The last round is `started`: refused, with a message giving the age it must reach.
  5. The limit refusal, as before.
- The crashed round comes before the pull-request refusals and the limit, so it is closed even when the pull request has since closed or the record is at the limit. Closing it writes only the operator's own comment.
- **A crashed round is closed and the run ends.** The round's state becomes `handed_to_person` with the reason `CRASHED_ROUND_REASON`, a constant saying the run that started the round did not finish and its threads may be unanswered. Its verdicts and heads stay as written. No new round starts in that run: what the crashed run wrote is not known. Exit code 0.
- **Nothing to answer.** The round is recorded only when a review exists that the record does not name yet:
  - the answered review (D6) exists, and its id is not the last round's `review_id`: write a round that is `finished` with no verdicts;
  - otherwise: write nothing, and say so.

  Reason: every round counts toward `round_limit`. Without this rule a second run by hand would use up a round, and a `finished` round would be written over a hand-off whose thread the operator already answered.
- A `finished` round with no verdicts is what "nothing to do" looks like in the record. No field is added.

### D4 — Every git call names its repository in the environment
Status: decided
- **The problem** is the slice plan's two notes on the `.git` file and `commondir`. Two more of the same kind were reproduced here in a throwaway repository:
  - a `commondir` file at the clone's root, which the next run's `fetch` reads with the operator's credentials;
  - an entry swapped in the administrative directory's index and flagged `skip-worktree`, so `git add --all` commits content the checks never saw.
- **The rule.** No git call that has a repository discovers it. Each gets, on top of its environment:
  - on the clone: `GIT_DIR` and `GIT_COMMON_DIR`, both the clone;
  - on the worktree: `GIT_DIR` = the administrative directory, `GIT_COMMON_DIR` = the clone, `GIT_WORK_TREE` = the worktree, `GIT_INDEX_FILE` = the state directory's `index`.

  With these set, git reads neither `.git` file nor any `commondir`, and never the administrative index. Checked: in all four cases the tree id was the same as for an untouched worktree and the filter did not run.
- **Three calls have no repository and get no overlay:** `git clone`, `git --version` and `git config --global` (D5).
- **The administrative directory's path** is read without git: directly after `git worktree add`, before anything else runs there, review-agent reads the worktree's `.git` file and takes the path after `gitdir:`. It must be inside the clone's `worktrees` directory, else `WorkspaceError`. It is read once and held by the `Worktree`.
- **`tree_id()` builds the tree from the files:** remove `index`, `git read-tree {head}`, `git add --all`, `git write-tree`. `read-tree` first keeps a tracked file that `.gitignore` matches (checked: it is not reported as deleted).
- `read_change(tree)` takes the tree `tree_id()` returned and diffs the head against it (`git diff {head} {tree}`). `Change` gains `tree`. `prepare_round`'s two calls become `read_change(worktree.tree_id())`.
- The overlay is for review-agent's own git calls only. The worker and the commands get slice 101's isolated environment and use the worktree as any git user would. Their `git diff` now shows the edits so far, because review-agent no longer stages into their index.
- The worktree's `HEAD` is still read, through the administrative directory, and compared after every step, so a commit by the worker still fails the run.
- **Cost.** Every `tree_id()` hashes every file. Accepted.
- **What this does not close.** Both stay open until the second OS user of slice 105:
  - git still reads `.gitignore` and `.gitattributes` from the worktree, and ignore and attribute files under `HOME`. These can keep a file out of the commit or change line endings. They cannot put in content that was not in the files.
  - The worker can write the operator's global git configuration, which `fetch` and `push` read with the parent's environment. A `url.*.insteadOf` there sends the push elsewhere. D5 reads the branch's head from the host after the push, so the record never claims a push that did not reach the branch; the credential is still exposed.
- Rejected: adding the administrative directory to the clone snapshot. It detects a change after git has already read it.

### D5 — The commit and the push
Status: decided
- **Identity.** The commit is the operator's. `read_commit_identity` runs `git config --global --includes --get user.name` and the same for `user.email`, with the parent's environment, in the state directory. A missing value is a `WorkspaceError` naming the key. It runs at step 2, before any host read and before any model spend. Rejected: the `review-agent@localhost` identity of the own-review snapshot, which would put commits by nobody on a person's branch.
- **Commit.** `worktree.commit_change(tree, message, identity)` runs `git commit-tree {tree} -p {head}` with the identity in the four `GIT_AUTHOR_*` and `GIT_COMMITTER_*` variables. `write_round` passes `change.tree`, so the worktree is not read again: the commit holds exactly the tree whose diff the report prints and the checks passed on. `HEAD` does not move and no ref is created. `snapshot_commit` calls the same method with `tree_id()` and the `review-agent` identity, so there is one `commit-tree` call.
- **Message.** Subject: `Address review findings (review-agent round {n})`. Body: one line per `fixed` finding, its URL. One template, in one constant.
- **Push.** `worktree.push(commit, branch)` runs `git push origin {commit}:refs/heads/{head_ref}` in the clone, with no `--force` and no `+`. Like `clone` and `fetch`, it gets the parent's environment and `gh` as the only credential helper, on the command line. The parent's environment stays in the workspace package and never enters `Worktree.env`. A non-zero exit or a runner error is a `PushFailedError` carrying git's stderr. Timeout: `GIT_NETWORK_TIMEOUT_SECONDS`.
- **The host says whether the push happened.** After the push, whether it returned or raised `PushFailedError`, `write_round` calls `host.read_branch_head(ref, head_ref)`.
  - The head is the commit: the push is done, `head_after` is the commit, and the round goes on. This covers a push that timed out after the remote accepted it.
  - Anything else: `PushFailedError`, and the round is handed to a person (D8).
  - The read itself fails: the round is handed to a person with `head_after` absent.
- Checked: the push from the bare clone by commit id updates the remote branch and creates no ref in the clone; when the remote branch has moved, it is rejected with exit code 1.

### D6 — The host port's new reads and writes
Status: decided
- The signatures are in API Contracts. What they do not say:
  - `PullRequest.id` (the node id), `base_ref` and `is_draft` come from `id`, `baseRefName` and `isDraft` in the pull-request query. None has a default: every test that builds a `PullRequest` passes them, and the fixture is recorded again.
  - `read_reviews` is paged as the other lists are. `SubmittedReview` has `id`, `author_login` and `submitted_at`. A review with no `submittedAt` is left out.
  - `read_branch_head` returns the commit `refs/heads/{branch}` points at. Its query declares `$qualifiedName: String!` and the name is passed with `-f`, as every other string is; it is never written into the query text.
  - `request_review` runs `gh pr edit {number} --repo {host}/{owner}/{repository} --add-reviewer {reviewer}`, with `gh_env()` and `GH_TIMEOUT_SECONDS`. `gh` exits 0 even when GitHub drops the request (walkthrough step 7.3), so it reads the id of the pull request's newest `ReviewRequestedEvent` (`timelineItems(itemTypes: [REVIEW_REQUESTED_EVENT], last: 1)`) before and after the edit. No new id is a `HostWriteError`. The event's `totalCount` is not used: it counts events the query does not return.
- **The answered review** is the allowed reviewers' review with the latest `submitted_at`, compared with `login_in`.
- The four mutations go through `gh api graphql --hostname`, as the reads do, with every string passed by `-f` (slice 100 checked that `-f` never reads a file).
- **Errors.** `read_response` and `_exit_error` take the error type and the verb, so the checks exist once. A read raises `HostError` and says "reading"; a write raises `HostWriteError`, says "writing", and names the write and the thread or comment. This holds for a non-empty `errors` array and for a non-zero exit, of a mutation and of `gh pr edit`. The runner's errors pass through unchanged, as they do for reads.
- **Response models,** in `host/github_responses/`, one per response, as for the existing reads:
  - `ReviewNode` and `ReviewsResponse` for the reviews;
  - `BranchHeadResponse` for the branch's head;
  - `AddCommentResponse`, whose `commentEdge.node` is the existing `CommentNode`;
  - `ReplyResponse`, `ResolveThreadResponse` and `UpdateCommentResponse`, each for a payload that selects the id of what it wrote (`comment { id }`, `thread { id }`, `issueComment { id }`);
  - `BranchRuleNode` for one rule of the rules response: `type`, and `parameters`, which is optional because many rule types have none.
- A test asserts that no text in `github_queries.py` is a mutation and that every text in `github_mutations.py` is one.
- Each write logs one `INFO` line.
- Rejected: `requestReviewsByLogin`. It exists, but the caller must know whether the reviewer is a user or a bot. `gh pr edit` is the route the concept recorded as working.

### D7 — Writing the round record
Status: decided
- `RoundRecordLookup` gains `comment`: the operator's record comment, when there is exactly one. It has no default; every construction passes it.
- `RoundRecordWriter(host, ref, operator, pull_request_id, lookup)` is the one holder of the comment's id and of the record. It has one method:
  - `write(round)` puts the round into the record: it replaces the round with the same `number`, or adds it when there is none. It renders the whole record with `render_round_record` and writes the whole body, creating the comment when there is none and updating it otherwise.
- **The round's number is fixed once,** at step 5: one more than the number of rounds in the record read at step 3. Every write of that round carries it, so writing a round twice never makes two rounds.
- **The writer's record is the host's last confirmed state.** A write that raised may still have been applied. After any error from `create_comment` or `update_comment`, the writer reads the comments again and runs `find_round_record` before its next write, and takes the comment and the record found there. A second comment is never created. When that read fails, the next write raises its error and writes nothing.
- `started_at` is `now` at step 5.
- **Every round this slice writes carries the answered review's `review_id` and `review_submitted_at`, when there is one:** a started round, a hand-off written before it, and a round with nothing to answer. The reviews are read at step 5, before any of them.
- The model does not change. At `started`, `verdicts` already holds every verdict of the answer in use; its keys are the thread ids the architecture's step 9 asks for.
- `head_after` is the pushed commit, written as soon as the push is done (Data Flow 11.5). It stays absent when nothing was pushed.

### D8 — Every failure of a round is a recorded hand-off
Status: decided
- From step 7, `run_round` catches `ReviewAgentError`, logs it with `logger.exception`, records the hand-off, and carries the error in `RoundRun.failure`. `respond` prints the report and then raises it, as slice 101 does with `prepared.failure`. This is a deliberate exception to the project's exception-handling rule, since the handler catches the base error and does not re-raise it: every caller of `run_round` must raise `failure` when it is set. A comment at the handler says so.
- **A `FindingError` at step 5 is handled the same way.** It does not go away on a second run, so an unrecorded one would have the watcher read the same review on every poll. The other errors before step 7 (the host's and the runner's) may pass on a second run and are raised: a hand-off for each would use up a round.
- **The hand-off is one `write` of the round** as `handed_to_person` with the reason. Before the round was written as started it has no verdicts, because nothing was posted. After, it keeps the verdicts as written and `head_after` when the push was done. This covers a failed push and a reply, resolve or review request that failed.
- **A round that already has its last state is not written again.** When the error comes after the round was written as `finished` or `handed_to_person` (leaving the `open_worktree` block can fail), it is carried in `failure` and the record is left as it is.
- **When the hand-off cannot be written,** that error is logged and added to the report, and the first error is the one raised.
- **The reason** is the error's first line, with the state directory's path replaced by `{state}` and the operator's home directory by `~`, cut to `REASON_LIMIT` characters, one constant. The record is a comment others read, and git's errors name directories under the operator's home. For a hand-off by verdict the reason is the count of findings that need a person.
- In a dry run nothing is caught here: errors are raised as in slice 101.

### D9 — Requesting a review
Status: decided
- `decide_review_request(repository, round_number, pushed, needs_person, pushes_bring_review)` returns a `ReviewRequestDecision`: the reviewer or none, and the reason, one value of an enum. The first of these that holds decides:
  1. `request_review_from` is absent: no request.
  2. `request_review` is `false`: no request.
  3. This is the last round (`round_number` equals `round_limit`): no request.
  4. A verdict needs a person: no request. The loop ends for this pull request.
  5. Nothing was pushed: no request. The reviewer would see the same code.
  6. `request_review` is `true`: request.
  7. The reviewer is `COPILOT_REVIEWER` (`@copilot`, one constant) and `pushes_bring_review` is true: no request.
  8. Otherwise: request.
- **`pushes_bring_review(pull_request)`** is read at step 8, and only when rows 1 to 3 do not already decide, `request_review` is absent and the reviewer is `COPILOT_REVIEWER`. GitHub's implementation, in `github_rules.py`:
  - **The call:** `gh api --hostname={host} repos/{owner}/{repo}/rules/branches/{base_ref}?per_page=100`, with each segment of the branch name percent-encoded, `gh_env()` and `GH_TIMEOUT_SECONDS`. The argv is built by `build_rest_argv(host, path)`.
  - **The parser:** `read_rules_response(result) -> list[BranchRuleNode]` validates stdout as a list of rules. Rule types and keys it does not use are ignored.
  - **The result** is true when a rule of type `copilot_code_review` has `parameters.review_on_push` true and, for a draft pull request, `parameters.review_draft_pull_requests` true as well. The three names are constants.
  - **Errors:** a non-zero exit, a response that is not a list of rules, or a full page of 100 rules is a `HostError` whose message says to set `request_review`. It comes before the worker starts, and is a recorded hand-off by D8.
- The same function gives the dry run its line, with `pushed` taken from whether there is a change.

### D10 — The report and the exit code
Status: decided
- A real run prints slice 101's report with two changes: the `Round` line has no dry-run note, and `Would do` is replaced by `Did`, the writes that were made, in order:

  ```
  Did
    wrote the round record: round 1, started
    committed {sha}, and pushed to {branch} without force
    replied on 3 threads and resolved 2
    requested a review from {reviewer}
    wrote the round record: handed to a person (1 of 3 findings needs a person)
  Round record  {the comment's URL}
  ```

- The review line is always present when the round got that far: `requested a review from {reviewer}`, or `review not requested: {reason}`. The dry run's `Would do` list gains the same line, worded `request a review from {reviewer}` when there is one to request.
- On a failure, `Did` lists the writes made before it, then `wrote the round record: handed to a person ({reason})` or `could not write the round record: {error}`. The `error:` line follows on stderr.
- The short runs print the header and one line: `Did  closed round {n}: handed to a person (crashed)`; `Did  wrote the round record: round {n}, finished, nothing to answer`; `Did  nothing: no review to record`. A dry run prints them under `Would do`, with `close` for `closed` and `write` for `wrote`.
- `WrittenRound` holds what the lines need: the writes made, the commit, the review decision, the record comment's URL and the record-write error, if any.
- **Exit code.** 1 when the run raised or carried a failure. 0 otherwise, including a hand-off by verdict and a crashed round closed: the command did what it is for.
- Everything from the host, the model or git is escaped, as in slice 101.

## Implementation Details

### API Contracts

```python
def run_round(
    url: str,
    config_path: Path,
    host: HostPort,
    workspace: Workspace,
    worker: Worker,
    now: Callable[[], datetime],
    *,
    dry_run: bool,
) -> RoundRun:
    """
    Raises, with nothing recorded:
        TargetError, ConfigError, RepositoryNotConfiguredError,
        WorkspaceError (the lock is held, or no commit identity),
        RoundRefusedError, HostError from the reads of steps 3 to 5,
        HostWriteError from closing a crashed round or recording a
        review with nothing to answer, and the runner's errors
        (CommandStartError, CommandTimedOutError, CommandOutputError)
        from any of those host calls.
        In a dry run also FindingError and everything slice 101's
        run_dry_round raises.
    Carried in RoundRun.failure, real run only:
        a FindingError at step 5, and every ReviewAgentError from
        step 7 on.
    """

def read_round_context(url: str, config_path: Path, host: HostPort) -> RoundContext: ...
def read_findings(context: RoundContext, host: HostPort) -> FindingSelection: ...

def check_round_can_start(
    repository: RepositoryConfig,
    operator: Operator,
    pull_request: PullRequest,
    round_record: RoundRecordLookup,
    now: datetime,
) -> Round | None: ...   # the crashed round to close; raises RoundRefusedError

class HostPort(Protocol):   # added to slice 100's reads
    def read_reviews(self, ref: PullRequestRef) -> list[SubmittedReview]: ...
    def read_branch_head(self, ref: PullRequestRef, branch: str) -> str | None: ...
    def pushes_bring_review(self, pull_request: PullRequest) -> bool: ...
    def reply_to_thread(self, ref: PullRequestRef, thread_id: str, body: str) -> None: ...
    def resolve_thread(self, ref: PullRequestRef, thread_id: str) -> None: ...
    def create_comment(
        self, ref: PullRequestRef, pull_request_id: str, body: str
    ) -> PullRequestComment: ...
    def update_comment(self, ref: PullRequestRef, comment_id: str, body: str) -> None: ...
    def request_review(self, ref: PullRequestRef, reviewer: str) -> None: ...

class RoundRecordWriter:
    def write(self, round_: Round) -> None: ...

class Workspace:   # added or changed
    def run_lock(self) -> AbstractContextManager[RunLock]: ...
    def read_commit_identity(self) -> CommitIdentity: ...   # name, email
    def open_worktree(
        self, pull_request: PullRequest, lock: RunLock
    ) -> AbstractContextManager[Worktree]: ...

class Worktree:   # added or changed
    def __init__(
        self, path: Path, head_sha: str, clone_path: Path, admin_dir: Path,
        index_path: Path, runner: CommandRunner, env: Mapping[str, str],
        *, parent_env: Mapping[str, str],   # for push only; never in env
    ) -> None: ...
    def read_change(self, tree: str) -> Change: ...   # stat, diff, tree
    def commit_change(
        self, tree: str, message: str, identity: CommitIdentity
    ) -> str: ...   # the commit id
    def push(self, commit: str, branch: str) -> None: ...   # raises PushFailedError
```

`RoundRun`: `context` (`RoundContext`), `selection` (`FindingSelection`, or none when the run ended before the findings were read), `findings`, `review` (the answered review or none), `setup`, `prepared`, `written` (`WrittenRound | None`; none in a dry run), `failure`, `review_request` (the `ReviewRequestDecision` a dry run prints; a real run's is in `written`).

## Integration Points

### Provides to Other Slices

- **103:** `run_round`, the one function the watcher calls per pull request, with the raised and carried errors its contract lists; `read_reviews` and the answered-review rule, for "newer than the review named in the round record"; `run_lock`, which already makes rounds run one at a time.
- **104:** the round record on the host, with `handed_to_person` and its reason, for the end rule and the measure; the host port to extend with check status and the merge.

### Consumes from Other Slices

- From slice 100, unchanged: `render_round_record`, `find_round_record`, the record model, `login_in`, `unanswered_findings`, `escape_control_characters`.
- From slice 101, unchanged: `PreparedRound`, `run_setup`, the isolated environment, `ProcessWorker`.
- Changed here: everything the Component Structure marks as changed.

## Success Criteria

### Functional Requirements

- [ ] `respond <url>` on a pull request with unanswered findings makes, in this order: the record as started, the push, the record with `head_after`, one reply per finding with a resolve for each fixed or rejected one, the review request when D9 says so, and the record as finished or handed to a person. It prints the report with `Did` and exits 0.
- [ ] The pushed commit's parent is the pull request's head, its tree is the tree whose diff the report prints, and its author and committer are the operator's git identity.
- [ ] A pull request has one record comment however many rounds it has had.
- [ ] Every `ReviewAgentError` from step 7 on ends as a round recorded as handed to a person with its reason, and exit 1. This includes a failed clone, a failed setup command, each failure `prepare_round` carries, a failed push and a failed write.
- [ ] `respond --dry-run` writes nothing to the host and makes no commit and no push.
- [ ] A worker that rewrites the worktree's `.git` file, either `commondir`, or the administrative index changes neither the tree review-agent computes nor what git runs.

### Technical Requirements

- [ ] `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` pass with zero errors.
- [ ] `run_round` is tested with the recording host, a local remote, a scripted worker and a fixed time: the order of the writes for a full round, and each line of Test Cases.
- [ ] Each `GitHubHost` write and new read is tested through the replaying runner: its arguments, a GraphQL `errors` array, and a non-zero exit. `read_reviews` and `pushes_bring_review` each have a fixture recorded from github.com. The rules read has two: the `cli/cli` response, where `review_on_push` is false, and the response recorded at walkthrough step 7, where it is true. Until that step has been run, the true case is tested with the `cli/cli` response and that one value changed.
- [ ] A test asserts that every git argument list review-agent runs, other than D4's three calls with no repository, is run with `GIT_DIR` and `GIT_COMMON_DIR` set, and that only `clone`, `fetch`, `push` and `config --global` get the parent's environment.
- [ ] The four attacks of D4 are tests on a real local worktree, each asserting the tree id and that a filter marker file was not created.
- [ ] `decide_review_request` is tested row by row, and `check_round_can_start` step by step.
- [ ] `RoundRecordWriter` is tested for create, then update, and a body that `find_round_record` reads back.
- [ ] `respond_report` is tested for each `Did` line form.
- [ ] Tests of the command through Typer cover: a real run printed with exit 0, a carried failure with exit 1, and `--dry-run` making no write call.
- [ ] **Existing tests are rewritten to the new contracts:**
  - `tests/support/dry_round_setup.py` (`host_calls`), `tests/test_run_dry_round.py` and `tests/test_cli_respond.py`: the reviews read is added to the replayed calls; a refusal or a nothing-to-answer run now leaves a state directory with the lock file; `run_dry_round` and the `NotBuiltYetError` test are replaced by `run_round`.
  - `tests/test_workspace_lock.py`: the held lock is tested on `run_lock`.
  - Every call of `open_worktree` passes a `RunLock`: `tests/test_workspace_worktree.py`, `tests/test_workspace_clone.py`, `tests/test_workspace_lock.py`.
  - `tests/test_workspace_clone.py` and `tests/test_workspace_args.py`: network calls get the parent's environment plus the overlay; `push` is a network call.
  - `tests/test_round_commands.py`: its assertion that every git call's environment equals `worktree.env` becomes "equals `worktree.env` plus the worktree overlay of D4".
  - `tests/test_round_refusals.py`: the fifth argument and the new order.
  - `tests/test_review_state.py`: the `before_findings` tests are replaced by tests of the two functions.
  - Every construction of `Worktree`: `tests/test_worktree.py`, `tests/test_process_worker.py`, and `tests/support/round_setup.py`, which `tests/test_prepare_round.py` and `tests/test_round_commands.py` use.
  - `tests/test_worktree.py`: `read_change` takes the tree. `tests/test_clone_snapshot.py`: the snapshot takes the administrative directory.
  - Every construction of `PullRequest`, `RoundRecordLookup`, `ReviewState`, `Change` and `DryRound`: `tests/support/workspace_setup.py`, `tests/support/dry_rounds.py`, `tests/test_findings_report.py`, `tests/test_respond_report.py`, `tests/test_round_refusals.py`.
  - `tests/fixtures/github/pull-request.json` is recorded again; `tests/support/config_text.py` and the other section texts gain `crashed_round_age_seconds`.

### Integration Requirements

- [ ] `findings` on the pull request after a round prints the round record that round wrote.
- [ ] Slice 103 can call `run_round` once per pull request and learn from its result whether a round was written.

### Verification Walkthrough

Run twice on 20261130. The first run (pull requests 1 and 3) found that step 7.3 reported a review request GitHub had not recorded; this was fixed. The second run (pull requests 6 and 7), after the fix, gave the results below at every step. The output shown is from the second run.

Names: `{name}` is `{operator}/review-agent-scratch`, where `{operator}` is the output of `gh api user --jq .login` (stop if it is empty). Its workflow posts one review comment on `calc.py` line 2 when a pull request opens. `{pr1}` is pull request 6 (branch `average-3`); `{pr2}` is pull request 7 (branch `average-4`). Steps 2 to 7 change `~/.config/review-agent/config.toml` (copy that file first, and put it back afterwards); steps 3 to 7 write to `{name}`. Progress and `INFO` lines go to stderr; the output shown is stdout unless it says otherwise.

**To run it again:** these pull requests have had their rounds and their threads are resolved. Open two new ones from new branches, in a clone of `{name}` made in a new temporary directory. `0521e5b3413935ddcdb62a2e5c334641dac8c50e` is the first commit of pull request 1, whose `calc.py` has the bug. Write `${first}` with braces: in zsh `$first:calc.py` applies a modifier, and the file comes out empty.

```bash
git clone git@github.com:{name}.git "$(mktemp -d)/clone"   # then cd into it
first=0521e5b3413935ddcdb62a2e5c334641dac8c50e
git fetch origin refs/pull/1/head
git checkout -b {branch} origin/main
git show "${first}:calc.py" > calc.py
git add calc.py && git commit -m "Add average" && git push origin {branch}
gh pr create --repo {name} --base main --head {branch} --title "Add average" --body "Walkthrough fixture."
gh api repos/{name}/pulls/{number}/comments   # wait until the workflow's comment is listed
```

1. **Build and checks.**

   ```bash
   uv sync
   uv run ruff check && uv run ruff format --check && uv run pyright && uv run pytest
   ```

   Output: `All checks passed!`, `227 files already formatted`, `0 errors, 0 warnings, 0 informations`, `667 passed`.

2. **Configuration.** With a section written for slice 101, run `uv run review-agent findings {pr1}`. Output on stderr (after a log line naming the file), exit 1:

   ```
   error: configuration {home}/.config/review-agent/config.toml is invalid: repositories."github.com/cli/cli".crashed_round_age_seconds: Field required; repositories."github.com/{name}".crashed_round_age_seconds: Field required
   ```

   Add `crashed_round_age_seconds = 14400` to **every** section (the whole file is validated). In the scratch section also set `round_limit = 3` and `checks = [["python3", "-c", "import calc"]]`. Leave `request_review_from` unset until step 7. The command then prints the one finding and `Round record  none`.

3. **A full round.**

   ```bash
   uv run review-agent respond {pr1} --dry-run
   uv run review-agent respond {pr1}; echo "exit $?"
   gh pr view {pr1} --json headRefOid,commits --jq '{head: .headRefOid, last: .commits[-1].messageHeadline}'
   uv run review-agent findings {pr1}
   ```

   The dry run ends:

   ```
   Would do
     write the round record: round 1, started
     commit, and push to average-3 without force
     reply on 1 thread and resolve 1
     review not requested: `request_review_from` is not set
     write the round record: finished
   ```

   The real run printed, then `exit 0` (the commit id differs on each run):

   ```
   Did
     wrote the round record: round 1, started
     committed 4067c06e51632dd9449b65564106880f0bce95ed, and pushed to average-3 without force
     replied on 1 thread and resolved 1
     review not requested: `request_review_from` is not set
     wrote the round record: finished
   Round record  https://github.com/{name}/pull/6#issuecomment-7281114952
   ```

   `gh pr view` gave that commit as the head, with the headline `Address review findings (review-agent round 1)`. `findings` printed `Round record  round 1  finished  …  fixed 1, rejected 0, needs_person 0` and `Findings: 0`. On GitHub the thread was resolved with the reply, and there was one record comment. `gh api repos/{name}/commits/{commit}` showed the old head as the only parent and the identity in git's global configuration as author and committer. The commit's diff in the clone under `~/.local/state/review-agent/clones/` equalled the diff the report printed. The model's reply, verdict and fix differ between runs; with `round_limit = 3` the dry run's counts hold when the finding is judged `fixed`.

4. **Nothing new.** `uv run review-agent respond {pr1}` printed `Round         2 of 3`, `Findings      nothing to answer` and `Did           nothing: no review to record`, exit 0. The record comment's `updated_at` did not change.

5. **A failure is a hand-off.** Set `checks = [["false"]]`, then `uv run review-agent respond {pr2}; echo "exit $?"`. The report ended:

   ```
   Did
     wrote the round record: handed to a person (checks failed twice: `false`)
   Round record  https://github.com/{name}/pull/7#issuecomment-7281155524
   ```

   with `error: checks failed twice: `false`` on stderr and `exit 1`. The head of `{pr2}` was unchanged, its thread had no reply, and the record comment showed round 1 `handed_to_person` with the workflow's review as `review_id`.

6. **A crashed round.** Change `"state":"handed_to_person"` to `"state":"started"` in the record comment (in the browser, or fetch its body with `gh api repos/{name}/issues/comments/{id} --jq .body`, edit it, and send it back with `gh api -X PATCH repos/{name}/issues/comments/{id} -F body=@{file}`). The summary line above the JSON keeps its old text, which does not matter. `respond {pr2}` gave, exit 1:

   ```
   error: round 1 of https://github.com/{name}/pull/7 is still recorded as started; it counts as crashed once it is older than 14400 seconds (crashed_round_age_seconds)
   ```

   With `crashed_round_age_seconds = 1` it printed `Findings      not read` and `Did           closed round 1: handed to a person (crashed)`, exit 0; the record's reason became `the run that started this round did not finish; its threads may be unanswered`. Set the key back to 14400.

7. **Requesting a review.** Needs Copilot code review on the operator's account, and rulesets on the scratch repository. Set `checks` back and add `request_review_from = "@copilot"`, leaving `request_review` absent.
   1. `respond {pr2} --dry-run`: the `Would do` list held `request a review from @copilot`. (The code review changed this wording from `requested` after the run; `test_would_do_review_line` covers it.)
   2. Create the ruleset (this works on the private repository):

      ```bash
      printf '%s' '{"name":"slice-102-walkthrough","target":"branch","enforcement":"active","conditions":{"ref_name":{"include":["refs/heads/main"],"exclude":[]}},"rules":[{"type":"copilot_code_review","parameters":{"review_on_push":true,"review_draft_pull_requests":false}}]}' |
        gh api -X POST repos/{name}/rulesets --input -
      gh api "repos/{name}/rules/branches/main?per_page=100"
      ```

      The rules response held `copilot_code_review` with `review_on_push` true; it is `tests/fixtures/github/rules-copilot-on.json`. The dry run's list then held `review not requested: a push already brings a review`.
   3. Delete the ruleset (`gh api -X DELETE repos/{name}/rulesets/{id}`; `gh api repos/{name}/rulesets` then gives `[]`) and run `respond {pr2}`. On this account GitHub drops the request, so round 2 pushes, replies and resolves, and then ends as a hand-off. The report ended, exit 1:

      ```
      Did
        wrote the round record: round 2, started
        committed f73c7e45bc5392463a78ad2c4da67bbdc8d534c8, and pushed to average-4 without force
        replied on 1 thread and resolved 1
        wrote the round record: handed to a person (writing the review request to @copilot on github.com/{name}#7: gh reported success, but GitHub recorded no review request)
      Round record  https://github.com/{name}/pull/7#issuecomment-7281155524
      ```

      with the same reason after `error:` on stderr. The head of `{pr2}` was that commit, `gh pr view {pr2} --json reviewRequests` gave an empty list, the timeline had no `review_requested` event, and `findings` showed rounds 1 and 2 as `handed_to_person`. Where Copilot code review is available, expect `requested a review from @copilot`, `finished` and exit 0 instead.

**Not verified:** a review request that GitHub does record. `gh` 2.102.0 sends `requestReviewsByLogin` with `botLogins: ["copilot-pull-request-reviewer[bot]"]` and receives success with no errors, yet no request appears; a search (`gh search prs --author=@me --reviewed-by='copilot-pull-request-reviewer[bot]'`) found nothing, so Copilot code review is probably not available on this account (not confirmed). The confirmed-request path is covered by tests through the replaying runner only. The PM accepted this (20261130).

A failed push is not in the walkthrough: it needs the branch to move between the read and the push. The tests do it with a local remote.

### Test Cases

- A first run with no state directory: the lock creates it, and the run goes on.
- A started round younger than the age: refused, the message gives the age, nothing written.
- A crashed round when the record is at the round limit: closed, not refused for the limit.
- A crashed round on a closed pull request: closed as handed to a person.
- A dry run on a crashed round: prints that it would close it, writes nothing.
- Nothing to answer and no review by an allowed reviewer: nothing written, exit 0.
- Nothing to answer and the answered review is the last round's: nothing written.
- Nothing to answer and a newer review: one `finished` round with no verdicts, naming the review.
- A pending review by an allowed reviewer, newer than a submitted one: the submitted one is the answered review.
- The reviews read fails on a run with nothing to answer: the error is raised, nothing is written.
- A finding's thread has more than 100 comments: one round handed to a person, naming the review; the worker is not started; exit 1.
- The checks fail twice: the hand-off round carries the answered review's `review_id` and `review_submitted_at`.
- Every verdict `rejected`, no change: no commit, no push, replies and resolves made, `finished`, no review requested.
- A verdict `needs_person`: that thread is replied on and left open, the round is `handed_to_person`, exit 0.
- The remote branch moved before the push: `PushFailedError`, the round handed to a person with git's first line, no reply posted, exit 1.
- The push times out after the remote accepted it: the branch's head is the commit, `head_after` is set, and the round goes on.
- The run is killed after the push and before the first reply: the record is `started` with `head_after` set.
- `create_comment` raises after the comment was made, then the hand-off is written: the pull request has one record comment.
- `update_comment` raises on the started write after the host applied it, then the hand-off is written: the record has one round with that number, handed to a person.
- The reply on the second of three threads fails: the first is replied on and resolved, the round is handed to a person naming the thread, exit 1.
- The hand-off write fails after the started record: the record stays started, both errors are reported, exit 1, and the next run is refused until the age passes.
- The hand-off write fails before the started record: nothing is on the host, both errors are reported.
- Removing the worktree fails after the round was written as `finished`: the record stays `finished`, the error is reported, exit 1.
- Removing the worktree fails after a hand-off was written inside the block: the record has one hand-off round, not two.
- Ctrl-C after the started record: the record stays started; a run after the age closes it.
- A second round: the same comment is updated; no second comment is created.
- The run lock held by another process: exit 1 before any host call.
- No `user.email` in git's global configuration: exit 1 before any host call.
- The rules read fails with `request_review` absent and the reviewer `@copilot`: a hand-off whose reason names the key; the worker is not started.
- A rules response holding a rule with no `parameters` beside the Copilot rule: read without error.
- `request_review` absent and a reviewer other than `@copilot`: the rules are not read, and the review is requested.
- A draft pull request under a rule with `review_on_push` true and `review_draft_pull_requests` false: the review is requested.
- The last round with `request_review` absent: the rules are not read.
- A base branch named with `/` and `#`: the rules path keeps the `/` and encodes the `#`.
- A head branch whose name holds a `"`: `read_branch_head` sends it as a variable and the query text is unchanged.
- `request_review = true` with no `request_review_from`: `ConfigError` at load.
- A worktree `.git` file that names a directory outside the clone's `worktrees` directory, read after `worktree add`: `WorkspaceError`.
- An untouched tracked file that `.gitignore` matches: not in the change.
- A failure whose message has several lines or is longer than `REASON_LIMIT`: the reason is its first line, cut.
- A git failure whose message names a path under the state directory: the recorded reason has `{state}` in its place and no home directory.

## Implementation Notes

### Development Approach

Suggested order:

1. Configuration keys (D1) and the tests that write a section.
2. The repository environment for git calls, the fresh index, `Change.tree` and the four attack tests (D4).
3. `run_lock` moved out of `open_worktree`; `read_review_state` split (D2).
4. `read_commit_identity`, `commit_change` and `push`, on local repositories (D5).
5. The host port's reads and writes, with fixtures; each write run once by hand on the scratch pull request (D6).
6. `RoundRecordWriter` (D7) and `check_round_can_start` (D3).
7. `decide_review_request` and the rules read (D9).
8. `run_round` and `write_round`, with the recording host (Data Flow, D8).
9. The report and the command (D10).
10. The verification walkthrough.

Effort: 3/5.

### Special Considerations

- **This is the first slice that writes where other people read.** Every walkthrough step that writes uses the scratch repository.
- **Reply text is the model's.** It is posted as the operator, unchanged.
