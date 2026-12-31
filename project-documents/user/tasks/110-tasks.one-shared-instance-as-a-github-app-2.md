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
projectState: 'Part 2 starts from part 1 (participants, credentials, one directory for
  each job, the settings source and the instance, each with the answer for one person),
  which is built and tested on the slice branch.'
dateCreated: 20261230
dateUpdated: 20261231
status: in_progress
---

# Tasks: one-shared-instance-as-a-github-app, part 2: the shared instance

## Context Summary

- Working on slice 110. The design is `user/slices/110-slice.one-shared-instance-as-a-github-app.md` ("the design"). Read the named section before each task.
- **Prerequisite:** every task of part 1 (`110-tasks.one-shared-instance-as-a-github-app-1.md`) is checked off. The rules, the four checks and the branch are those of part 1.
- This file adds the second answer to each thing part 1 gave an owner: the app's tokens, the team's settings file, the job's home, the shared pass and the `list` mode (design steps 4 to 9).
- **Nothing here changes an instance for one person.** The rule on existing tests is part 1's: mechanical updates (a new argument or field, a double that gains a method, a recorded or hand-built response) are made in the task that makes the change, wherever they are needed. What a test asserts changes only where a task names a design decision.
- Until Task 36 no command runs a shared configuration. Task 25 adds a refusal, a `ConfigError` that says a shared instance is not built yet, and Task 36 removes it.
- New packages: `pyjwt==2.15.1` and `cryptography==50.0.2`, the versions the lock file already has (Task 19). Look up their current documentation before using them.
- `{login}` is the output of `gh api user --jq .login`; stop if it is empty. `{name}` is `{login}/review-agent-scratch`. Live `gh` reads, model spend and writes on `{name}` are pre-authorized. Nothing writes to any other repository. Nothing committed names a real key, token, organization or person: fixtures are recorded and their names replaced as in the earlier ones.
- Next slice: 111, several teams on one instance.

## Tasks

### Task 19: `[app]` and the key
**Effort**: 2/5
**Objective**: D1 and D5's first line.

- [x] **`pyproject.toml`**: the two packages, pinned. `uv lock` changes nothing but this project's own entry.
- [x] **`config/app_config.py`** (new), `AppConfig`: `host`, `slug`, `client_id`, `private_key_file`. The host is `github.com` or ends in `.ghe.com`, lowercased; another is an error naming the key. A slug written with `[bot]` is an error that says to leave it out.
- [x] **`host/app_key.py`** (new): reads the key file. It refuses a file that group or others can read, one that is missing, and one that is not a private key, each as a `ConfigError` naming the path and never its content.
- [x] **Tests** (`tests/test_app_config.py`, `tests/test_app_key.py`), with a key made in the test: each refusal, and that no error holds a line of the key.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read a GitHub App's configuration and key`

### Task 20: The app's tokens
**Effort**: 3/5
**Objective**: D5.

- [x] **`host/app_token.py`** (new), the only module that signs or uses `urllib`:
  1. A purpose, `LIST` or `FIX`, with the permissions of D5's table defined once.
  2. The installation of a repository, looked up by owner and name.
  3. A token for that one repository with a purpose's permissions, and the time it ends.
  4. The function that opens a request is a parameter, so that tests replace it. Every call has the 60-second limit.
  5. Any failure is a `HostError` that names the call and the status or the network error: not installed (404), a permission the app lacks (422, saying which were asked for), another status, a dropped connection, a timeout, a body that is not JSON, or one with no token or end time.
- [x] **`AppCredentials`**, a `HostCredentials` for one repository and one purpose, given the function that makes a token, the process's environment, the names to leave out and a clock. `environment()` returns the process's environment without the names in `model_env`, with `GH_TOKEN` and without every other name `gh` takes a token from (`GITHUB_TOKEN`, `GH_ENTERPRISE_TOKEN`, `GITHUB_ENTERPRISE_TOKEN`), and with git's global and system configuration off. It makes a new token when the one it holds ends within the longest network timeout and a margin, both named constants.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 21: Tests for the tokens
**Effort**: 2/5

- [x] **`tests/test_app_token.py`** (new): the address for `github.com` and for a `ghe.com` host; the signed token's issuer and end; the request's repository and permissions for each purpose; each failure of Task 20.
- [x] A token about to end is replaced before the next call, and one that is not is used again. Two repositories, and two purposes of one, never share a token.
- [x] No error and no log line of any failure holds the key, the signed token or a token.
- [x] `environment()` holds none of the `model_env` names, and no token of the process, under any of the four names.
- [x] No argument list of a `gh` or git call holds a token or the key, over a round that pushes and one that fails.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: get a GitHub App's tokens for one repository`

### Task 22: Cleaning what commands print
**Effort**: 2/5
**Objective**: D5, the one place that removes secrets.

- [x] **`process/redacting_runner.py`** (new): a `CommandRunner` around another one, with a register of secret values that can grow. It replaces every value in stdout and stderr with a fixed mark. The register refuses a value shorter than a named minimum (8 characters), since replacing it would ruin the output: a `ConfigError` naming the variable or the file, never the value.
- [x] `AppCredentials` puts each new token into the register before it is first used. The instance puts the lines of the key and the values of `model_env` there when it starts (Task 32).
- [x] **Tests** (`tests/test_redacting_runner.py`): a value in stdout, in stderr, twice, and added after the runner was made. Through a whole round with a recording runner: a check, the worker's last message, and `gh`'s stderr each print a secret, and the report, the log and the record comment do not hold it.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: remove secrets from what commands print`

### Task 23: Knowing an app as an author
**Effort**: 3/5
**Objective**: D4's matching rule, and the design's "recorded again" criterion.

- [x] **Queries**: every `author { login }` becomes `author { __typename login }`. **`Author`** requires it. `PullRequest`, `PullRequestComment`, `ReviewThread`'s comments and `SubmittedReview` get `author_is_bot: bool = False`, filled by the mapping.
- [x] **Record the fixtures again** from the pull requests they came from, with the names replaced as before, and nothing else changed. Where a pull request is gone, and in every response the tests build by hand (`tests/support/pages.py` and the command tests are examples), add the field to the recorded file by hand and say so in the test's docstring.
- [x] **`Participants`** gets `writer_is_app`. With it, an item is the writer's only when its author is a bot with the slug as login. `writer` holds the slug, without `[bot]`. The owner is matched as before, and an owner that is a bot only by a bot.
- [x] **Tests**: a person whose login equals the slug wrote a round record → ignored. The app's own record → found. `github-actions` recorded as an author is a bot, and a person is not.
- [x] **Success criteria**:
  - [x] The four checks pass. Changed on purpose: the query texts and the recorded responses.

**Commit**: `feat: tell an app from a person as an author`

### Task 24: The app's name and commit identity
**Effort**: 1/5
**Objective**: D5's startup check and commits.

- [x] **`host/app_identity.py`** (new): with an installation token, `viewer` must answer `{slug}[bot]`, or a `ConfigError` names both. The id is read with `gh api users/{slug}[bot]`, and gives the `CommitIdentity` `{slug}[bot]` with `{id}+{slug}[bot]@users.noreply.{host}`.
- [x] **Tests**: the right name, a wrong one, a failed id read, both hosts' addresses.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: check the app's name and read its commit identity`

### Task 25: `[shared]`
**Effort**: 3/5
**Objective**: D1 and the service's file under API Contracts.

- [x] **`config/shared_config.py`** (new): the keys of `[shared]`, `[shared.models.*]` and `[shared.repositories.*]`. `own_review` has the checks and placeholders `RepositoryConfig` has, shared and not copied.
- [x] **`Config`** has either `repositories` or `shared` with `app`, and its errors name the key. `merge_method` at the top of a shared file is an error, because there it is each team's.
- [x] **One person's sections are asked for through a method**, which returns them, or raises the refusal of the Context Summary for a shared file. It replaces every direct read of `config.repositories`: in `config/load.py`, `watch/watcher.py`, `watch/watch_loop.py` and `measure.py`. So each command ends in that `ConfigError` and none in a traceback or an empty result.
- [x] **Tests** (`tests/test_shared_config.py`): every line under "Configuration" in the design's Test Cases that is about the file's content, and repository keys that differ in letter case only. Each of the five commands on a shared file prints the refusal and exits 1.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read a shared instance's configuration`

### Task 26: The team's settings file
**Effort**: 3/5
**Objective**: D2.

- [x] **`team_settings/team_file.py`** and **`parse_team_file.py`** (new package): the models, and `parse_team_file(text) -> TeamFile`, which raises `SettingsError` (new, in `errors.py`) naming every wrong key. `[bot]` is removed from logins as they are read.
- [x] **Tests** (`tests/test_team_file.py`): every line under "The settings file" in the design's Test Cases that one file decides, the example of API Contracts among them, and a file that is not TOML.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read a team's settings file`

### Task 27: From settings to one pull request's mode
**Effort**: 2/5
**Objective**: D3.

- [x] **`settings_source.py`**: `OffSettings` and `ListSettings` beside `FixSettings`, which gets `instructions`. If the file passes 300 lines, the three types move to a module of their own.
- [x] **`team_settings/resolve_settings.py`** (new, no I/O): the service's configuration, the team's file and the author give one of the three. `FixSettings.repository` is built whole, with the service's timeouts, own review and worker. Its `merge_method` is the team's when `merge` is true for the author, and off otherwise.
- [x] A model that is not offered, and `own_review = true` where the service has none, are a `SettingsError`. The first is raised for that author only, the second for the whole repository.
- [x] **Tests** (`tests/test_resolve_settings.py`): the remaining lines under "The settings file", and under "Roles" the bot, the named bot and the deleted account.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: resolve each person's settings`

### Task 28: `check-settings`
**Effort**: 1/5
**Objective**: D2's command.

- [x] **`cli.py`**: `check-settings <file>` reads and parses the file, and says it is valid and that model names were not checked. It exits 1 with the errors otherwise. It needs no configuration and calls no host.
- [x] **`docs/team-settings.example.toml`** (new), valid as it stands, with invented logins and commands.
- [x] **Tests**: step 2 of the design's walkthrough, as a test, and a file that does not exist.
- [x] **Success criteria**:
  - [x] The four checks pass, and both commands of walkthrough step 2 behave as it says.

**Commit**: `feat: add check-settings`

### Task 29: A person's instructions
**Effort**: 2/5
**Objective**: D8.

- [x] **`worker/prompt.py`**: the four prompts of a round take the instructions, or None. With them, a part before the findings says whose they are and that they do not change the answer's form or what may be done. They travel as a field of `RoundContext`, which `read_round_context` fills from `FixSettings`, and `run_round` and `answer_in_worktree` pass them to `prepare_round`.
- [x] **Tests**: each prompt with and without; without, the text is today's word for word. Text with a code fence or a heading stays inside its part.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: give the worker a person's instructions`

### Task 30: Reading a repository's pull requests and settings
**Effort**: 3/5
**Objective**: D6, the first two steps of Data Flow, and the shared `SettingsSource`.

- [x] **The host port**: `read_repository_pull_requests(host, owner, name, settings_path)`, one query for the settings file's text (None when there is none) and the open pull requests, oldest first, with what Data Flow step 1 lists. The two host doubles in `tests/support/` gain it.
- [x] **Record the responses** from `{name}`, names replaced: first without the file, then with it, after a pull request there that adds it is merged and its branch deleted. The file stays, and Task 43 changes it.
- [x] **`team_settings/shared_settings_source.py`** (new): a `SettingsSource`. Its writer is the app, without a host call. The team's file is read once for each poll or command, and the poll gives the one it already has.
- [x] A repository that is not under `[shared.repositories]` is refused before any host call.
  - Decided: a poll goes by the file it listed with, and a job or a command reads the file again by itself (`read_settings_file`, a second small query). So a change made while the poll was busy is seen before anything is done.
- [x] **Tests**: both reads from the recordings, more than one page, the bound; a missing, an invalid and a changed file; that a pull request's own version of the file is never read.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: read a repository's open pull requests with its settings`

### Task 31: The job's home and the model's sign-in
**Effort**: 3/5
**Objective**: D10 in the workspace.

- [x] **`Workspace`** gets a flag for a shared instance. With it, each job has `home/` in its job directory, made empty and given to the worker user, with a temporary directory inside. `HOME` and `TMPDIR` of the isolated environment name them, and `CLAUDE_CODE_OAUTH_TOKEN` is not copied into it: in a shared instance the model's sign-in comes only through `model_env`. A home that cannot be removed stops the job before it starts. It is removed, as the job directory is, only after the worker user's processes are ended.
- [x] Without the flag the isolated environment is today's, name for name.
- [x] **Tests**: `tests/test_isolated_env.py` and `tests/test_workspace_worker_user.py` for both. `tests/container/`: a file left in the home or in `TMPDIR` is not there in the next job; the worker can write its home and nothing else of its job; setup and check commands see neither the `model_env` names nor `GH_TOKEN`, and the worker does not see `GH_TOKEN`.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: give each shared job an empty home`

### Task 32: Starting a shared instance
**Effort**: 3/5
**Objective**: D10's order at startup, and D5's one host and workspace for each repository and purpose.

- [x] **`instance.py`**: `open_instance` (new) reads which kind the file is, in D10's order, and builds the one or the other. A shared one refuses to start without a worker user, checks the isolation with the key file among the hidden paths, reads the names in `model_env` (one that is not set is an error), and checks the app's name.
- [x] A shared instance gives, for a repository and a purpose, one `GitHubHost` and one `Workspace` with the same credentials, kept for later calls. The workspace also gets the app's commit identity (Task 24), read once at startup, and the values of `model_env`. The runner is the one of Task 22.
- [x] It empties `jobs/` at startup, under the run lock, so that a killed job's home does not stay when its pull request never has another.
- [x] It keeps the `[app]` and `model_env` it started with, and has the check that a configuration read later still has them (D1).
- [x] An instance for one person starts as in part 1, in the same order. `findings`, `end` and `report` of one still build it without a worker user and without reading the file first: only what a command needs is asked for, so nothing fails earlier than today.
- [x] The lines of the key and the values of `model_env` go into the register of Task 22 before anything is started.
- [x] **Tests** (`tests/test_instance.py`): each refusal and its order, with no host call before the isolation check; two repositories get different credentials; a changed `[app]` and a changed `model_env`; a file that cannot be read counts as one person's; a commit through its workspace carries the app's name; a line of the key that a command prints is replaced.
- [x] **`tests/container/`**: a key file the worker can read is refused, and so is a shared configuration as root with no worker user named.
- [x] **Success criteria**:
  - [x] The four checks pass. Commands still refuse a shared file.

**Commit**: `feat: start a shared instance`

### Task 33: The daily limit
**Effort**: 3/5
**Objective**: D9. It comes before the pass, so that no commit exists in which other people's jobs run without a limit.

- [x] **`errors.py`**: `WorkLimitError`.
- [x] **`work_limit.py`** (new): reads and writes `work-starts.json` under the run lock, with the format of API Contracts. It is replaced by renaming `work-starts.json.tmp`, so a run killed during the write leaves the old one, and the next write replaces the temporary one. A file that cannot be read or written is a `WorkLimitError` that names it and says to delete it, after which the day's count starts again.
- [x] **A worker that counts:** wraps another one and writes the start down at its first call, before the model is called.
- [x] **Tests** (`tests/test_work_limit.py`): every line under "The limit" in the design's Test Cases that needs no pass, a kill between the write and the rename, two calls of one job counted once, and a job whose worker is never called.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: count the jobs started per repository per day`

### Task 34: All the work for one pull request
**Effort**: 3/5
**Objective**: D13's one function and D4's last two rows, for `fix` and `off`.

- [x] **`check_pull_request`** does not look at `viewer_permission` when the writer is an app (D4). A null one is tested, since that is what an app always gets.
- [x] **`read_round_context`** refuses settings that are not `FixSettings`, naming the mode. `findings` reads what it needs without that refusal: it works for `fix` and `list`, and for `off` says so and stops.
- [x] **`watch/attend_shared.py`** (new): given one pull request, its settings and what the instance has for its repository, it decides and does the work. It keeps nothing. Each job gets the counting worker of Task 33 around the process worker. At the limit a due job is not started and the answer says so, unless a person asked.
- [x] For now a `list` pull request gets an answer that the mode is not built. Task 40 replaces it.
- [x] **Tests** (`tests/test_attend_shared.py`): a due round, a crashed one, the end rule with `merge` true and false, `off`, an owner's own record found among the comments already read (D4), and the limit reached, with and without a person asking.
- [x] **Success criteria**:
  - [x] The four checks pass. No command calls it yet.

**Commit**: `feat: do all the work for one pull request in one function`

### Task 35: The shared pass
**Effort**: 3/5
**Objective**: Data Flow and D11.

- [x] **`watch/shared_watcher.py`** (new): the repositories in key order, Data Flow steps 1 to 5, through `attend_shared`. `off`, a fork and an unnamed bot are skipped with no further read.
- [x] **How `watch` gets there:** `watch_loop.watch` needs only something that announces, polls and says when it needs the next interval. `Watcher` and the shared one both are that, and the instance gives the right one. The check at startup that a repository is configured asks the instance too. For a shared one `announce` prints the host and the repositories of `[shared.repositories]`.
- [x] **`LineLabel`** gets D11's `list` and `skipped`. The author and the mode are added by the shared pass. Printing a line only when it changes, and forgetting one, is shared with `watcher.py` and not copied.
- [x] **Tests** (`tests/test_shared_watcher.py`): each of D11's lines, printed once and again when it changes; the one line of a repository with no settings file and with an invalid one; `watch --once` over the loop, for both kinds. Commands still refuse a shared file.
- [x] **Success criteria**:
  - [x] The four checks pass, with no line of an instance for one person changed.

**Commit**: `feat: go through a shared instance's repositories`

### Task 36: The commands of a shared instance
**Effort**: 3/5
**Objective**: D11 for `watch`, `findings`, `respond` and `end`. Only now does other people's code run.

- [x] **`findings`, `respond` and `end`** work on a shared file, through the instance. `respond` calls `attend_shared` as a person asking, a dry run included, and so counts. `respond` and `end` refuse `off`; `end` refuses `list`.
- [x] **The refusal of Task 25** goes away, except for `report` (Task 41).
- [x] **The reports** name both when the writer is not the owner: whose Squadron threads count, who the agent writes as, and whose pull request it is.
- [x] **Tests**, in the command tests: `respond` and `end` on `off`, `end` on `list`, `findings` on each of the three; a `respond` and a dry one are each counted; the reports with a writer who is not the owner, and unchanged for one person.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 37: Tests for the shared pass
**Effort**: 3/5

- [x] **`tests/test_watch_shared.py`** (new, split when it passes 300 lines), over a local origin, recording hosts and a scripted worker: every remaining line under "Roles" and "The limit" in the design's Test Cases; two authors in one repository, one on `fix` and one on `off`; merging with `merge` true, false and overridden by the person; the settings file missing, invalid and changed between polls.
- [x] Two authors on `fix` with different instructions and models: neither worker call holds anything of the other's.
- [x] One repository's failed listing, token or file does not stop the next.
- [x] The lines under "The app" about a token that fails before, during and after a round has started.
- [x] **`tests/test_two_repositories.py`**: the same checks as in part 1, now through a shared instance with two app credentials, two team files and a real `GitHubHost` for each over recorded answers, so that the environment of `gh` is covered too.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: answer reviews on everyone's pull requests`

### Task 38: A worker call that only reads
**Effort**: 2/5
**Objective**: D7's worker.

- [x] **`Worker.call`** and `WorkerRequest` get a kind, `fix` or `list`, without a default, so that every caller says which. The child takes the instructions and the tools from it: for `list`, `read_file`, `list_files` and `grep`.
- [x] **`listing/list_prompt.py`** and **`listing/list_answer.py`** (new package): the prompt with the person's instructions, the answer's schema, reading it as a round's answer is read, and the one retry.
- [x] **Tests**: the child's tools for each kind; the answer valid, with a missing and an unknown thread, not JSON, and valid only at the second try.
- [x] **One live call:** run `python -I -m agent_pr_responder.worker.child` in a new temporary git repository with a file that has a mistake and a request of kind `list` that names it. It exits 0, the answer reads as valid, and `git status --short` prints nothing. Note the result here.
  - Result (20261231, `claude-sonnet-5-5`): exit 0, the answer read as valid at the first try, `git status --short` empty. The finding also asked for a new file, and none was made.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add a worker call that only judges`

### Task 39: The list comment
**Effort**: 3/5
**Objective**: D7's comment.

- [x] **`listing/list_comment.py`** (new): its model, rendering, finding and parsing. The JSON of API Contracts, one marker constant, and shortening as D7 says.
- [x] Everything a model or a reviewer wrote is rendered so that it cannot end the fence, close the folded part or start a marker line.
- [x] **Tests** (`tests/test_list_comment.py`): what is rendered parses back, for each state; the lines on markers, fences and size in the design's Test Cases; links alone too many; a comment by another author is ignored; two by the writer are an error naming both.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add the list comment`

### Task 40: The `list` mode
**Effort**: 4/5
**Objective**: D7 as a whole.

- [x] **`listing/decide_list.py`** (no I/O) and **`listing/run_list.py`** (new), with `ListContext`: when a list is due, the `started` comment before the model, the worktree with the `LIST` credentials, the check that the worker made no commit and changed nothing, and the result or the failure in the comment. Setup, own review and checks are not run.
- [x] When the start cannot be counted, the comment is put back as D7 says.
- [x] `attend_shared` runs it, and so do the poll and `respond`. A crashed round found on a `list` pull request is closed first.
- [x] **Tests** (`tests/test_run_list.py`, and the shared pass): every remaining line under "List" in the design's Test Cases. The comment and, in Task 37's tests, the replies are written by the app's login. Over all of them: no setup, own-review or check command, no push, no thread reply, no resolve and no merge, and only the `LIST` credentials in any environment.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: list the real findings for people who fix them themselves`

### Task 41: The report and the container
**Effort**: 2/5
**Objective**: D11's report, and the image.

- [x] **`measure.py`**, **`measure_report.py`**: on a shared instance, every author's pull requests opened in the last 90 days, said so in the report, with listed ones on their own line. The app is the writer. `list_pull_requests` can leave out the author and take a first day. The hint on merging names the team's settings file. For one person nothing changes.
- [x] **Tests**: the days, the app's records on two authors' pull requests, a listed pull request, the search matching more than it returns, and that no refusal of a shared file is left in any command.
- [x] **Build the image and run its `test` stage** (walkthrough step 3), every container test of both parts among them. The refusal without a worker user is also checked outside a container, as that step says.
- [x] **Success criteria**:
  - [x] The four checks pass, and the container tests pass with none skipped.

If Docker does not answer on this machine, run the stage as part 1's Task 18 says.

**Commit**: `feat: report on a shared instance`

### Task 42: Documentation
**Effort**: 2/5
**Objective**: The design's documentation criteria.

- [x] **`docs/shared-instance.md`** (new): making the app and its permissions, the key, the model account, the server and its `docker run`, what is logged, moving a repository from a person's own instance, that Copilot must review each push or `round_limit` be 1, and that it is for one team whose members trust each other until slice 111.
- [x] **`docs/team-settings.md`** (new): one page for a teammate. The three modes, merging, instructions, the model, and how to change them.
- [x] **`docs/list-with-your-agent.md`** (new): the prompt to save as a command.
- [x] **`docs/container.md`**: where a shared instance differs. **`README.md`**: the shared instance is no longer only planned. **`CHANGELOG.md`**.
- [x] No page names a real organization, host, app or person.
- [x] **Success criteria**:
  - [x] Every command in the pages was run or is marked as needing the app's key, and every link resolves.

**Commit**: `docs: describe the shared instance`

### Task 43: Walkthrough
**Effort**: 2/5

- [x] **Steps 1 to 3** of the design's walkthrough, with the output written there where it differs.
- [ ] **Steps 4 to 8**, with a real app on `{name}`. Step 4's pull request changes the settings file Task 30 left there. Each pull request a step opened is merged or closed, and its branch deleted, before the next step.
  BLOCKED: credentials for a GitHub App and its model account.
- [x] **Architecture, slice 109's design and the agent system reference** still say what was built. **`DEVLOG.md`**: one entry.
- [ ] **Success criteria**:
  - [x] The four checks pass, each of the design's success criteria that steps 1 to 3 or a test proves is checked off there, and the scratch repository has no open pull request or branch left from this slice.

If no app's key and model credential have been supplied when this task is reached, write `BLOCKED: credentials for a GitHub App and its model account` under steps 4 to 8, leave that item open with the criteria that depend on it, and finish the rest. Step 9 is done when an instance first reaches a GitHub Enterprise host and is not part of this task.

**Commit**: `docs: record the slice 110 walkthrough`
