---
docType: slice-design
slice: judge-and-fix-dry
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies:
- 100
interfaces:
- 102
- 103
- 105
dateCreated: 20261124
dateUpdated: 20261127
status: complete
turns: 37
promptTokens: 2999138
cachedTokens: 2782634
cacheWriteTokens: 216458
completionTokens: 94490
durationSeconds: 874.1
costUsd: 7.800156
usageRounds: 3
pricedRounds: 3
usageByModel:
  claude-fable-5-2:
    rounds: 3
    costUsd: 7.800155599999999
    completionTokens: 94490
revision_number: 2
---

# Slice Design: judge-and-fix-dry

## Overview

This slice adds the second command:

```
review-agent respond <pull-request-url> --dry-run
```

It does steps 1 to 8 of the architecture's round. It refuses a pull request it may not act on, refreshes review-agent's own clone, creates a worktree at the pull request's head, runs the setup command, and runs the worker: a model, in a child process with no host credential in its environment, that judges every finding and edits files to fix the real ones. review-agent validates the worker's answer, confirms the worker made no commit, runs the own review and the checks, and prints the verdicts, the replies, the change and what steps 9 to 13 would do. It writes nothing to the host.

Strategic context: `user/architecture/100-arch.review-loop.md`. This slice builds subsystems 4 (workspace), 5 (worker) and 6 (checks and own review), and adds the configuration keys they read.

## Value

- **The person sees what the model would do before it can do anything.** A dry run on a real pull request shows each verdict, each reply and the whole change, with nothing pushed and no thread touched.
- **Running the model is proven by itself,** the second of the slice plan's three proofs (read the host, run the model, write to the host).
- **Slice 102 gets a prepared round.** It adds the writes around `prepare_round`; it does not change how a round is prepared.

## Technical Scope

**Included:**

- The `respond` command with `--dry-run`. Without `--dry-run` it is an error saying that writing the round is not built yet.
- The refusals of steps 2 and 3 (D2).
- The workspace: the state directory, the run lock, the bare clone and its refresh, the worktree and its removal.
- The credential-free environment, used for everything that runs in the worktree.
- The worker: the prompt, the child process, the Squadron call, the answer format, its reading and validation, one retry, and the check that nothing in the clone changed.
- The setup command, the own review and the checks, with one pass back to the worker each.
- Configuration keys: `round_limit`, `setup`, `checks`, `own_review`, `command_timeout_seconds`, and the `worker` table.
- `CommandRunner`: a working directory, text on stdin, and killing the child's process group when the command ends.

**Excluded:**

- Every write to the host, the commit and the push (slice 102).
- Closing a crashed round, and writing the record when there is nothing to answer. Both are writes; the slice plan's entry for 102 names them. A started record is refused here whatever its age.
- Requesting a review and its configuration key (slice 102). The dry run's "would do" list has no line for step 12 until then.
- Pull requests from forks. They are refused (D2).
- Provider types other than `sdk`. A profile of another type is refused with an error naming the type (D7). Deferred until a person needs one: issue not filed (the repository has no GitHub remote).
- Passing other environment variables to the worker and the commands, such as a model key or a secret a test needs. The isolated environment is a fixed list (D4). Decided by the Project Manager (20261124): when a real repository needs one, it is added as a per-repository list of variable names in configuration, and nothing is inherited by default. Deferred until then: issue not filed.
- The second OS user for the worker (slice 105).

## Dependencies

### Prerequisites

- Slice 100, complete.
- On the machine: `git` 2.32 or later (the first version that reads `GIT_CONFIG_GLOBAL`; D4 depends on it), `gh` signed in to the host, the Claude Code program (the `sdk` provider runs the copy bundled with `claude-agent-sdk`; no `claude` on `PATH` is needed), and the Claude Code sign-in under `HOME`.
- For Squadron as the own review: the `sq` program on `PATH`. It is `squadron-ai`'s console script, so `uv run review-agent` has it; a `review-agent` installed with `uv tool install` does not, and needs `sq` installed separately. `sq review code` takes `--cwd`, `--profile` and `--model`, and the `own_review` line passes all three (D9).
- New package: `squadron-ai`, pinned to the newest release at implementation (D7). It is on PyPI, and on 20261124 `uv pip compile` resolved 0.24.38 together with `pydantic==2.14.4` and `typer==0.29.2`.

### Interfaces Required

`user/notes/100-squadron-interfaces.review-agent.md` records what Squadron and `gh` offer, read at Squadron 0.24.37. The facts below are the ones this design's code depends on, checked on 20261124 with `git` 2.50.1 and `gh` 2.102.0.

- **Pull-request fields.** `pullRequest { isCrossRepository headRepository { viewerPermission } }` exists. For `cli/cli#15081` it gave `false` and `READ`.
- **Fetching with `gh` as the only credential helper.** `git -c credential.helper= -c 'credential.helper=!gh auth git-credential' ls-remote https://github.com/cli/cli.git refs/pull/15081/head` returned the head that GraphQL reports. This was a public repository, so it shows the form is accepted, not that the credential is used. A private repository is the first walkthrough step that proves it.
- **Removing git's credential helpers.** With `GIT_CONFIG_NOSYSTEM=1`, `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_COUNT=1`, `GIT_CONFIG_KEY_0=credential.helper` and `GIT_CONFIG_VALUE_0=` (empty), `git config --get-all credential.helper` printed one empty value and nothing else, on a machine whose system configuration sets `osxkeychain`.
- **Squadron.** D7 and D9 name the Squadron files their rules were read from. Squadron is not installed in this repository until this slice adds it, so each is read again at the pinned version before code is written against it.

## Architecture

### Component Structure

New and changed modules under `src/review_agent/`. Each new row with a trailing `/` is a package with one class per file and its functions in their own files, as slice 100 does; the row lists what the package holds.

| Module | Responsibility |
|---|---|
| `cli.py` (changed) | The `respond` command: builds `GitHubHost`, `Workspace` and `ProcessWorker`, calls `run_dry_round`, prints the report, raises the failure when there is one. |
| `config/` (changed) | The new keys and `WorkerConfig` (D1). |
| `process/` (changed) | `cwd` and `stdin_text` on `CommandRunner.run`; the group kill (D10). |
| `target.py` (changed) | An owner or repository of `.` or `..` is a `TargetError`, so no path under the state directory is built from one. |
| `host/` (changed) | `PullRequest.is_cross_repository` and `PullRequest.viewer_permission`; `RepositoryPermission` in `host/port/`; `HeadRepositoryNode` in `host/github_responses/` (D2). |
| `review_state.py` (changed) | `read_review_state` takes `before_findings` (D2). |
| `workspace/` | `state_dir()`; `Workspace` (the lock, the bare clone, its refresh, and `open_worktree`); `Worktree`; `Change`; `CloneSnapshot`; `build_isolated_env` (D4). |
| `worker/` | `Worker` (protocol); `ProcessWorker`; `WorkerRequest` and `WorkerResponse` (Pydantic, passed between parent and child); `WorkerAnswer`, `FindingAnswer`, `AnswerReading`, `read_answer`, `validate_answer` (D6); `prompt.py` (the four prompt texts and `FEEDBACK_OUTPUT_LIMIT`). |
| `worker/child.py` | The child's entry point. **The only module that imports Squadron** (D7). The package's `__init__.py` does not import it, so importing `review_agent.worker` loads neither Squadron nor Typer. |
| `round/` | `check_round_can_start` (D2); `CommandOutcome` and the functions that run the setup command, the own review and the checks; `prepare_round` and `PreparedRound`; `run_dry_round` and `DryRound`. |
| `respond_report.py` | Turns a `DryRound` into the printed text. No I/O. |

New errors in `errors.py`, all `ReviewAgentError`s: `RoundRefusedError`, `WorkspaceError`, `SetupFailedError`, `WorkerError`, `OwnReviewError`, `ChecksFailedError`, `CommandDirectoryError`.

**One runner, two environments.**

- `Workspace(runner, state_dir, clone_url_for, parent_env)` is the one holder of the `CommandRunner` and of the parent's environment. `cli.py` builds it from the runner in the Typer context, as it builds `GitHubHost`.
- `open_worktree(pull_request)` empties `isolation/gh`, builds the isolated environment (D4), and yields a `Worktree` that holds the runner and that environment.
- `Worktree.run(argv, *, timeout, stdin_text=None)` runs a command in the worktree with the isolated environment. The setup command, the own review, the checks and the worker child are all run through it. `ProcessWorker`, `prepare_round` and `run_dry_round` therefore take no runner and no environment.

**The seam for tests.** `run_dry_round` takes the host, the workspace and the worker. Its tests pass a `Workspace` whose `clone_url_for` gives a local repository, and a scripted `Worker`. Tests through Typer cover the paths that end before the workspace is opened, with the replaying runner, which fails on any `git` or child call.

### Data Flow

`run_dry_round(url, config_path, host, workspace, worker)` returns a `DryRound`. `respond <url> --dry-run` calls it, prints the report, and raises `prepared.failure` when there is one.

1. `read_review_state(url, config_path, host, before_findings=check_round_can_start)`. An unconfigured repository is refused before any host call. The refusals of D2 run after the pull request and its round record are read and before the review threads are read. A refusal is a `RoundRefusedError`: exit 1, nothing else done.
2. `unanswered_findings(state.selection)`. None: return a `DryRound` with no prepared round. The report says `Findings  nothing to answer` and `Would do  write the round record: finished, nothing to do`, and the exit code is 0. No clone is touched and no model runs.
3. `workspace.open_worktree(pull_request)`: take the lock, create or refresh the clone, fetch the head, confirm it is the head the host reported, add the worktree (D3).
4. Run the setup command in the worktree, when configured. A non-zero exit, or an outcome with no exit code (D11), is a `SetupFailedError`.
5. `prepare_round(findings, repository, worktree, worker)`:
   1. Call the worker with the first prompt. Read the answer (D6). When it is not valid, call the worker once more with the retry prompt, which carries the invalid message and the reasons. Still not valid: `WorkerError`.
   2. When the worktree changed and an own review is configured: make the snapshot commit, run the own review (D9), and call the worker with its output and the current answer. A valid new answer replaces the current one. An invalid one is dropped and noted; there is no retry here.
   3. Run every check, whether or not the worktree changed. When any failed, call the worker with every failed check's output and the current answer, take a valid new answer as in step 2, and run every check again. A failure on the second run is a `ChecksFailedError` naming the checks.
   4. Validate the answer in use against the worktree as it now is (D6). Not valid: `WorkerError`.
   5. Read the change.

   The first failure ends `prepare_round`; later steps are not run (D11).
6. Leaving `open_worktree` compares the clone snapshot, removes the worktree and releases the lock, on success, on failure and on Ctrl-C (D3, D8).

**After every worker call and every command** (setup, own review, each check), the clone snapshot is compared (D8). The comparison is the first thing done when the call returns, before the worktree is read: `tree_id()` runs `git add`, which would run a filter that a changed clone configuration names. **After every command,** the worktree's tree must also be the tree it was before that command (the baseline is taken just before each command): a setup command, own review or check that changes tracked or unignored files is a failed outcome whose `problem` names the command and the files, and it ends the run with that step's error (`SetupFailedError`, `OwnReviewError`, `ChecksFailedError`; for a check, after the one retry that every failed check gets). It is recorded and not raised, so the report has a line for the command. A change to the clone snapshot is different: it is raised at once and no later step runs, because the next `git add` would run a filter the changed configuration names. The command that caused it has no outcome.

The worker is called at most four times in a round: answer, retry, after the own review, after failed checks. Each call is a new child process with a prompt that stands alone (D5).

### State Management

- **On disk,** under the state directory (`$XDG_STATE_HOME/review-agent` when that variable is an absolute path, otherwise `~/.local/state/review-agent`):
  - `lock`: the file the run lock is held on (D3).
  - `clones/{host}/{owner}/{repository}.git`: the bare clone. Kept between runs, and deleted and remade when D8 says so.
  - `clones/{host}/{owner}/{repository}.in-use`: the marker of D8. Exists from before the clone is made or refreshed until the run ends.
  - `worktrees/{host}/{owner}/{repository}/{number}`: the worktree. Exists only during a run.
  - `isolation/gh`: the worker's `gh` configuration directory, emptied at the start of every run (D4).
- **In the program:** `DryRound`, built once and printed. Nothing is written to the host.

## Technical Decisions

### D1 — Configuration keys
Status: decided
- The repository's section becomes:

  ```toml
  [repositories."github.com/owner/name"]
  reviewers = ["copilot-pull-request-reviewer"]
  round_limit = 2
  setup = ["uv", "sync"]
  checks = [["uv", "run", "pytest"], ["uv", "run", "ruff", "check"]]
  own_review = ["sq", "review", "code", "--cwd", "{worktree}", "--diff", "{head}..{change}", "--no-save", "--profile", "sdk", "--model", "claude-sonnet-5-5"]
  command_timeout_seconds = 1800

  [repositories."github.com/owner/name".worker]
  profile = "sdk"
  model = "claude-sonnet-5-5"
  timeout_seconds = 3600
  ```

  The commands and the two model values are this example's. `worker.model` is a model id the `claude` program accepts; the `--model` value is whatever `sq review code --model` accepts on that machine.
- **A command is a list of arguments,** never a shell string. Nothing is passed through a shell. A person who needs a pipeline names a script.
- **Required:** `round_limit` (1 or more), `checks` (one or more commands, each non-empty), `command_timeout_seconds` (applies to the setup command, each check and the own review), and all three `worker` keys. There are no defaults; a missing key is an error naming it, as in slice 100.
- **Optional:** `setup` and `own_review`. Absence means the repository has no such step, and the report says so (`none configured`). A repository with no checks is not allowed: nothing would stand between the model's edit and the push that slice 102 adds.
- **Placeholders.** `{worktree}`, `{head}` and `{change}` are replaced in `own_review` arguments only (D9). Any other `{name}` in `own_review` is a `ConfigError` at load.
- **`worker.model`** is passed to the provider as written. Squadron's model aliases are not resolved.
- **All of this is validated when the file is loaded, so `findings` also requires the new keys.** This reverses slice 100's D3 for `findings`, which said a person should not write values nothing reads: a configuration written for slice 100 stops loading until the keys are added, and the error names each missing one. The reason is that a section is permission to act on a repository, and from this slice on acting needs these values. One validation at load keeps one model of a section; checking `respond`'s keys at the call would need a second.
- **Slice 100's tests that write a section gain the new keys:** `tests/test_config.py` (`VALID`), `tests/test_cli.py` (`CONFIG`), `tests/test_review_state.py` (`CONFIG`) and `tests/test_findings_report.py` (`RepositoryConfig(...)`). `tests/test_imports.py` adds the new packages to `MODULES`.
- Rejected: fixed timeouts as constants. A test suite's length belongs to the repository.

### D2 — Refusals
Status: decided
- `check_round_can_start(repository, operator, pull_request, round_record)` raises `RoundRefusedError` for the first of these that holds, each with a message that names the cause:
  1. The pull request's state is not `OPEN`.
  2. The pull request's author is not the operator. The architecture's instance handles its own person's pull requests only.
  3. `is_cross_repository` is true.
  4. `viewer_permission` is not `ADMIN`, `MAINTAIN` or `WRITE`. A missing permission refuses.
  5. The round-record lookup holds an error (slice 100's D6).
  6. The last round's state is `started`.
  7. The number of rounds in the record is `round_limit` or more.
- No round record is zero rounds, and so is a record whose `rounds` is empty: refusals 6 and 7 do not hold.
- Refusal 2 compares logins with slice 100's `login_in`, the one rule for logins (case ignored). A pull request with no author (a deleted account) is refused.
- **When it runs.** `read_review_state` gains `before_findings`, a function with that signature, or none, which is its default. It is called after the comments are read and the round record is looked up, and before the review threads are read. `findings` passes none.
- **Forks are refused.** The clone is of the configured repository and the push in slice 102 goes to a branch in it. Supporting forks is left until a real pull request needs it, and would be its own slice with its own trust rules. Decided by the Project Manager (20261124); architecture step 2 now says the same.
- **Repository permission is the test for "can push".** A branch rule can still reject the push; slice 102 handles a rejected push as a hand-off.
- **Reading the two fields.** Slice 100's pull-request query gains `isCrossRepository headRepository { viewerPermission }`, both inside the pull-request node. `PullRequestNode` gains `isCrossRepository` and `headRepository` (`HeadRepositoryNode | None`, whose `viewerPermission` is `RepositoryPermission | None`). `to_pull_request` maps them to `is_cross_repository` and `viewer_permission` (none when the head repository or its permission is null). Neither new field of `PullRequest` has a default.
- **Slice 100's tests change with this:** `tests/fixtures/github/pull-request.json` is recorded again with the new query, and every test that builds a `PullRequest` (`tests/test_findings_report.py` builds one positionally) passes the two new fields.

### D3 — Workspace: a lock, a bare clone and one worktree per pull request
Status: decided
- **Directories.** `open_worktree` first creates the state directory, with its parents. The `clones/…`, `worktrees/…` and `isolation/` directories are created with their parents when first needed.
- **Lock.** `open_worktree` then takes an exclusive, non-blocking `flock` on the state directory's `lock` file and holds it until the block ends. When another run holds it: `WorkspaceError` saying a run is in progress. This is the architecture's "rounds run one at a time" for one instance; the operating system releases the lock when a process dies.
- **git version.** `open_worktree` runs `git --version` once and raises a `WorkspaceError` when it is older than 2.32.
- **Clone.** When the clone does not exist: `git clone --bare https://{host}/{owner}/{repository}.git` into a temporary directory beside the clone path, renamed into place when the clone has finished. A temporary directory left by a killed clone is removed before the next one starts.
- **Refresh.** `git fetch origin +refs/pull/{number}/head:refs/review-agent/pull/{number}`. A failed fetch is a `WorkspaceError` naming the clone's path and saying it can be deleted. The fetched commit must equal `pull_request.head_sha`. When it does not, the pull request moved between the read and the fetch: `WorkspaceError` asking to run again.
- **Which environment each git call gets.** `clone` and `fetch` are the only calls that need the host. They run with the parent's environment and `-c credential.helper= -c credential.helper=!gh auth git-credential`, on the command line only, never written to the clone. Every other git call review-agent makes, in the clone or the worktree, runs with the isolated environment (D4).
- **No hooks.** Every git call review-agent makes also passes `-c core.hooksPath={the null device} -c core.fsmonitor=false`.
- **Worktree.** `git worktree prune`, then `git worktree add --detach {worktree path} {head sha}`. No branch is created in the clone.
- **Leftover.** A directory already at the worktree path is from a run that did not finish. `git worktree remove --force` is run on it and its exit code is ignored (the path may not be registered); then the directory is removed if it remains.
- **Removal.** `open_worktree` removes the worktree when the block ends, whatever ended it. D8 gives the order: compare the snapshot, delete the clone if needed, delete the worktree directory, remove the marker.
- **Failures.** Inside `workspace/`, each of these becomes a `WorkspaceError`, logged with `logger.exception` where an exception is caught: a git call that exits non-zero (with the arguments and git's stderr), except the leftover removal named above; the runner's `CommandStartError`, `CommandTimedOutError`, `CommandOutputError` and `CommandDirectoryError` from a git call (the worker has a shell and can delete the worktree, and the clone can be gone, so a call's directory may no longer exist); and an `OSError` from creating, renaming, removing or reading anything under the state directory (naming the path). When removal at the end of the block fails while the block is already raising, the removal failure is logged and the block's error is the one raised.
- **Working directory of each git call.** `git clone` runs in the clone's parent directory (created first). Every other call on the clone runs in the clone. Every `Worktree` method runs in the worktree. A directory that has vanished is the `CommandDirectoryError` of the Failures bullet.
- **Timeouts.** `GIT_NETWORK_TIMEOUT_SECONDS = 600` and `GIT_LOCAL_TIMEOUT_SECONDS = 60`, two constants in the workspace package, as slice 100 does for `gh`.
- Rejected: Squadron's `ScratchWorktree` (the architecture review removed Squadron from the workspace), a clone with a checked-out branch, and a partial clone.

### D4 — One isolated environment for everything run in the worktree
Status: decided
- After the worker's first call the worktree holds code the model wrote, and the checks run it. So the setup command, the worker, the own review, the checks and review-agent's own local git calls all get the same environment. It is built from nothing; nothing is inherited.
- `build_isolated_env(parent_env, gh_config_dir)` returns exactly:
  - copied from the parent when set: `PATH`, `HOME`, `USER`, `LANG`, `LC_ALL`, `TMPDIR`, and the network names `HTTP_PROXY`, `HTTPS_PROXY`, `NO_PROXY`, their lower-case forms, `SSL_CERT_FILE` and `SSL_CERT_DIR`;
  - `GH_CONFIG_DIR` = the `isolation/gh` directory, and slice 100's `GH_ENV_OVERRIDES` (`GH_PROMPT_DISABLED`, `GH_NO_UPDATE_NOTIFIER`, `NO_COLOR`). That constant moves to a module both `host/github.py` and the workspace import, so the two `gh` environments are built from one definition. The commands therefore run with `NO_COLOR=1`, which suits output that is given to a model;
  - `GIT_CONFIG_NOSYSTEM=1`, `GIT_CONFIG_GLOBAL` = the null device, `GIT_CONFIG_COUNT=1`, `GIT_CONFIG_KEY_0=credential.helper`, `GIT_CONFIG_VALUE_0=` (empty), `GIT_TERMINAL_PROMPT=0`.
- The list is fixed. No configuration key adds to it, so nothing a person writes can put a token in it or replace one of its values.
- `isolation/gh` belongs to review-agent. `open_worktree` removes it and creates it empty at the start of every run.
- `HOME` is the person's own, because the model sign-ins live there. The architecture's Authority section states what that leaves reachable before slice 105 puts the worker in a second OS user. Slice 101 is a build and debugging path, not unattended use.
- Rejected: copying the parent's environment and removing names. A list of what to remove is wrong the day a new token variable appears.

### D5 — Each worker call stands alone
Status: decided
- A worker call is one child process: prompt in, final message out. No session is kept between calls. What carries over is the worktree, which holds the edits so far.
- Every prompt therefore contains the findings in full. The later prompts add: the previous answer; for the retry, why it was not valid; after the own review, the review's output; after failed checks, each failed check's command and output.
- **Every prompt after the first says** that the worktree already holds the edits made so far for these findings, and that the worker must look at the current state (`git diff`) before changing anything, and must not apply a fix a second time.
- **What the worker is given.** Per finding: the thread id, the path, the line when there is one, whether the thread is outdated, and its trusted comments only (author and body). The pull request's title and description are not given.
- **Command output given to the worker is cut to its last `FEEDBACK_OUTPUT_LIMIT` characters,** one constant in `worker/prompt.py` set to 20,000, with a line saying it was cut.
- **The prompt names no example value** for a thread id, a verdict's reply or a path. It lists the real thread ids and says the answer must use exactly those.
- Rejected: resuming a session. A round's four calls do not need it.

### D6 — The worker's answer
Status: decided
- The final message must contain one JSON document:

  ```json
  {"findings": {"{thread id}": {"verdict": "fixed", "reply": "{text to post on the thread}"}}}
  ```

  `verdict` is one of slice 100's `Verdict` values: `fixed`, `rejected`, `needs_person`.
- **Reading** (`read_answer(message, findings, changed)`) returns an `AnswerReading`: the `WorkerAnswer` or none, and the reasons it is not valid. It raises nothing. An answer is valid when there are no reasons.
  - **Finding the document,** leniently: the fenced code blocks in the message are tried from the last to the first, whatever their info strings, and the first whose text parses as JSON and validates with Pydantic is the document. When none does, the text from the first `{` to the last `}` is tried the same way. Unknown keys are ignored. When nothing validates, the reason carries the parser's or validator's message for the last candidate.
  - **Then `validate_answer(answer, findings, changed)`,** whose reasons are:
    - a finding with no entry, or an entry for a thread id that is not a finding in this round;
    - a reply that is empty or only whitespace;
    - a `fixed` verdict when the worktree did not change;
    - a changed worktree with no `fixed` verdict.
- The last two tie the answer to the change, so a reply cannot claim a fix that is not there, and no change is pushed that no reply accounts for.
- The reasons go to the worker in the retry prompt, and to the person in the `WorkerError` when the retry is not valid either.
- **What is retried.** Only an answer that is not valid. A worker call that fails (D7) is a `WorkerError` at once and is never retried.
- `WorkerAnswer` is the validated form of the whole document: a Pydantic model with one field, `findings`, a mapping from thread id to `FindingAnswer(verdict, reply)`. The wrapper is part of the model, so the `findings` key is never read as a thread id.

### D7 — The worker process and Squadron
Status: decided
- **Parent.** `ProcessWorker.call(prompt, worktree, config)` runs `[sys.executable, "-I", "-m", "review_agent.worker.child"]` through `worktree.run`, with `worker.timeout_seconds` and a `WorkerRequest` as JSON on stdin: `profile`, `model`, `prompt`. `-I` keeps the worktree off the child's import path.
- **The child ends when its parent does.** A thread in the child compares `os.getppid()` with its value at start once a second. When it differs, the parent is gone, and the child kills its own process group. A parent killed outright therefore does not leave a model editing a worktree that the next run removes.
- **Child.** It reads the request from `sys.stdin.buffer` and decodes it as UTF-8 (`-I` makes Python ignore the variables that would set the encoding). It runs the agent in its working directory to its end with `asyncio.run`, and writes a `WorkerResponse` (`final_message`) as UTF-8 JSON to stdout. Before it imports Squadron it points file descriptor 1 at stderr and keeps the original for that one write. So `child.py` has no Squadron import at module top level (`python -m` would run it before the redirect): every one is inside a function, or under `TYPE_CHECKING` for annotations.
- **Failure.** `Worker.call` raises `WorkerError` and nothing else. A non-zero exit, or stdout that is not a `WorkerResponse`, is a `WorkerError` carrying the end of the child's stderr. `ProcessWorker` catches the runner's `CommandStartError`, `CommandTimedOutError`, `CommandOutputError` and `CommandDirectoryError`, logs each with `logger.exception`, and raises a `WorkerError` from it. The child is a process boundary: it catches any exception from the Squadron call, logs it with `logger.exception`, and exits 1.
- **The agent** is created by the sequence in `composer.py`, with these `AgentConfig` values:
  - `model`: the request's model. `cwd`: the worktree.
  - `use_default_system_prompt=True`, with the worker's instructions as `instructions`. `setting_sources=[]`.
  - `permission_mode="bypassPermissions"`.
  - `credentials`: `profile_credentials(profile)` plus `"hooks": []` and `"mode": "client"`, as the composer sets them.
  - `name` (a constant), `agent_type` and `provider` (both the profile's provider), which `AgentConfig` requires, and the profile's `base_url`. The provider is loaded with `ensure_provider_loaded` before `get_provider`, and `create_agent` is awaited.
  - `allowed_tools`: the result of `resolve_effective_tools(tools, model_allows_tools=True, suppressed=False)`, where `tools` comes from one mapping keyed by the profile's provider type. The mapping has one entry, `sdk`: `read_file`, `list_files`, `grep`, `write_file`, `edit_file`, `bash`. A reason that is not none, or an empty list, is an error: a worker with no tools could only reject.
- A provider type with no entry is an error saying that provider type is not supported yet (Technical Scope, Excluded). Only the child may read Squadron's profiles, so this is found at the first worker call, after the clone and the setup command.
- **The seam for tests.** `load_provider(profile_name)` is the one function in the child that calls Squadron's profile and provider lookups (`src/squadron/providers/`), and `run_agent(request, worktree, load_provider)` does the rest. Tests pass a `load_provider` that returns a stub. The tool rule was read from `src/squadron/tools/effective.py` and `src/squadron/providers/sdk/tool_names.py`, and the sequence from `src/squadron/pr/composer.py`.
- **The stream.** The child reads `agent.handle_message(...)` to its end and calls `agent.shutdown()` in a `finally`, as the composer does. The final message is the last prose message whose content is not blank. Prose is every message whose `sdk_type` is not `result`, `tool_use`, `tool_result` or `rate_limit_event`.
- **Only `worker/child.py` imports Squadron.** A test reads every source file and asserts it.
- `squadron-ai` is pinned with `==` to the newest release when the slice is implemented. The facts in this design were read from 0.24.38; the worker task checks them against the pinned version.

### D8 — The clone snapshot
Status: decided
- The `CloneSnapshot` is: the worktree's `HEAD` (`git rev-parse HEAD`), whether `HEAD` is detached, every ref in the clone (`git for-each-ref`), the bytes of the clone's `config` file, and the names and contents of the files in the clone's `hooks`, `info` and `objects/info` directories. A directory that does not exist is an empty listing. The files are compared before the git parts are read. The object store and the worktree's own administrative directory are not compared; the latter is removed with the worktree.
- **Per step.** It is taken before each worker call and before each command (setup, own review, each check), and compared after it. Any difference is a failure naming what changed: a `WorkerError` after a worker call, and after a command the error of that step.
- **Per run.** `open_worktree` writes the `.in-use` marker first, before it clones or fetches, so a run killed during a clone or a fetch is remade by the next run (a killed fetch can leave a lock file in the clone that only a deletion clears). It takes the snapshot after the refresh, and then yields. When the block ends, however it ended, it compares the snapshot, leaving out the worktree's `HEAD`, which goes away with the worktree (so slice 102's own commit on the detached head is not a difference). Any difference at all, a ref included, or a snapshot that cannot be read (the worker may have broken `config` or a ref): the clone is deleted and the difference is logged at `ERROR`. Nothing is raised for it; the per-step comparison is what fails a run. Then the worktree directory is deleted by a plain directory removal with no git call, so a deleted or altered clone cannot make it fail (the next run's `git worktree prune` drops the registration). The marker is removed last, after any deletion of the clone has finished; when that deletion failed, the marker stays. When the run fails before the snapshot is taken (the clone, the fetch, a head that does not match, or `git worktree add`), there is nothing to compare: the worktree directory (if any) and the marker are removed and the lock is released. Each of these end steps is attempted even when an earlier one failed; the marker stays only when deleting the clone failed. A run that fails before it has written its marker (a lock another run holds, for one) releases only what it took.
- **A marker found at the start of a run** means the last run was killed before it could compare. The clone is deleted and made again before anything is fetched. So a `fetch`, which has the parent's environment, never reads a clone a worker may have written to.
- review-agent's own snapshot commit (D9) creates no ref and changes none of these files.

### D9 — The own review sees the change through a snapshot commit
Status: decided
- A review tool compares commits, and Squadron's cannot see an uncommitted change (`normalize_diff_spec` in `src/squadron/review/git_utils.py`). So before the own review, review-agent runs `git add --all`, `git write-tree` and `git commit-tree {tree} -p {head}`. The result is a commit no ref points to. `HEAD` does not move and nothing is on a branch. The architecture says the own review runs "before anything is committed"; this design reads that as no commit on the pull request's branch.
- `commit-tree` runs with the isolated environment plus `GIT_AUTHOR_NAME`, `GIT_AUTHOR_EMAIL`, `GIT_COMMITTER_NAME` and `GIT_COMMITTER_EMAIL` set to `review-agent` and `review-agent@localhost`, constants in the workspace package.
- In the `own_review` arguments, `{worktree}` becomes the worktree's path, `{head}` the pull request's head and `{change}` the snapshot commit.
- The command runs through `worktree.run`, so its working directory is the worktree. A tool that takes its directory from its own configuration, as `sq` does (`src/squadron/cli/commands/cwd_resolution.py`), must also be given `{worktree}`; D1's line passes `--cwd {worktree}`.
- Its stdout and stderr, cut as D5 says, go to the worker once.
- **Exit code.** Exit code 0 or 2 means the review ran, and its output goes to the worker; the report prints the code. This is `sq review code`'s convention (`_exit_on` in `src/squadron/cli/commands/review.py`): 2 is a failing verdict, which is exactly the output the worker should see, and 1 is an error. Any other exit code, or no exit code (D11), is an `OwnReviewError`. The two codes are one constant. A person's own review tool must follow the convention or be wrapped in a script that does.
- The own review does not run when the worktree did not change.

### D10 — `CommandRunner` gains a working directory, stdin and a group kill
Status: decided
- `run(argv, *, timeout, env=None, cwd=None, stdin_text=None)`. `stdin_text` reaches the child as UTF-8 through an unnamed temporary file used as its stdin; without it stdin stays empty. A pipe is not used, because the sliced wait below would have to resume writing it: on Python 3.12 a repeated `communicate` raises `ValueError` when given `input` again, and stops writing when it is not.
- A `cwd` that is not a directory is a `CommandDirectoryError` naming it, checked before the child is started.
- **The child's process group is killed when the command ends, however it ended:** a normal exit, the timeout, or any exception during the wait, `KeyboardInterrupt` included, which is raised again afterwards. A group whose processes have all ended is expected and ignored: Linux reports it as `ProcessLookupError`, macOS as `PermissionError` while the ended members are zombies. The group's members run as the same user, so neither error can come from a live member refusing the signal. A process that left the group (started with `setsid`, for example) is not reached.
- **The child already leads its group.** The existing `start_new_session=True` makes it a session and group leader; `process_group=0` is not added, because `setsid` then `setpgid` fails with EPERM.
- **A normal exit is noticed by polling, not by the pipes closing.** The wait calls `communicate(timeout=...)` in short slices (repeating it after `TimeoutExpired` loses no output). When a slice expires and the direct child has exited, the group is killed and the rest of the output is collected under `REAP_TIMEOUT_SECONDS`. When that expires too, because a process that left the group holds the pipes, the streams are closed and the command is a `CommandTimedOutError`. One `communicate` call would return only when both pipes close, which a background process holding them prevents until the timeout.
- **The reap is bounded.** `_kill_and_reap`'s last `child.wait()` gets `REAP_TIMEOUT_SECONDS`; on expiry it logs and returns. This closes the slice 100 code review's two notes on this function.
- **Ctrl-C at the command.** No report is printed. The worktree is removed and the snapshot compared on the way out (D3, D8), and Typer ends the command with exit code 130 and no message (Typer 0.29.2 turns `KeyboardInterrupt` into `Exit(130)` before Click's `Aborted!` handler sees it; corrected during implementation).
- **`tests/support/replaying_runner.py` changes with this:** `run` takes `cwd` and `stdin_text`, `RecordedCall` records them, and `ExpectedCall.error` also accepts `CommandOutputError` and `CommandDirectoryError`.

### D11 — A failure after the worker starts is carried, not thrown away
Status: decided
- **`CommandOutcome`** is what running the setup command, the own review or a check gives: the arguments, `exit_code` (`int | None`), `problem` (`str | None`), the output's end, and which run it was. The functions in `round/` that run these commands catch the runner's `CommandStartError`, `CommandTimedOutError`, `CommandOutputError` and `CommandDirectoryError`, log each with `logger.exception`, and record the message as `problem`, with no exit code. They are recorded and not raised again because the outcome carries the failure to the report and to `failure`; a comment at the handler says so. Such an outcome counts as failed, and the report prints the problem where the exit code would be.
- **`prepare_round` returns a `PreparedRound`** in every case: the answer in use (or none), whether the worktree changed, the change (or none), every command outcome, the worker calls in order, each with its reason (answer, retry, after own review, after failed checks; their number is the count of worker calls), the notes, and `failure` (`WorkerError | OwnReviewError | ChecksFailedError | WorkspaceError | None`). It catches those four where a step raises them and ends there; every error a step can raise is one of them (D3, D7, and the outcomes above). Steps after the failure are not run, the checks included.
- `respond` prints the report, then raises the failure. This is the pattern of slice 100's round-record lookup. Slice 102 reads `failure` to write the hand-off and its reason.
- Refusals, workspace errors before the worker's first call, and setup errors are raised directly.
- **Progress.** Each step logs one line at `INFO` when it starts and when it ends (`worker: call 1`, `check: uv run pytest: failed (exit 1)`). `respond`, which runs after the callback has set up logging, sets both the `review_agent` logger's level and its handler's level to `INFO`, so the lines reach stderr through slice 100's one-line formatter.

## Implementation Details

### API Contracts

```python
class Worker(Protocol):
    def call(self, prompt: str, worktree: Worktree, config: WorkerConfig) -> str: ...
    # the final message; raises WorkerError only

def check_round_can_start(
    repository: RepositoryConfig,
    operator: Operator,
    pull_request: PullRequest,
    round_record: RoundRecordLookup,
) -> None: ...   # raises RoundRefusedError

class Workspace:
    def __init__(
        self,
        runner: CommandRunner,
        state_dir: Path,
        clone_url_for: Callable[[PullRequestRef], str],
        parent_env: Mapping[str, str],
    ) -> None: ...
    def open_worktree(
        self, pull_request: PullRequest
    ) -> AbstractContextManager[Worktree]: ...

def build_isolated_env(
    parent_env: Mapping[str, str], gh_config_dir: Path
) -> dict[str, str]: ...

# worker/child.py
@dataclass(frozen=True)
class LoadedProvider:   # here, because only child.py names Squadron types
    profile: ProviderProfile
    provider: AgentProvider

def load_provider(profile_name: str) -> LoadedProvider: ...   # the Squadron lookups
async def run_agent(
    request: WorkerRequest,
    worktree: Path,
    load_provider: Callable[[str], LoadedProvider],
) -> str: ...   # the final message

def read_answer(
    message: str, findings: Sequence[Finding], changed: bool
) -> AnswerReading: ...
def validate_answer(
    answer: WorkerAnswer, findings: Sequence[Finding], changed: bool
) -> list[str]: ...

def prepare_round(
    findings: Sequence[Finding],
    repository: RepositoryConfig,
    worktree: Worktree,
    worker: Worker,
) -> PreparedRound: ...

def run_dry_round(
    url: str, config_path: Path, host: HostPort, workspace: Workspace, worker: Worker
) -> DryRound: ...
```

- `Worktree`: `path`, `head_sha`, and:
  - `run(argv, *, timeout, stdin_text=None) -> CommandResult`: a command in the worktree with the isolated environment; raises the runner's errors.
  - `tree_id()`: `git add --all`, then `git write-tree`. The worktree changed when it differs from the head's tree.
  - `read_change() -> Change` (`stat`, `diff`): `git diff --cached {head}`, with and without `--stat`, because `tree_id()` has staged everything.
  - `snapshot_commit() -> str`, `clone_snapshot() -> CloneSnapshot`.

  The git methods raise `WorkspaceError` only (D3).
- `DryRound`: `state` (`ReviewState`), `findings` (the unanswered ones), `setup` (the setup command's `CommandOutcome`, or none when none is configured or nothing was run), `prepared` (`PreparedRound | None`; none when there was nothing to answer).

**Command output** (stdout; layout may be adjusted during implementation, content may not):

```
Pull request  {url}  (open)
Head          {branch} @ {sha}
Operator      {login} on {host}
Round         1 of 2   (dry run: nothing is written to the host)
Findings      3 to answer, 1 already answered

Setup         uv sync: passed
Worker        3 calls (answer, after own review, after failed checks)
Own review    sq review code …: exit 2
Checks        uv run pytest: failed (exit 1), then passed
              uv run ruff check: passed

[1] {thread id}  {path}:{line}  fixed
    {the finding's URL}
        {reply, in full, indented}
[2] {thread id}  {path}:{line}  rejected
        {reply}
[3] {thread id}  {path}  needs a person
        {reply}

Change        2 files changed, 10 insertions(+), 3 deletions(-)
{the diff, in full}

Would do
  write the round record: round 1, started
  commit, and push to {branch} without force
  reply on 3 threads and resolve 2
  write the round record: handed to a person
```

- A failed setup is raised before the worker and prints no report; its `error:` line carries the command and the end of its output. In every report that is printed, the `Setup`, `Own review` and `Checks` lines are present. Each carries one of: its outcome; `none configured`; `not run (no change)` (own review only); `not reached` (a step after the failure). An outcome with a `problem` prints the problem where the exit code would be. A command whose clone-snapshot change raised (D8) has no outcome and prints `not reached`; the `error:` line names the change.
- With no change: `Change  none`, and no commit line under `Would do`. When the change could not be read: `Change  not read`.
- The last line under `Would do` is `write the round record: finished` when no verdict needs a person.
- On a failure, the verdicts and the change are printed when they exist, `Would do` is replaced by `Would do  write the round record: handed to a person ({reason})`, and the `error:` line follows on stderr.
- Everything printed that came from the model, the commands or the host is escaped with `escape_control_characters`.

## Integration Points

### Provides to Other Slices

- **102:** `check_round_can_start`; `Workspace.open_worktree`, whose block slice 102 extends with the commit and the push while the worktree still exists; `prepare_round` and `PreparedRound` (the answer keyed by thread id, `failure` as the hand-off reason); the `round_limit` key.
- **103:** `run_dry_round` as the shape of the one function the watcher calls per pull request; slice 102 turns it into the function that also writes.
- **105:** `ProcessWorker` and `build_isolated_env` as the places that change when the worker runs as a second user. The clone directory, all of it, must then not be writable by that user; D8 detects a change, and the container should prevent it.

### Consumes from Other Slices

From slice 100, unchanged: `unanswered_findings` and the `trusted` flag, `Verdict`, the round-record lookup, `HostPort` and `GitHubHost`, `escape_control_characters`, the top-level error handler.

From slice 100, changed here: `read_review_state` (D2), `PullRequest` and its query (D2), `RepositoryConfig` (D1), `CommandRunner` (D10), and the tests D1, D2 and D10 name.

## Success Criteria

### Functional Requirements

- [ ] `review-agent respond <url> --dry-run` on an open pull request with unanswered findings prints one verdict and one reply per finding, the change in full, the command outcomes and the "would do" list, and exits 0.
- [ ] `respond <url>` without `--dry-run` exits 1 with a message saying that only `--dry-run` exists yet. Nothing is read from the host.
- [ ] Each refusal in D2 exits 1 with its own message, before the review threads are read and before any clone, worktree or model call.
- [ ] With no unanswered finding the command prints `nothing to answer` and the `Would do` line of Data Flow step 2, exits 0, and starts no `git` command and no worker.
- [ ] The environment of the worker, the setup command, the own review, the checks and review-agent's local git calls is exactly what D4 lists.
- [ ] An answer that is not valid gets one retry carrying the reasons. A second invalid answer ends the run with a `WorkerError` that lists them. A worker call that fails is not retried.
- [ ] A change to the clone snapshot after a worker call or a command ends the run with the error D8 names.
- [ ] When the command ends, by success, failure or Ctrl-C, a clone whose snapshot changed during the run is gone. A run that starts with a marker present remakes the clone before it fetches.
- [ ] A setup command, own review or check that changes the worktree's tree is a failed outcome naming the command and the files, and ends the run with that step's error (for a check, after the one retry), with a line for it in the report. The setup command is the exception for the report: its failure is raised before the worker and prints none (D11), so its `error:` line names the command and the files.
- [ ] The own review runs only when the worktree changed, with its three placeholders replaced. With exit code 0 or 2 its output reaches the worker once; any other exit code ends the run with an `OwnReviewError`.
- [ ] The checks run whether or not the worktree changed, unless an earlier step failed. Failed checks go to the worker once and all checks run again. A second failure ends the run with a `ChecksFailedError` naming the checks.
- [ ] A setup command that fails ends the run before the worker is called.
- [ ] A failure after the worker started prints the report so far, with `not reached` for the steps after it, and then the `error:` line. This includes a check that timed out, could not be started, or wrote output that is not UTF-8, and a diff that is not UTF-8.
- [ ] After the command ends, by success, failure or Ctrl-C, the worktree directory is gone and the worker child's process group is gone. When the parent is killed outright, the worker child's process group is gone within a few seconds.
- [ ] A second `respond` started while one is running exits 1 saying a run is in progress, and touches nothing.
- [ ] The command makes no write to the host: it adds no `gh` call beyond slice 100's queries, and no `git push`.

### Technical Requirements

- [ ] `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` pass with zero errors.
- [ ] `squadron-ai` is pinned in `pyproject.toml` and `uv.lock` is updated. A test asserts that `worker/child.py` is the only file under `src/` that imports `squadron`.
- [ ] Each decision's rules are tested case by case: every refusal and no round record (D2); every new key's errors, with real TOML files (D1); every reason an answer is not valid and every way the document is found, including a block after the JSON (D6); every failure `prepare_round` carries, each asserting the worker call count (D11).
- [ ] `build_isolated_env` is tested for its exact keys against a parent holding host token variables, an SSH agent socket, its own `GH_CONFIG_DIR` and an unrelated variable, and a real child run with it shows one empty credential helper.
- [ ] `Workspace` and `Worktree` are tested with real `git` on local repositories: a first run with no state directory, clone, leftover temporary clone, refresh, a failed fetch, a head that does not match, a leftover worktree, the lock held by another process, a marker at start, a snapshot difference at exit (refs, `config`, `hooks`, `info`, `objects/info`; a commit on the detached head is not one), a snapshot that cannot be read at exit, a worktree deleted by the worker, a missing `hooks` directory, the snapshot commit with no identity configured, `read_change` after `tree_id()` on a modified and an untracked file, a file that is not UTF-8 in the change (`WorkspaceError`), and an `OSError` under the state directory.
- [ ] A test asserts that every git argument list carries the two `-c` settings of D3, and that only `clone` and `fetch` get the parent's environment.
- [ ] `read_answer` has at least one input that is a final message recorded from a real worker run, kept in `tests/fixtures/worker/`.
- [ ] `parse_pull_request_url` is tested for an owner and a repository of `.` and `..`.
- [ ] The prompt texts are tested: only trusted comments appear, each later prompt carries the sentence about earlier edits, and long output is cut with the line saying so.
- [ ] `prepare_round` and `run_dry_round` are tested with a scripted `Worker` that edits files in a real local worktree. One scripted worker writes a clean filter into the clone's configuration: the run fails and the filter is never run.
- [ ] `ProcessWorker` is tested through the replaying runner: what it passes, a non-zero exit, a bad response, and each of the four runner errors becoming a `WorkerError`.
- [ ] `worker/child.py` is tested through `run_agent` with a stub `load_provider`: the `AgentConfig` of D7, the final message, `shutdown` called when the stream raises, a non-ASCII prompt read correctly, an unsupported provider type, and an emptied tool list. A test starts the child from a parent process and kills that parent: the child's process group ends.
- [ ] The `subprocess` runner is tested for `cwd`, a missing `cwd`, `stdin_text`, a process the child left in its group after a normal exit (killed), and an interrupt during the wait. `tests/load/test_subprocess_output_load.py` gains a case with a large `stdin_text`.
- [ ] `respond_report` is tested for each line form in Command output, and for a reply and a diff holding an ESC character.
- [ ] Tests of the command through Typer cover: no `--dry-run`, each refusal's exit code, and nothing to answer; and, with `run_dry_round` replaced, a prepared round printed with exit 0, a failure that prints the report and then the `error:` line with exit 1, Ctrl-C giving exit 130 and no report, and an `INFO` line logged inside the round reaching stderr.

### Integration Requirements

- [ ] Slice 102 can add the commit, the push and the host writes inside `open_worktree`'s block and after `prepare_round` without changing either.
- [ ] `findings` works as before on a configuration that has the new keys, and on one that lacks them fails with an error naming each missing key.

### Verification Walkthrough

Run on 20261127 with git 2.50.1, gh 2.102.0, squadron-ai 0.24.38, model `claude-sonnet-5-5`; all eight steps passed. Run every command with `uv run`, so `sq` is on `PATH` (step 7 is the exception). Steps 3 to 8 use a scratch pull request (task file, Task 44): a private repository of the operator's on github.com where a GitHub Actions workflow posts one inline review comment on `calc.py` line 2 when a pull request opens. Below, `{pr}` is its URL (here `https://github.com/ecorkran/review-agent-scratch/pull/1`) and `{name}` its repository (`ecorkran/review-agent-scratch`). The state directory is `~/.local/state/review-agent` when `XDG_STATE_HOME` is unset.

1. **Build and checks.**

   ```bash
   uv sync
   uv run ruff check && uv run ruff format --check && uv run pyright && uv run pytest
   uv run review-agent respond --help
   ```

   Expected: all four pass (427 tests), and the help lists `--dry-run`.

2. **A pull request it may not act on is refused.** A slice 100 configuration no longer loads; `findings` and `respond` name each missing key. Write `~/.config/review-agent/config.toml` with a `github.com/cli/cli` section that is D1's example without `setup` and `own_review`, then:

   ```bash
   uv run review-agent respond https://github.com/cli/cli/pull/15081 --dry-run; echo "exit $?"
   ls ~/.local/state/review-agent/clones/github.com/cli
   ```

   Expected: `error: https://github.com/cli/cli/pull/15081 is merged, not open`, `exit 1`, and `ls` reports no such directory.

3. **Configure the scratch repository.** Add its section: D1's example with `setup = ["python3", "--version"]`, `checks = [["python3", "-c", "import calc"]]`, no `own_review`, and `reviewers = ["not-yet-known"]`. Run `uv run review-agent findings {pr}`. Expected: `Findings: 0` and `Left out: 1 unresolved thread started by: github-actions`. Put that login (GraphQL reports the Actions bot as `github-actions`, without `[bot]`) in `reviewers`; `findings {pr}` then shows `Findings: 1` with the thread on `calc.py:2`. If no `Left out` line appears, stop: the workflow did not post its comment.

4. **Dry run.**

   ```bash
   gh pr view {pr} --json headRefOid,comments --jq '{head: .headRefOid, comments: (.comments | length)}'
   uv run review-agent respond {pr} --dry-run; echo "exit $?"
   ```

   Expected: on stderr, progress lines such as `review_agent.round.prepare_round: worker: call 1 (answer): started` and `review_agent.round.run_command: check: python3 -c import calc: passed`; on stdout a report with `Setup  python3 --version: passed`, `Worker  1 call (answer)`, `Own review  none configured`, one `fixed` verdict for the thread with its reply, `Change  1 file changed, 1 insertion(+), 1 deletion(-)` and the diff, and the `Would do` list ending `write the round record: finished`; `exit 0`. The repository is private, so the clone also proves D3's credential helper. The model's wording varies between runs.

5. **Nothing was written.**

   ```bash
   gh pr view {pr} --json headRefOid,comments --jq '{head: .headRefOid, comments: (.comments | length)}'
   gh api repos/{name}/pulls/1/comments --jq length
   uv run review-agent findings {pr}
   ls -A ~/.local/state/review-agent/worktrees/github.com/{name}
   ```

   Expected: the head and the comment count printed before step 4 (`0` top-level comments), `1` inline comment, `findings` shows `Round record  none` and the same finding, and `ls -A` prints nothing. `clones/github.com/{owner}/` holds only `{repository}.git` (no `.in-use` marker).

6. **The own review.** Add D1's `own_review` line as written and run step 4's `respond` again. Expected: `Own review  sq review code --cwd … --diff {head}..{change} …: exit 0` (or `exit 2`), and `Worker  2 calls (answer, after own review)`. This shows `sq review code` accepts a commit that no ref points to (D9).

7. **Ctrl-C.** A script under the scratchpad directory starts `.venv/bin/review-agent respond {pr} --dry-run` (not through `uv run`, so the signal arrives once) with `start_new_session=True`, waits until `pgrep -f review_agent.worker.child` finds the worker, and sends `SIGINT` to that process group. Expected: exit code 130 (Typer turns `KeyboardInterrupt` into `Exit(130)`; there is no `Aborted!` line), nothing on stdout, then `pgrep -f review_agent.worker.child` prints nothing, `ls -A` of the worktree directory prints nothing, and there is no `.in-use` marker.

8. **A failing check.** Set `checks = [["false"]]` and run step 4's `respond`. Expected: `Worker  3 calls (answer, after own review, after failed checks)`, `Checks  false: failed (exit 1), then failed (exit 1)`, the verdict, `Change` with the stat and the diff, `Would do  write the round record: handed to a person (checks failed twice: `false`)`, then `error: checks failed twice: `false`` on stderr, and `exit 1`. The first run of this step printed `Change  not read`; that was a bug, fixed in implementation (`prepare_round` now reads the change after a failure when the clone still matches the round's starting snapshot).

## Risk Assessment

### Technical Risks

- **Squadron's provider interface is internal.** A provider may behave differently in a child process with a small environment than it does in Squadron's own commands: finding its sign-in, finding the `claude` program on `PATH`, running shell tools without asking.

### Mitigation Strategies

- Build the worker child first and run it by hand against a scratch repository before the rest of the round is written. What it needs in the environment beyond D4's list is added to D4, not worked around.

## Implementation Notes

### Development Approach

Suggested order:

1. `CommandRunner` changes (D10) and the replaying runner, with tests.
2. Configuration keys (D1) and the update of slice 100's tests and fixtures.
3. The two pull-request fields, the re-recorded fixture, `before_findings`, and `check_round_can_start`.
4. `workspace/`, with tests on local repositories.
5. `worker/child.py` and `ProcessWorker`. Run the child by hand on a scratch repository with the `sdk` profile, and record a real final message for the fixture.
6. The answer and the prompts.
7. The command functions, `prepare_round` and `run_dry_round`, with the scripted-worker tests.
8. `respond_report.py` and the `respond` command.
9. The verification walkthrough.

### Special Considerations

- **The limits on the worker are the environment (D4), the clone snapshot (D8) and the checks, not the prompt.** The worker has a shell and reads review text. What it can still reach before slice 105 isolates it as a second OS user is in the architecture's Authority section.
- **The checks run model-written code.** That is why they get the isolated environment and why the snapshot and the tree are compared after each of them.
- **Model spend.** A dry run costs up to four worker calls and one own review. The command prints no cost.
