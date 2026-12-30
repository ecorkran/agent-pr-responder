---
docType: tasks
slice: one-shared-instance-as-a-github-app
project: review-agent
lld: user/slices/110-slice.one-shared-instance-as-a-github-app.md
dependencies:
- 103
- 104
- 105
- 108
projectState: 'Slices 100 to 105 and 108 complete and merged; 107 deferred. `findings`,
  `respond`, `watch`, `end` and `report` work for one person. Slice 110 design settled.
  The loop compares logins with one `Operator`, and every host call uses the process''s
  environment.'
dateCreated: 20261230
dateUpdated: 20261230
status: complete
---

# Tasks: one-shared-instance-as-a-github-app, part 1: the base

## Context Summary

- Working on slice 110, `one-shared-instance-as-a-github-app`. The design is `user/slices/110-slice.one-shared-instance-as-a-github-app.md` ("the design"). D1 to D13, "Component Structure", "Data Flow", "API Contracts", "Test Cases" and "Verification Walkthrough" refer to its sections. Read the named section before each task.
- **This file is the base:** steps 1 to 3 of the design's Development Approach (Tasks 1 to 18). Nothing in it is visible to one person. Part 2 (`110-tasks.one-shared-instance-as-a-github-app-2.md`, Tasks 19 to 43) adds the shared instance on top of it.
- **What the base is for:** the four things a shared instance needs different for each pull request (who takes part, which sign-in, which directory, which settings) each get one owner now, with the answer for one person. Part 2 adds a second answer to each and does not change who asks.
- Prerequisites: none missing. No new package in this file. Live `gh` reads on github.com are pre-authorized.
- Work on the slice branch `110-slice.one-shared-instance-as-a-github-app` (Task 1). Commit only at the `**Commit**:` markers, from the repository root.
- No tool guide in `ai-project-guide/tool-guides/` covers this slice's tools; the existing code is the reference.
- Decisions made in this breakdown, with the design updated to match:
  - **`Participants` is asked about things that have an author, not about login strings.** Its methods take anything with an `author_login`. Part 2 adds "is a bot" to those objects and to `Participants`, and no caller changes.
  - **`GhRunner` holds the command runner and the credentials,** and is what every module in `host/` that calls `gh` is given. So a call cannot forget the credentials.
  - **A `Workspace` is given its credentials when it is built,** as `GitHubHost` is. A shared instance builds one of each per repository and purpose.
  - **`SettingsSource` answers in two steps,** because one person's settings are checked before any host call and a shared instance's need the pull request's author. The first step names the repository, the second the pull request.
  - **A command asks for the model's sign-in with a flag** (`with_model_env`), and the worktree holds the variables. No caller handles the values.
- Rules that apply to every task:
  - `project-documents/ai-project-guide/project-guides/rules/python.md`. Source files near 300 lines, functions near 50. Every public module, class and function has a docstring.
  - Logins are compared with `login_in`, and from Task 4 on only inside `participants.py` and for `reviewers`.
  - "The four checks" are `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest`. All must pass before a task is checked off.
  - **Existing tests prove that one person's behavior does not change.** Mechanical updates (a changed signature, a new argument, how a value is built, a moved name) are made in the task that makes the change, in every test and support file it breaks. A test changes what it asserts only where a named design decision reverses it; note each such test under the task, with the decision. Expected reports, decisions, host calls and errors do not change anywhere in this file. Tests named below are examples, not the whole list.
  - No test sleeps or reaches the network.
- Next: part 2 of this slice.

## Tasks

### Task 1: Slice branch and the output to compare with
**Effort**: 1/5

- [x] **Read the target** with `cf config get git.integration_branch`; empty means `main`.
- [x] **Create the slice branch** `110-slice.one-shared-instance-as-a-github-app` from the target, or switch to it if it exists.
- [x] **Save today's output** of `uv run agent-pr-responder findings <url>` for a closed pull request, which no longer changes, of `{login}/review-agent-scratch`, outside the repository, with the configuration of this machine. `{login}` is the output of `gh api user --jq .login`; stop if it is empty. Task 18 compares with it.
- [x] **Success criteria**:
  - [x] `git branch --show-current` prints the slice branch, the four checks pass on it before any change, and the saved output is not empty.
    Verified: 1088 passed, 19 skipped; the output of pull request 21 was saved.

### Task 2: `Participants`
**Effort**: 2/5
**Objective**: D4, the answer for one person.

- [x] **`src/agent_pr_responder/participants.py`** (new):
  1. `Authored`, a protocol with one read-only property `author_login: str | None`. `PullRequest`, `PullRequestComment`, `SubmittedReview` and `ThreadComment` already satisfy it.
  2. `Participants`, a frozen dataclass: `host` (the host's name, for the reports), `writer` (a login), `owner` (a login, or None for a deleted account).
  3. `is_writer(item)`, `is_owner(item)` and `takes_part(item)`, which is either. An item by a deleted account is nobody's.
  4. A constructor `for_one_person(operator)`: writer and owner are both the operator's login, whoever opened the pull request.
- [x] Its docstring gives D4's table in words: the writer owns the record, the writer and the owner count as trusted and as having answered.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 3: Tests for `Participants`
**Effort**: 1/5

- [x] **`tests/test_participants.py`** (new), with writer and owner the same and different: each question for the writer, the owner, a third login, another letter case, and None. An owner of None matches nothing, not even an item whose author is None.
- [x] A `PullRequest`, a `PullRequestComment`, a `ThreadComment` and a `SubmittedReview` are each passed once, so that the protocol is checked by `pyright` and by the test.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the participants of a pull request`

### Task 4: The loop asks `Participants`
**Effort**: 3/5
**Objective**: D4 in every module of its row in Component Structure. One person's behavior is unchanged.

- [x] **`RoundContext.operator`** becomes `participants: Participants`. `read_round_context` builds it with `for_one_person` from `host.identify_operator`, in the place and order of today's call.
- [x] **Findings** (`findings/select.py`): a thread started by a participant counts only with Squadron's marker, and other threads by `reviewers`, as today. The trusted authors are the reviewers and the participants. A finding is answered when a participant wrote its last comment and it has more than one.
- [x] **Reviews** (`round/answered_review.py`): `is_squadron_review` and `answered_review` take `Participants`; "the operator's" becomes "a participant's".
- [x] **The record** (`round_record/find.py`, `round_record/writer.py`, `round/record_writer.py`): the writer's comments only.
- [x] **What may start** (`round/check_round_can_start.py`, `end/check_loop_ended.py`): the pull request must be the owner's. The messages stay word for word. The one about whose pull request it is names the owner, and the one about the permission names the writer. The permission check stays.
- [x] **The callers and reports**: `review_state.py`, `run_round.py`, `end_pull_request.py`, `decide_watch.py`, `watcher.py`, `findings_report.py`, `respond_report.py`. The `Operator` line prints the writer and the host.
- [x] **`measure.py`** builds `Participants` with `for_one_person` for each host.
- [x] `Operator` stays in the host port, for `identify_operator` alone. Docstrings that say "the operator's" where the writer or a participant is now meant are updated.
- [x] **Success criteria**:
  - [x] `grep -rn "operator" src --include='*.py'` shows it only for `identify_operator` and its queries, `for_one_person`, the listing, the permission, commit identity and home directory of the person who runs the instance, and printed text.
  - [x] The four checks pass, with no expected output, decision or host call changed in any test.

### Task 5: Tests for a writer who is not the owner
**Effort**: 2/5
**Objective**: The lines under "Roles" in the design's Test Cases that need no app: the behavior part 2 relies on, proven on the pure functions now.

- [x] **`tests/test_findings.py`**: the owner replied last → answered. A third person replied last → not answered, and the comment is not trusted. The writer replied last → answered. A thread the owner started with Squadron's marker → a finding; without it → excluded, even when the owner is listed in `reviewers`.
- [x] **`tests/test_answered_review.py`**: a Squadron review posted by the owner, and one by the writer → candidates. The same by a third person → not.
- [x] **`tests/test_round_record.py`** and **`tests/test_round_record_writer.py`**: a record by the owner is ignored and counted as ignored; the writer's is found, also when it is read again after a failed write.
- [x] **`tests/test_round_refusals.py`**: a pull request whose author is the owner and not the writer may start a round.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `refactor: ask the participants instead of the operator`

### Task 6: `HostCredentials` and `GhRunner`
**Effort**: 3/5
**Objective**: D5, the answer for one person, for the `gh` calls.

- [x] **`host/credentials.py`** (new): `HostCredentials`, a protocol with one method `environment() -> dict[str, str]`, the environment for one call to the host. It is called for every call and never kept, since an app's token can change between two. `EnvironmentCredentials(environment)` holds a mapping and returns a copy of what it holds at that moment. `PROCESS_CREDENTIALS` is one over `os.environ`.
- [x] **`host/gh_runner.py`** (new): `GhRunner(runner, credentials)` with `run(argv) -> CommandResult`. It adds `GH_ENV_OVERRIDES`, which stays in `process` because the isolated environment uses it too, and `GH_TIMEOUT_SECONDS`, which moves here. `gh_env` goes away.
- [x] **Every `gh` call goes through it**: `gh_calls.read_call`, `github.py`, `github_merge.py`, `github_open_pull_requests.py` and `github_authored_pull_requests.py` take a `GhRunner` where they took a `CommandRunner`.
- [x] **`GitHubHost(runner, page_size, credentials=PROCESS_CREDENTIALS)`** builds its `GhRunner`. Its other callers do not change.
- [x] **Success criteria**:
  - [x] `grep -rn "os.environ" src/agent_pr_responder/host` finds `credentials.py` only.
  - [x] The four checks pass.

### Task 7: Tests for the credentials
**Effort**: 1/5

- [x] **`tests/test_host_credentials.py`** (new): the copy does not change what is held, and a variable changed in the mapping afterwards is seen by the next call.
- [x] A `GitHubHost` given credentials passes their environment, with the overrides, on a read, a mutation, a REST read, a review request and a merge. Two hosts with different credentials over one recording runner never pass each other's.
- [x] Credentials whose second answer differs from the first: the second call gets the second answer.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `refactor: give the host its credentials`

### Task 8: One directory for each job
**Effort**: 3/5
**Objective**: D10 and D13: the index and the isolated configuration are one per pull request.

- [x] **`workspace_paths.py`**: `jobs_dir(state_dir)` is `jobs/`. `WorkspacePaths.job` is a `JobPaths` for `jobs/{host}/{owner}/{name}/{number}`, with `index`, `gh_config_dir` (`gh`) and `git_config` (`gitconfig`) in it. `isolated_gh_dir` and `isolated_git_config` go away.
- [x] **`Workspace.open_worktree`** removes the job directory and makes it again where it did so with the `gh` directory: after the worker user's leftover processes are ended and before git runs. It builds the isolated environment from its paths. `write_safe_directory` writes the job's file.
- [x] **`end_run`** removes the job directory where it removed the index. A failure is carried as the others are. The next run of that pull request removes what a killed run left.
- [x] **`Workspace.check_isolation`** makes `jobs/` and asks about it as it asks about the state directory: the worker user can enter it and cannot write it. The refusal's text says what is true of both. The probe's own environment points at names inside it that need not exist.
- [x] The old `index` and `isolation/` of an existing state directory are neither read nor removed (Migration Plan).
- [x] **Success criteria**:
  - [x] `grep -rn "isolation\"" src` finds nothing.
  - [x] The four checks pass. Changed on purpose, in `test_workspace_makes_the_shared_directories_before_the_probe` and the tests that name these paths: the expected paths of the index and the isolated configuration (Migration Plan), that the `gh` directory is gone after a run (D10), and `jobs/` among the paths the probe is asked about (Migration Plan).

### Task 9: Tests for the job directory
**Effort**: 2/5

- [x] **`tests/test_workspace_paths.py`** (new): two pull requests of one repository, and the same number in two repositories, share no path under `jobs/`.
- [x] **`tests/test_workspace_worktree.py`**: a file left in the job directory is gone when the next run opens its worktree. After a run, and after one that failed, the job directory does not exist.
- [x] **`tests/test_check_worker_isolation.py`**: a `jobs/` the worker user can write is refused, naming it.
- [x] **`tests/container/`**: as the worker user, writing the job's git configuration, its index and its `gh` directory is refused (the design's first line under "The container"), and an instance for one person still gives the worker its own home, with the sign-in there (its last line).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `refactor: give each pull request its own job directory`

### Task 10: The workspace's credentials and commit identity
**Effort**: 2/5
**Objective**: D5 for git: fetch, clone, push and the identity of commits.

- [x] **`Workspace`** gets two keyword arguments. `credentials: HostCredentials | None`: None means `EnvironmentCredentials` over the parent's environment it was given. `commit_identity: CommitIdentity | None`: None means `read_commit_identity` reads git's configuration, as today, and otherwise it returns the given one and starts no command.
- [x] **`refresh_clone`** and **`Worktree.push`** use the credentials, which `Workspace` hands them as it does the runner, and ask for the environment at each network call (`clone`, `fetch`, `push`). `Worktree` no longer holds the parent's environment.
- [x] The parent's environment stays what the isolated environment is built from. The credentials' environment never reaches it.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 11: Tests for them
**Effort**: 2/5

- [x] **`tests/test_workspace_clone.py`**, **`tests/test_commit_push.py`**: with given credentials, `clone`, `fetch` and `push` get their environment, and no other command does: not git's local calls, a command run in the worktree, or the probe. Checked over every recorded call.
- [x] Credentials that change between fetch and push: the push gets the later answer.
- [x] A given commit identity is the author and the committer of the pushed commit, and git's configuration is not read.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 12: The model's sign-in for the commands that need it
**Effort**: 2/5
**Objective**: D10's `model_env`, without the configuration for it.

- [x] **`Workspace`** gets `model_env: Mapping[str, str]`, empty by default, and passes it to `Worktree`.
- [x] **`Worktree.run`** gets `with_model_env: bool = False`. With it, the variables are added for that one command. They are never part of `Worktree.env`.
- [x] **Only two callers pass it**: `ProcessWorker.call`, and the own review through `run_round_command`, which gets the same keyword. Setup and checks do not.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 13: Tests for it
**Effort**: 1/5

- [x] **`tests/test_worktree.py`**: with the flag the command sees the variables and `Worktree.env` does not change; without it, it does not see them.
- [x] **`tests/test_round_commands.py`** and **`tests/test_process_worker.py`**: over a round with a setup command, an own review and a check, only the worker's call and the own review get them. git's own calls do not.
- [x] A command that fails or times out with the flag: no value of `model_env` is in the error or the log.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `refactor: give the workspace its credentials, commit identity and model sign-in`

### Task 14: `SettingsSource`
**Effort**: 3/5
**Objective**: D3, the answer for one person.

- [x] **`settings_source.py`** (new):
  1. `FixSettings`, a frozen dataclass: `repository: RepositoryConfig`. Part 2 adds the instructions and the two other kinds.
  2. `PullRequestSettings`: `participants` and `settings`.
  3. `SettingsSource`, a protocol: `for_repository(ref) -> RepositorySettings`. It raises for a repository that is not configured, before any host call.
  4. `RepositorySettings`, a protocol: `read_writer(host) -> Operator`, the account the agent writes as there, and `for_pull_request(writer, pull_request) -> PullRequestSettings`.
  5. `ConfigSettingsSource(config_path)`: loads the file at each `for_repository`, as today, and answers with `lookup_repository`, `host.identify_operator` and `Participants.for_one_person`.
- [x] **`read_round_context(url, settings, host)`**: parse the URL, `for_repository`, `read_writer`, read the pull request, `for_pull_request`, read the comments. The order of host calls and of refusals is today's.
- [x] **`read_review_state`, `run_round`, `end_pull_request` and `Watcher`** take the source. `Watcher` keeps the configuration's path as well, for the list of repositories, the interval and the end line's hint.
- [x] `collect_measure` keeps reading the configuration: it is about repositories, not about one pull request.
- [x] **Success criteria**:
  - [x] `grep -rn "lookup_repository" src` finds its definition, its export and `settings_source.py`.
  - [x] The four checks pass.

### Task 15: Tests for it
**Effort**: 1/5

- [x] **`tests/test_settings_source.py`** (new): a repository with no section, a file that does not load and a file changed between two calls. Each refusal comes before any host call. Writer and owner are the operator on another person's pull request.
- [x] **`tests/support/`**: a stand-in source that gives fixed settings and participants per repository, for Task 17 and part 2.
- [x] A round and an end rule run through the stand-in, with a writer who did not open the pull request: the round starts, the record is the writer's, and the pull request is ended.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 16: `instance.py`
**Effort**: 2/5
**Objective**: One place builds what every command needs.

- [x] **`instance.py`** (new): `Instance`, built from the command runner, with `host`, `settings`, `config_path`, `plain_workspace()` (a command that runs nothing in a worktree) and `round_workspace()` (the worker user is resolved and the isolation checked). `clone_url` and the two functions that build a workspace move here from `cli.py`.
- [x] Building an `Instance` reads no file, starts no command and needs no `HOME`, so `findings` and `report` fail exactly where they fail today. The two methods raise what `_workspace` and `_round_workspace` raise.
- [x] **`tests/test_instance.py`** (new): an `Instance` is built with `HOME` not set, without a configuration file, and over a runner that fails on any call.
- [x] **`cli.py`**: the five commands build an `Instance` and nothing else. `respond` and `watch` still call `round_workspace()` before anything is read.
- [x] **Success criteria**:
  - [x] `grep -n "GitHubHost\|Workspace(" src/agent_pr_responder/cli.py` finds nothing.
  - [x] The four checks pass, `tests/test_cli_worker_user.py` and the other command tests with it. Only the module they patch a name in changes.

**Commit**: `refactor: read settings through one source and build an instance in one place`

### Task 17: Two repositories in one instance
**Effort**: 2/5
**Objective**: D13's test, with stand-ins. It is the proof that the base holds.

- [x] **`tests/test_two_repositories.py`** (new): one state directory, one recording runner, and two repositories that differ in everything: owner, pull request author, checks, credentials (a marked value in `GH_TOKEN`), commit identity and `model_env`. A recording host and a `Workspace` for each, and the stand-in source of Task 15 for both. The writer is the same and opened neither pull request.
- [x] Run a whole round on the first, on the second and again on the first, pushing each time. Then check over everything recorded:
  1. No environment, argument list, standard input, path or comment of one repository's round holds a marked value of the other.
  2. Each repository's token appears in the environment of its own `clone`, `fetch` and `push`, and nowhere else.
  3. Each round ran the checks of its own settings, and each commit has its own identity.
  4. No job directory is left.
- [x] A second test gives both workspaces one token and checks that the first test's search finds it, so that the first is known to be able to fail.
- [x] The `gh` calls of two hosts with different credentials are Task 7's. Part 2's Task 37 runs this test with real `GitHubHost`s over recorded answers.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `test: keep two repositories of one instance apart`

### Task 18: The base, checked
**Effort**: 2/5

- [x] **Run `findings`** as in Task 1. The output equals the saved one.
  Verified: `diff` printed nothing.
- [x] **Run one real round for one person** on a new pull request of the scratch repository, as slice 102's walkthrough makes one ("To run it again"): `respond` with this machine's configuration. It pushes, replies and writes the record. `end --dry-run` reads that record. Then close the pull request and delete its branch.
  Verified on pull request 24: one finding fixed, pushed and answered, and the record written. The round was handed to a person because GitHub recorded no review request for `@copilot` there, as on 20261229, and `end --dry-run` read that from the record and refused.
- [x] **Build the image's `test` stage and run it**: the container tests pass.
  Verified on a GitHub runner, as Docker does not answer on this machine: 24 passed, none skipped.
- [x] **`CHANGELOG.md`** (one line under Changed, that the state directory now has `jobs/`), and **`docs/container.md`** where it names `isolation/` or `index`, if it does.
- [x] **`DEVLOG.md`**: one entry.
- [x] **Success criteria**:
  - [x] The four checks pass, and the state directory holds no job directory after the round.
    Verified: 1150 passed, 23 skipped; `jobs/` holds only empty parent directories.

If Docker does not answer on this machine, run the stage in a throwaway workflow on `{login}/review-agent-scratch`: push a scratch branch there that holds this branch's tree and the workflow, read the run, and delete the branch.

**Commit**: `docs: record the base for a shared instance`
