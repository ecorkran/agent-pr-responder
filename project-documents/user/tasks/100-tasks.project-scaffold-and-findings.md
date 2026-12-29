---
docType: tasks
slice: project-scaffold-and-findings
project: review-agent
lld: user/slices/100-slice.project-scaffold-and-findings.md
dependencies: []
projectState: Planning documents only (architecture, slice plan, slice 100 design).
  No Python package, source or tests exist yet. `.gitignore` holds one line.
dateCreated: 20261122
dateUpdated: 20261123
status: complete
turns: 35
promptTokens: 4761684
cachedTokens: 4484060
cacheWriteTokens: 277578
completionTokens: 69336
durationSeconds: 579.8
costUsd: 4.50434
usageRounds: 3
pricedRounds: 3
usageByModel:
  claude-opus-5-5:
    rounds: 3
    costUsd: 4.504339999999999
    completionTokens: 69336
revision_number: 2
---

# Tasks: project-scaffold-and-findings

## Context Summary

- Working on slice 100, `project-scaffold-and-findings`. The design is `user/slices/100-slice.project-scaffold-and-findings.md` ("the design" below). Section names such as D4 or "API Contracts" refer to it; read the named section before each task.
- The repository has no Python code yet. This slice creates the `review-agent` package at the repository root (`src/review_agent/`, `tests/`) and its first command, `review-agent findings <pull-request-url>`, which reads a pull request from GitHub through `gh api graphql` and prints the findings. It writes nothing to the host.
- Prerequisites on the machine: Python 3.12 or later, `uv`, and `gh` signed in to github.com. Tasks 14 and 30 call github.com (live calls are pre-authorized). No other slice is required.
- Work on the slice branch `100-slice.project-scaffold-and-findings`. Read the target with `cf config get git.integration_branch`; an empty value means `main`. Create the branch from the target per the Git Rules in `CLAUDE.md`. Commit only at the `**Commit**:` markers, from the repository root.
- CI is not part of this slice. The slice plan's entry for slice 106 gives it CI on the public repo, gating the load tests. The load test in Task 19 runs in the local four checks until then (issue not filed: the repository has no GitHub remote). The Project Manager waived the Python rule's CI requirement on 2026-11-23 until the repository has a remote; slice 106 adds CI.
- Rules that apply to every task:
  - Python rules in `project-documents/ai-project-guide/project-guides/rules/python.md`. Source files stay near 300 lines and functions near 50.
  - One class per file. Each package named in the design's Component Structure note (`config`, `process`, `host/port`, `host/github_responses`, `findings`, `round_record`) has one file per class, its functions in their own file, and an `__init__.py` that exports the names.
  - Every handler in the D8 table calls `logger.exception` (logger from `logging.getLogger(__name__)`) before it raises the named error `from` the caught one. In `src`, no other handler is written except those D6 and D8 name. A test may catch one specific exception with a comment saying why, as the Python rules allow.
  - Values used in comparisons (marker text, enum values, constants such as `PAGE_SIZE`, `MAX_PAGES`, `GH_TIMEOUT_SECONDS`) are defined once and imported. Logins are compared only through `login_in` (Task 7).
  - Every public module, class and function in `src` has a docstring.
  - After each task, run `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` ("the four checks"). All must pass before the task is checked off.
- Next slice: 101, Judge and fix, dry. It imports `read_review_state`, the configuration, the host port, `CommandRunner` and the findings functions from this slice.

## Tasks

### Task 1: Package scaffold
**Effort**: 2/5
**Objective**: An installable, empty `review-agent` package whose four checks pass.

- [x] **Create the slice branch** `100-slice.project-scaffold-and-findings` from the target, or switch to it if it exists.
- [x] **`pyproject.toml`**, created with `uv init --package --build-backend uv --no-readme --name review-agent` (the README belongs to slice 106):
  - [x] `requires-python = ">=3.12"`, a `src` layout with the package `review_agent`, and the `[build-system]` that `uv init` writes for the `uv` backend.
  - [x] Runtime dependencies `pydantic` and `typer`, added with `uv add`. Development dependencies `ruff`, `pyright` and `pytest`, added with `uv add --dev`. Pin each with `==` to the version `uv` resolved.
  - [x] `[project.scripts]` holds exactly one entry, `review-agent = "review_agent.cli:app"`, replacing the entry `uv init` writes.
  - [x] `[tool.ruff]` with `line-length = 88` and `extend-exclude = ["*.md"]`; `[tool.ruff.lint]` with `select = ["E", "F", "W", "I", "UP", "BLE", "ASYNC", "B", "D1"]`; `[tool.ruff.lint.per-file-ignores]` with `"tests/**" = ["D1"]`. This is the baseline in `project-documents/ai-project-guide/project-guides/lint/python/ruff.toml`, all of it, plus `D1`.
  - [x] The `[tool.pyright]` block from `rules/python.md`, unchanged (`include = ["src", "tests"]`, strict).
  - [x] `[tool.pytest.ini_options]` with `pythonpath = ["."]`, so test modules import shared test code as `tests.support…` (Task 13).
- [x] **`LICENSE`**: MIT, year 2026, copyright holder the value of `git config user.name`.
- [x] **`.gitignore`**: keep the existing line; add `.env`, `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`.
- [x] **`src/review_agent/__init__.py`** with a module docstring, replacing the `main()` stub `uv init` writes.
- [x] **`src/review_agent/cli.py`** with a Typer `app` that has an `@app.callback()` whose body is only a docstring, and no command. Design D1 explains why the callback is required.
- [x] **`tests/__init__.py`** (empty) and the smoke test `tests/test_cli_smoke.py`: invokes `--help` through `typer.testing.CliRunner` and asserts exit code 0.
- [x] **Success criteria**:
  - [x] `uv sync` succeeds and `uv.lock` exists; `ruff`, `pyright` and `pytest` are in the dev group, not in `[project] dependencies`.
  - [x] The four checks pass.
  - [x] `uv run review-agent --help` exits 0.
  - [x] `git status` shows no `.venv/` or cache directories.

**Commit**: `chore: add review-agent package scaffold`

### Task 2: Error types
**Effort**: 1/5
**Objective**: Every error the slice raises, in `src/review_agent/errors.py`.

- [x] **Define** `ReviewAgentError(Exception)` and its subclasses, as listed for `errors.py` in the design's Component Structure: `ConfigError`, `RepositoryNotConfiguredError`, `TargetError`, `HostError`, `FindingError`, `RoundRecordError`, `CommandStartError`, `CommandTimedOutError`, `CommandOutputError`. Each takes a message; no other behavior. Task 29's command-level failure tests show that these reach the top-level handler.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 3: Pull-request URL parser
**Effort**: 1/5
**Objective**: `src/review_agent/target.py` with `PullRequestRef` and `parse_pull_request_url` (design D2, Data Flow step 1).

- [x] **`PullRequestRef`**: frozen dataclass with `host`, `owner`, `repository` (all `str`) and `number` (`int`).
- [x] **`parse_pull_request_url(url: str) -> PullRequestRef`**: one regular expression matched against the whole string (`re.fullmatch`), as D2 describes:
  - [x] Scheme `https`; host of letters, digits, `.` and `-`, beginning with a letter or digit; owner and repository of letters, digits, `.`, `_` and `-`; then `/pull/{digits}`; then nothing, or anything that begins with a character other than a digit (D2: anything after the number is ignored, so `/files`, a query, a fragment, `.diff` and `.patch` are all accepted).
  - [x] No match raises `TargetError` naming the input. The function raises nothing else; do not use `urllib.parse`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 4: Tests for the URL parser
**Effort**: 1/5

- [x] **`tests/test_target.py`**, parametrized:
  - [x] Accepted: a plain URL, and URLs ending in `/files`, a query, a `#discussion_r…` fragment, and `.diff`. Each gives the expected four fields, with `number` an `int`.
  - [x] Rejected with `TargetError`: an owner or repository containing a character outside the allowed set (for example `@` or a space), a host beginning with `-`, `https://[x/pull/1`, a non-`https` scheme, a URL with `/issues/` in place of `/pull/`, and a URL with no number.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add error types and pull-request URL parsing`

### Task 5: Configuration
**Effort**: 3/5
**Objective**: The `review_agent.config` package: the file's path, its models, loading it, and the repository lookup (design D3, D8 rows for `config.py`).

- [x] **Path**: a function `config_path() -> Path` returning `Path.home() / ".config" / "review-agent" / "config.toml"`. Nothing else in the code builds this path.
- [x] **Models** (Pydantic, `extra="forbid"`, one class per file):
  - [x] `RepositoryConfig`: `reviewers: list[str]`, required and non-empty; each entry non-empty with no whitespace.
  - [x] `Config`: `repositories`, a required mapping (no default, so a file without it is a validation error naming `repositories`) from the lowercased `host/owner/name` key to `RepositoryConfig`.
  - [x] A `mode="before"` validator on `repositories` checks the raw TOML value before the mapping is built, raising only `ValueError`: a value that is not a table (`isinstance(value, dict)` is false) names `repositories` and says it must be a table; a key that is not three non-empty parts separated by `/`, and two keys equal after lowercasing, each name the key or keys in TOML form (`repositories."{key}"`). Pydantic reports this location as `repositories` only, so the key must be in the message. The validator then returns the mapping with lowercased keys.
- [x] **`load_config(path: Path) -> Config`**: reads the file in binary mode, parses it with `tomllib`, then validates. Each failure is a `ConfigError` naming the path, per the D8 table:
  - [x] `OSError` (missing, unreadable, a directory).
  - [x] `UnicodeDecodeError` and `tomllib.TOMLDecodeError`, with the decoder's message.
  - [x] `pydantic.ValidationError`, naming each failing key in TOML form, for example `repositories."github.com/cli/cli".reviewers`, and including each error's message.
- [x] **`lookup_repository(config: Config, ref: PullRequestRef, path: Path) -> RepositoryConfig`**: finds the section by the lowercased `host/owner/repository` of `ref`. None found: `RepositoryNotConfiguredError` naming the file and the missing section as `repositories."{host}/{owner}/{repository}"`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 6: Tests for configuration
**Effort**: 2/5

- [x] **`tests/test_config.py`**, each case writing a real TOML file under `tmp_path`:
  - [x] A valid file with two repositories loads, and `Config.repositories` has both lowercased keys.
  - [x] `lookup_repository` finds a section whatever the case of the URL's owner and repository, and raises `RepositoryNotConfiguredError` naming the path and the section for an unconfigured repository.
  - [x] Each error from the design's functional criteria is a `ConfigError` whose message contains the file path and, where there is one, the key: missing file, a directory in place of the file, invalid TOML, bytes that are not UTF-8, no `repositories` table, `repositories = "x"`, `repositories` as an array, an unknown key, a malformed repository key, two keys equal after lowercasing (both keys named), missing `reviewers`, empty `reviewers`, an empty entry, an entry with whitespace.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add per-repository configuration loading`

### Task 7: Host port types and login matching
**Effort**: 1/5
**Objective**: The `review_agent.host.port` package (design API Contracts, "Host port"), and the one rule for comparing logins, which Tasks 9, 22 and 25 use.

- [x] **Frozen dataclasses**, one per file, with the fields and types the design lists: `Operator`, `PullRequest`, `ReviewThread` (including `comments_truncated: bool`), `ThreadComment`, `PullRequestComment`. `created_at` is a timezone-aware `datetime`.
- [x] **`PullRequestState`**: `StrEnum` with `OPEN`, `CLOSED`, `MERGED`.
- [x] **`HostPort`**: `Protocol` with the four methods in the design, each with a docstring.
- [x] **`src/review_agent/logins.py`** with `login_in(login: str | None, logins: Sequence[str]) -> bool`: true when `login` equals one of `logins` ignoring case (design D3, "Matching"); false for `None`.
- [x] **`tests/test_logins.py`**: `login_in` ignores case, is false for `None`, and is false for a login not in the list.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add host port types and login matching`

### Task 8: Round-record models
**Effort**: 2/5
**Objective**: The data half of the `review_agent.round_record` package (design D6, API Contracts).

- [x] **Constants and enums**: the marker `<!-- review-agent:round-record -->` defined once; `RoundState` and `Verdict` as `StrEnum`s with the values in D6.
- [x] **Models** (Pydantic, unknown keys ignored): `Round` and `RoundRecord` with the fields and types in D6. `schema_version` must equal 1. `started_at` and `review_submitted_at` use Pydantic's `AwareDatetime`, so a value without a timezone is a validation error, and an after-validator converts each to UTC, so a record always holds and writes UTC (D6).
- [x] **`RoundRecordLookup`**: frozen dataclass with `record`, `error`, `ignored_count`, as in API Contracts.
- [x] **Success criteria**:
  - [x] The four checks pass. Task 10 tests these models through the functions.

### Task 9: Round-record functions
**Effort**: 2/5
**Objective**: Render, parse and find, in the same package.

- [x] **`render_round_record(record) -> str`**: the marker as the first line, a summary built only from round numbers, states and verdict counts, then `record.model_dump_json()` in a fenced `json` block inside `<details>`.
- [x] **`parse_round_record(comment: PullRequestComment) -> RoundRecord`**: accepts `\r\n` line endings; takes the first fenced block after the `<details>` tag, whatever its info string; parses and validates it with `RoundRecord.model_validate_json`. A missing block, `json.JSONDecodeError` or `pydantic.ValidationError` is a `RoundRecordError` naming the comment's URL and saying to correct the JSON or delete the comment (D8 row; log first).
- [x] **`find_round_record(comments, operator) -> RoundRecordLookup`**:
  - [x] A record is a comment whose first non-blank line is the marker. A record is the operator's when `login_in(author_login, [operator.login])`. Records by another author are counted in `ignored_count`, not read.
  - [x] None by the operator: `record` and `error` both `None`. One: parse it. More than one: `error` is a `RoundRecordError` naming their URLs and saying to delete all but one.
  - [x] It catches the `RoundRecordError` from `parse_round_record` and returns it in `error`; this is the one handler D8 allows not to raise. Comment the catch with that reason.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 10: Tests for the round record
**Effort**: 2/5

- [x] **`tests/test_round_record.py`**, with comments built as `PullRequestComment` values and the operator as an `Operator`:
  - [x] `render_round_record` then `parse_round_record` returns an equal record, for a record with two rounds, every `RoundState`, every `Verdict`, and a `reason` containing a code fence. The rendered text before `<details>` does not contain the `reason`.
  - [x] A `started_at` given with a `+02:00` offset is rendered in UTC.
  - [x] The parser reads a body with CRLF line endings and one with extra text before and after the block.
  - [x] A record with an unknown key parses. Each of these is a `RoundRecordError` naming the comment's URL: `schema_version` 2; a `started_at` with no timezone; a marked comment with no fenced block.
  - [x] `find_round_record`: no marked comment; one by the operator; one by the operator whose login differs only in case; two by the operator (`error` names both URLs); one by the operator that does not parse (`error`, not raised); one by another author (ignored, `ignored_count` 1); one by the operator that mentions the marker below its first line (not a record).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add round-record format`

### Task 11: Command runner
**Effort**: 2/5
**Objective**: The `review_agent.process` package (design API Contracts, "Command runner"; D8 rows for `process.py`).

- [x] **`CommandResult`**: frozen dataclass with `returncode`, `stdout`, `stderr`.
- [x] **`CommandRunner`**: `Protocol` with exactly the `run` signature in the design (`argv`, keyword `timeout`, keyword `env`).
- [x] **`SubprocessCommandRunner`** implementing it with `subprocess.Popen` and `communicate(timeout=…)`:
  - [x] Starts the child with `stdin=subprocess.DEVNULL`, `start_new_session=True`, `env` passed unchanged (never merged; `None` inherits), and both streams piped as bytes.
  - [x] On `subprocess.TimeoutExpired`: kills the child's process group (`os.killpg` with `SIGKILL`), reaps the child with a second `communicate()` bounded by a short timeout held in a named constant, then raises `CommandTimedOutError` naming the program and the timeout. If that second call also times out (a grandchild in its own session can hold the pipes open), close the child's pipes, call `wait()`, and still raise `CommandTimedOutError`; a raw `subprocess.TimeoutExpired` never leaves the runner. Task 12 has a case for this.
  - [x] `OSError` while starting is a `CommandStartError` naming the program and the OS error.
  - [x] Decodes both streams as UTF-8 with `errors="strict"`; a `UnicodeDecodeError` is a `CommandOutputError` naming the program.
  - [x] Each of the three handlers logs with `logger.exception` before raising.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 12: Tests for the command runner
**Effort**: 2/5

- [x] **`tests/test_process.py`**, running real short-lived programs (`sys.executable -c …`):
  - [x] A program that does not exist raises `CommandStartError`.
  - [x] With `env` given, a variable set in the parent's environment is absent in the child.
  - [x] Timeout: the child starts a grandchild that sleeps for a long time, writes the grandchild's process id to a file under `tmp_path` at once, then sleeps itself past a timeout of 3 seconds. The run raises `CommandTimedOutError`. If the file does not exist, the test fails with a message saying the child never wrote it. The test then polls `os.kill(pid, 0)` every 0.1 seconds for at most 5 seconds until it raises `ProcessLookupError`, caught with a comment saying it means the process is gone (a killed process can linger until it is reaped). Reaching the bound fails the test.
  - [x] Timeout with held pipes: the child starts a grandchild in its own session (`start_new_session=True`) that inherits the child's stdout and sleeps, writes the grandchild's process id to a file under `tmp_path`, then sleeps past the timeout. The run still raises `CommandTimedOutError`, not `subprocess.TimeoutExpired`. The test kills the grandchild afterwards by the recorded process id.
  - [x] Output that is not UTF-8 raises `CommandOutputError`.
  - [x] A child that reads stdin gets end of file at once.
  - [x] A successful run returns its exit code, stdout and stderr.
- [x] **Success criteria**:
  - [x] The four checks pass, and the timeout test finishes within its bound.

**Commit**: `feat: add subprocess command runner`

### Task 13: Replaying command runner for tests
**Effort**: 2/5
**Objective**: The test double that every `GitHubHost` and command test uses (design Implementation Notes, "Testing").

- [x] **`ReplayingCommandRunner`** in `tests/support/replaying_runner.py`, with `tests/support/__init__.py`. Tests import it as `from tests.support.replaying_runner import ReplayingCommandRunner`, which works because Task 1 set pytest's `pythonpath = ["."]` and `tests/` is a package. It implements `CommandRunner` and:
  - [x] Is built from an ordered list of expected calls. Each holds the expected `argv`, and either a `CommandResult` to return or an exception to raise (`CommandStartError`, `CommandTimedOutError`).
  - [x] Fails the test (raises `AssertionError` showing expected and actual) on an `argv` that does not match the next expected call, and on any call after the list is used up.
  - [x] Records each call's `argv`, `timeout` and `env`, so tests can assert them.
  - [x] Has a way to assert that every expected call was made.
- [x] **A runner that fails on any call** (the same class with an empty list serves).
- [x] **A helper that loads a fixture file** from `tests/fixtures/github/` by name.
- [x] **`tests/test_replaying_runner.py`**: a matching call returns its result; a mismatched `argv` and an extra call each fail; a configured exception is raised.
- [x] **Success criteria**:
  - [x] The four checks pass, including pyright resolving the `tests.support` import.

**Commit**: `test: add replaying command runner`

### Task 14: GraphQL queries and recorded fixtures
**Effort**: 3/5
**Objective**: The query texts, and real `gh` output recorded with them (design D4, Interfaces Required, Special Considerations).

- [x] **`src/review_agent/host/github_queries.py`**: four constants, `VIEWER_QUERY`, `PULL_REQUEST_QUERY`, `REVIEW_THREADS_QUERY` and `COMMENTS_QUERY`. The first three are exactly as D4 gives them. `COMMENTS_QUERY` is derived from D4's description: the threads query's variables and structure, with `comments(first: $pageSize, after: $cursor)` in place of `reviewThreads`, the same `pageInfo { hasNextPage endCursor }`, and `nodes { id author { login } body createdAt url }`.
  - Note: the variable list of `REVIEW_THREADS_QUERY` and `COMMENTS_QUERY` is wrapped onto its own line to stay within ruff's 88-character limit; the query is otherwise as D4 gives it.
- [x] **Mutation test** `tests/test_github_queries.py`: no query constant contains the word `mutation`.
- [x] **Record the fixtures** against `https://github.com/cli/cli/pull/15081` with `gh api graphql --hostname=github.com`. Pass the query text from the code, never a hand-copied one: `-f query="$(uv run python -c 'from review_agent.host.github_queries import REVIEW_THREADS_QUERY; print(REVIEW_THREADS_QUERY)')"`, with the constant changed for each query. Use `-f` for `owner`, `name`, `cursor` and `-F` for `number`, `pageSize`. Save each call's stdout as `gh` printed it in `tests/fixtures/github/`:
  - [x] `viewer.json`.
  - [x] `pull-request.json`.
  - [x] `threads.json`: the threads query at `pageSize=100`, the page size the command uses (one page, all threads, `hasNextPage` false). Tasks 27 and 29 replay it.
  - [x] `threads-page-1.json` and `threads-page-2.json`: the threads query at `pageSize=4`, the second call passing the first page's `endCursor`. Task 19 replays them.
  - [x] `comments.json`: the comments query at `pageSize=100` (this pull request has none, so the page is empty).
  - [x] `pull-request-not-found.json` and `pull-request-not-found.stderr.txt`: the pull-request query for number `99999999`. Note its exit code in a comment in the test that uses it.
- [x] **`tests/fixtures/gh-version.txt`**: the output of `gh --version`.
- [x] **After saving, replace the recorder's login** with `operator-login` wherever it appears in the saved files. This is the only change made to them.
- [x] **Compare with the queries**: every thread node has `id`, `isResolved`, `isOutdated`, `path`, `line` and `comments` with `pageInfo.hasNextPage`; every thread comment has `author`, `body`, `createdAt` and `url` (no `id`; the threads query does not ask for it); the pull request has the six fields of `PULL_REQUEST_QUERY`; `threads.json` holds 6 threads and the two pages hold 4 and 2, with 2 unresolved in each case; the not-found response has `"pullRequest": null` and an `errors` array.
- [x] **Success criteria**:
  - [x] `grep -ri "$(gh api user --jq .login)" tests/fixtures` prints nothing.
  - [x] The four checks pass.

If a recorded shape differs from the comparison above, write a `BLOCKED:` line under this task naming the difference, and stop; the design is corrected before Task 15.

**Commit**: `test: add GraphQL queries and recorded gh fixtures`

### Task 15: GraphQL response models
**Effort**: 2/5
**Objective**: The `review_agent.host.github_responses` package: Pydantic models of the four responses, written against the fixtures from Task 14.

- [x] **One model per object shape**:
  - [x] Envelopes for each query, with `data` and an optional `errors` list of objects with `message`.
  - [x] Repository, with `pullRequest` optional (`None` in the not-found response).
  - [x] Pull request, with `state` typed as `PullRequestState`, so an unknown value fails validation.
  - [x] Connection page info with `hasNextPage` and an optional `endCursor` (null at the end of a list), and a separate inner page info with `hasNextPage` only, for each thread's `comments`.
  - [x] Thread node, with `line` optional.
  - [x] Two comment nodes: a thread comment (`author`, `body`, `createdAt`, `url`) and a top-level comment (the same plus `id`).
  - [x] Author with `login`, optional wherever it appears (`None` for a deleted user); viewer with `login`.
- [x] **`tests/test_github_responses.py`**: each fixture file from Task 14 validates against its model; `pull-request.json` with `state` changed to `UNKNOWN` (in the test, not on disk) fails validation.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add GraphQL response models`

### Task 16: `GitHubHost` call layer
**Effort**: 2/5
**Objective**: The part of `src/review_agent/host/github.py` that runs one `gh` call and reads its response (design D4).

- [x] **Constants** in `github.py`: `PAGE_SIZE = 100`, `MAX_PAGES = 10`, `GH_TIMEOUT_SECONDS = 60`.
  - Note: github.py was written whole in this commit, including paging (Task 18) and the four reads (Task 20); the commits for Tasks 19 and 21 add their tests.
- [x] **Constructor**: `GitHubHost(runner: CommandRunner, page_size: int)`.
- [x] **Argument lists**: `gh api graphql --hostname={host}` as one argument; `-f` for `owner`, `name`, `query`, `cursor`; `-F` for `number` and `pageSize` only; `cursor` omitted when there is none.
- [x] **Environment**: every call passes `env` = a copy of `os.environ` with `GH_PROMPT_DISABLED`, `GH_NO_UPDATE_NOTIFIER` and `NO_COLOR` set to `1`, and `timeout=GH_TIMEOUT_SECONDS`.
- [x] **Reading a response**, in the order D4 gives: a non-empty `errors` array (any exit code) is a `HostError` with each error's `message`; else a non-zero exit is a `HostError` with `gh`'s stderr and the read's name; else stdout that is not JSON or fails validation is a `HostError` with the decoder's or validator's message (log first). `CommandStartError` and `CommandTimedOutError` are not caught.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 17: Tests for the call layer
**Effort**: 2/5

- [x] **`tests/test_github_calls.py`**, through `ReplayingCommandRunner`:
  - [x] `HostError`, with its message asserted, for: `errors` with exit 0; `errors` with a non-zero exit (the not-found fixture, carrying GitHub's message); a non-zero exit with no JSON; stdout that is not JSON.
  - [x] `CommandStartError` and `CommandTimedOutError` from the runner pass through unchanged.
  - [x] The argument list for a repository named `2048` passes owner, name, query and cursor with `-f`, number and page size with `-F`, and `--hostname=github.com` as one argument.
  - [x] The recorded `env` is the parent's variables plus the three `gh` variables set to `1`, and `timeout` is `GH_TIMEOUT_SECONDS`.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add gh call layer for the GitHub host`

### Task 18: Paging
**Effort**: 2/5
**Objective**: Paged list reads in `GitHubHost` (design D4, "Lists" and "Page bound").

- [x] **One paging function** used by both list reads: the first call passes no cursor; while `hasNextPage` is true, the next call passes the page's `endCursor`; nodes are joined in order.
- [x] **Bound**: at most `MAX_PAGES` calls; a tenth page reporting a further page is a `HostError` naming the read and the bound.
- [x] **A page with `hasNextPage` true and a null `endCursor`** is a `HostError` naming the read. It is never re-read from the start.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 19: Tests for paging, and the load test
**Effort**: 2/5

- [x] **`tests/test_github_paging.py`**, through `ReplayingCommandRunner`:
  - [x] The threads fixtures at page size 4: two calls, the second with the first page's cursor, 6 threads in order.
  - [x] A tenth page reporting a further page, and a page with `hasNextPage` true and a null `endCursor`, each give a `HostError` naming the read.
- [x] **Load test** `tests/load/test_github_paging_load.py`, with `tests/load/__init__.py`: generated thread pages, each `PAGE_SIZE` threads, `MAX_PAGES` of them with the last reporting no further page. Assert the read makes exactly `MAX_PAGES` calls and finishes within a time bound defined as a constant in the test.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add bounded paging to the GitHub host`

### Task 20: The four reads and the mapping to port types
**Effort**: 2/5
**Objective**: The `HostPort` methods of `GitHubHost`, with the mapping in `src/review_agent/host/github_mapping.py` so each file stays near 300 lines.

- [x] **`github_mapping.py`**: functions that turn response models into port types: `Operator(host, login)`; `PullRequest` with `author_login` `None` when there is no author; `ReviewThread` with `comments_truncated` from the inner `pageInfo.hasNextPage`; `ThreadComment`; `PullRequestComment`.
- [x] **The four methods** of `HostPort` on `GitHubHost`, each using the call layer, paging where the read is a list, and the mapping. They never return raw JSON or response models.
- [x] **`pullRequest` null with no `errors` array** is a `HostError` naming the read and the pull request, before any mapping.
- [x] **Success criteria**:
  - [x] The four checks pass.
  - [x] `github.py` and `github_mapping.py` are each near 300 lines or fewer.

### Task 21: Tests for the four reads
**Effort**: 2/5

- [x] **`tests/test_github_host.py`**, through `ReplayingCommandRunner`:
  - [x] Each read on the recorded fixtures returns the expected port values, and every `created_at` is timezone-aware.
  - [x] Hand-written responses, labelled as such in the test and not stored in `tests/fixtures/`: a comment and a pull request with no author (`author_login` is `None`); a thread whose comments report a further page (`comments_truncated` is set); a comments page that holds comments; `pullRequest` null with no `errors` (`HostError`).
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add GitHub host reads`

### Task 22: Finding selection
**Effort**: 2/5
**Objective**: The `review_agent.findings` package (design D5, API Contracts).

- [x] **`Finding`**: frozen dataclass carrying what D5 lists (thread id, path, line, outdated flag, first comment's URL, the comments, `answered`) and, per comment, `trusted`. Use a small frozen dataclass for a comment with its `trusted` flag.
- [x] **`FindingSelection`**: `findings` and `excluded` (the excluded unresolved threads).
- [x] **`select_findings(threads, reviewers, operator)`**, with the signature in API Contracts:
  - [x] Resolved threads are dropped.
  - [x] An unresolved thread with no comments is a `FindingError` naming the thread's id.
  - [x] An unresolved thread whose first comment's author is allowed is a finding; a finding with `comments_truncated` is a `FindingError` naming its first comment's URL.
  - [x] Every other unresolved thread is excluded, truncated or not.
  - [x] `answered`: the last comment's author is the operator. `trusted`: the author is allowed or is the operator. Both use `login_in`.
- [x] **`unanswered_findings(selection)`**: the findings that are not answered.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 23: Tests for finding selection
**Effort**: 2/5

- [x] **`tests/test_findings.py`**, with threads built from the values in the recorded threads fixture where they fit:
  - [x] A resolved thread is neither a finding nor excluded.
  - [x] An unresolved thread by an allowed reviewer is a finding; one by another author and one by a deleted author (`None`) are excluded.
  - [x] An outdated unresolved thread is a finding with the flag set.
  - [x] A finding whose last comment is the operator's is `answered`, and `unanswered_findings` leaves it out.
  - [x] A comment by neither a reviewer nor the operator is not `trusted`.
  - [x] A truncated would-be finding and an unresolved thread with no comments each raise `FindingError`; a truncated resolved thread and a truncated excluded thread do not.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add finding selection`

### Task 24: Escaping and the review state
**Effort**: 1/5
**Objective**: `escape_control_characters` in `src/review_agent/findings_report.py` (design D7), and the `ReviewState` value the report reads.

- [x] **`escape_control_characters(text: str) -> str`**: turns `\r\n` and a lone `\r` into `\n`, then replaces every character D7 lists (C0 and C1 controls except newline and tab, U+202A to U+202E, U+2066 to U+2069, U+2028, U+2029) with plain ASCII text: a backslash, `x` and two hex digits for a character below U+0100 (ESC becomes `\x1b`), and a backslash, `u` and four hex digits otherwise (U+202E becomes a backslash followed by `u202e`).
  - Note: findings_report.py was committed whole here, including the Task 25 report functions; Task 26's commit adds their tests.
- [x] **`src/review_agent/review_state.py`** with the frozen dataclass `ReviewState` holding the fields in the design's Data Flow. `read_review_state` follows in Task 27.
- [x] **`tests/test_escape.py`**, parametrized: every range end D7 lists is escaped (U+0000, U+001F, U+007F, U+0080, U+009F, U+202A, U+202E, U+2066, U+2069, U+2028, U+2029); newline, tab, `a`, `é` and `→` are kept unchanged; CRLF and a lone CR become newlines.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add terminal escaping and review state`

### Task 25: Report text
**Effort**: 3/5
**Objective**: `render_findings_report(state: ReviewState) -> str` in `findings_report.py`, built from one helper function per section so each stays near 50 lines (design "Command output").

- [x] **Helpers**: the header block, the round-record lines, the `Findings` and `Left out` summary, and one finding with its comments. `render_findings_report` joins them.
- [x] **Every string from the host** passes through `escape_control_characters` (the list in D7).
- [x] **Details**:
  - [x] `(deleted user)` for an author of `None`: in comment headings, on the `Left out` line, and on the `Author` line.
  - [x] A finding with no line prints its path alone, without `:`.
  - [x] State printed lower case; `(not the operator)` when `login_in` says the author is not the operator.
  - [x] `Round record` is `none`, one line per round (the fields listed under the output block), or `error: {message}`.
  - [x] `Ignored` printed only when the count is not zero.
  - [x] Every comment of every finding printed in full; excluded threads only counted and listed by author on the `Left out` line, their content not printed.
  - [x] The marks `[outdated]`, `[answered by the operator]` and `[not given to the worker]`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 26: Tests for the report
**Effort**: 2/5

- [x] **`tests/test_findings_report.py`**, building `ReviewState` values directly:
  - [x] A comment body with an ESC sequence and one with U+202E print escaped; a CRLF body prints as plain lines.
  - [x] The `Ignored` line appears for a count of 1 and not for 0.
  - [x] A lookup with an error prints `Round record  error: {message}`; a record with rounds prints one line per round.
  - [x] A deleted author prints as `(deleted user)` in a comment heading, on the `Left out` line and on the `Author` line; a finding with no line prints its path alone.
  - [x] One state with an outdated finding, an answered finding, a finding with an untrusted comment, and an excluded thread: each mark appears on the right finding; every comment body of every finding appears in full; the `Left out` line shows the count and the excluded author; the excluded thread's body does not appear.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add findings report text`

### Task 27: `read_review_state`
**Effort**: 2/5
**Objective**: The read sequence in `review_state.py` (design Data Flow).

- [x] **`read_review_state(url, config_path, host) -> ReviewState`**: the seven steps of Data Flow, in order. Steps 1 to 3 make no host call. It imports nothing from `cli.py` or Typer.
- [x] **`tests/test_review_state.py`**, with a `GitHubHost` over `ReplayingCommandRunner` and a config file under `tmp_path`:
  - [x] On the recorded fixtures (`threads.json` at page size 100), the state holds the operator, the pull request, no round record and 2 findings.
  - [x] An invalid URL, a missing config file and an unconfigured repository each raise their error with a runner that fails on any call, so no host call was made.
- [x] **Success criteria**:
  - [x] The four checks pass.

**Commit**: `feat: add review state read sequence`

### Task 28: The `findings` command
**Effort**: 3/5
**Objective**: The callback, logging, error boundary and command in `cli.py` (design D1, D8).

- [x] **Callback**:
  - Note: the log formatter is its own module, src/review_agent/log_formatter.py (one class per file). Pydantic validation errors and gh stderr are joined onto one line (src/review_agent/validation_message.py) so the error: line is always the last line of stderr; round_record's parse catches only ValidationError, since model_validate_json reports bad JSON as a ValidationError.
  - [x] Reconfigures `sys.stdout` and `sys.stderr` to UTF-8.
  - [x] Sets up logging on the `review_agent` logger, not the root. A module-level variable in `cli.py` holds the handler the callback added; on each call the callback removes that handler if set, then adds a new `StreamHandler` bound to the current `sys.stderr` at `ERROR` and stores it.
  - [x] The handler's formatter is a `logging.Formatter` subclass whose `format` returns `{logger name}: {message}` built from the record and never appends `exc_info` or `stack_info`, passed through `escape_control_characters`. The base class's `format` would append the traceback that `logger.exception` attaches.
  - [x] Puts a `CommandRunner` in `ctx.obj`: the one already there, else a new `SubprocessCommandRunner`.
- [x] **Top-level handler** (the process boundary, D8): a context manager `report_errors()` in `cli.py` that the body of each command runs inside, so it applies both under the console script and under `CliRunner`. It catches `ReviewAgentError`, prints `error: {escaped message}` to stderr and raises `typer.Exit(1)`; it catches `BrokenPipeError`, points `sys.stdout` at `os.devnull` and raises `typer.Exit(1)`. Nothing else is caught.
- [x] **`findings` command**: inside `report_errors()`, takes the URL; builds `GitHubHost(ctx.obj, PAGE_SIZE)`; calls `read_review_state` with `config_path()`; prints `render_findings_report` with `typer.echo`; when the lookup holds an error, raises it after printing.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 29: Tests for the command
**Effort**: 3/5

- [x] **`tests/test_cli.py`**, invoking `findings <url>` through `CliRunner.invoke(app, args, obj=runner)` with `HOME` set to `tmp_path` and a config file written there:
  - [x] Full output on the recorded fixtures (`viewer.json`, `pull-request.json`, `comments.json`, `threads.json`): exit 0; the header, `Findings: 2` and both findings' paths.
  - [x] `findings not-a-url`: exit 1 and an `error:` line.
  - [x] Unconfigured repository, with a runner that fails on any call: exit 1, and the last line of stderr is `error:` naming the file and the section.
  - [x] No configuration file: exit 1 and an `error:` line naming the path.
  - [x] Host failures, each giving exit 1 with the `error:` line as the last line of stderr: the not-found fixture (GitHub's message); a hand-written non-zero exit whose stderr says `gh` is not signed in (that text in the line); `CommandStartError` and `CommandTimedOutError` from the runner (the line says which).
  - [x] A round record that cannot be read (a hand-written comments page): the findings on stdout, `Round record  error:` in them, and exit 1.
  - [x] A host response that fails validation and contains an ESC character: stderr contains no raw ESC and no `Traceback`.
  - [x] Two failing invocations in one test: each prints its log line exactly once.
  - [x] `--help` lists the `findings` command.
- [x] **`report_errors()` test**: a block that raises `BrokenPipeError` ends with `typer.Exit` code 1 and leaves `sys.stdout` pointing at `os.devnull` (restore `sys.stdout` in the test's teardown).
- [x] **Import test** `tests/test_imports.py`: in a fresh interpreter (`subprocess` with `sys.executable -c`), importing `review_agent.review_state`, `.config`, `.target`, `.process`, `.host.port`, `.host.github`, `.findings` and `.round_record` leaves `typer` and `review_agent.cli` out of `sys.modules`.
- [x] **Success criteria**:
  - [x] The four checks pass.

### Task 30: Verification walkthrough
**Effort**: 2/5
**Objective**: Run the design's Verification Walkthrough against github.com. This task changes no code; it shares the commit after it with Tasks 28 and 29.

The walkthrough uses the real `~/.config/review-agent/config.toml` (`gh` needs the real `HOME`). Every file it writes there begins with the line `# written by the slice 100 walkthrough`. The "step 3 file" is that line followed by:

```toml
[repositories."github.com/cli/cli"]
reviewers = ["copilot-pull-request-reviewer"]
```

- [x] **Before step 2**:
  - Result 20261123: neither config.toml nor the backup existed; nothing was moved.
  - [x] If `~/.config/review-agent/config.toml.before-slice-100` exists, an earlier run was interrupted. If `config.toml` is absent or begins with the walkthrough line, run the cleanup step now; otherwise write a `BLOCKED:` line saying both files exist and stop without touching either.
  - [x] If `config.toml` exists and begins with the walkthrough line, it is left over from an interrupted run that had no file to back up: delete it. Otherwise, if `config.toml` exists, move it to `config.toml.before-slice-100`.
- [x] **Step 1**: the four checks, `uv run review-agent --help`, and `uv tool install --reinstall . && review-agent --help`. Both helps list `findings`.
  - Result: four checks pass (152 tests); both helps list findings.
- [x] **Step 2**, with no configuration file: `findings` on `https://github.com/cli/cli/pull/15081` is refused, stderr ends with an `error:` line naming the path, exit 1.
  - Result: "error: cannot read configuration ~/.config/review-agent/config.toml: [Errno 2] No such file or directory: ...", exit 1.
- [x] **Step 3**: write the step 3 file (create `~/.config/review-agent/` if needed).
- [x] **Step 4**: `findings` on pull request 15081 shows `Operator` with the operator's login and `Round record  none`. Compare its findings with an independent read of the pull request, a query written in this step and not taken from `github_queries.py`: `gh api graphql -f query='{ repository(owner: "cli", name: "cli") { pullRequest(number: 15081) { reviewThreads(first: 100) { nodes { isResolved path comments(first: 1) { nodes { author { login } } } } } } } }'`. The `Findings:` count equals the number of threads with `isResolved` false whose first comment's author is `copilot-pull-request-reviewer`, and each such thread's `path` appears in the output. Record the paths under this step. (The design recorded 2 on 20261122: `pkg/cmd/event/shared/hint.go` and `pkg/cmd/run/view/hint.go`.)
  - Result: Operator operator-login on github.com, Round record none, Findings: 2. Independent query: 2 unresolved Copilot threads, paths pkg/cmd/event/shared/hint.go and pkg/cmd/run/view/hint.go, both in the output.
- [x] **Step 5**: write the step 3 file with `reviewers = ["octocat"]` (a login with no threads on this pull request). `Findings: 0`, and a `Left out:` line lists `copilot-pull-request-reviewer`.
  - Result: Findings: 0; "Left out: 2 unresolved threads started by: copilot-pull-request-reviewer".
- [x] **Step 6**: write the step 3 file. `findings` on `https://github.com/astral-sh/uv/pull/1` is refused naming `repositories."github.com/astral-sh/uv"`, exit 1.
  - Result: error naming repositories."github.com/astral-sh/uv", exit 1.
- [x] **Step 7**: write the step 3 file without the `reviewers` line. `findings` on pull request 15081 gives an error naming `repositories."github.com/cli/cli".reviewers`.
  - Result: error naming repositories."github.com/cli/cli".reviewers ("Field required"), exit 1.
- [x] **Step 8**: write the step 3 file. `findings` on `https://github.com/cli/cli/pull/99999999` gives `error:` with GitHub's message, exit 1.
  - Result: "error: pull request failed: Could not resolve to a PullRequest with the number of 99999999.", exit 1.
- [x] **Step 9** (deferred by the Project Manager, 20261123; not yet run): find one of the operator's own pull requests with an unresolved review thread started by `copilot-pull-request-reviewer` (`gh search prs --author @me`, then the independent query from step 4, with the candidate's owner, name and number, on each candidate). Add its repository to the file with `reviewers = ["copilot-pull-request-reviewer"]` and run `findings` on it: exit 0 and at least one finding.
  - Deferred by the Project Manager on 20261123, to run when one exists: no pull request by the operator has an unresolved review thread started by copilot-pull-request-reviewer. Checked all 15 returned by gh search prs --author @me with the step 4 query; every count was 0.
- [x] **Cleanup**: if `config.toml` exists and does not begin with the walkthrough line, write a `BLOCKED:` line and stop without touching anything. Otherwise delete `config.toml` if it exists, then move `config.toml.before-slice-100` back to `config.toml` if it exists.
  - Result: config.toml (the walkthrough file) deleted, and the review-agent directory the walkthrough created removed; no backup existed.

If any step's result differs from the design, write a `BLOCKED:` line under the step with the command and its output, run the cleanup step, and go on to the commit below. Before writing any output into this file, replace the operator's login with `operator-login`; this file is committed and the repository becomes public. If the operator has no pull request with an unresolved Copilot review thread, do the same under step 9.

- [x] **Success criteria** (step 9 deferred by the Project Manager, 20261123):
  - [x] Every step gave the result stated above, except step 9, which is deferred and not yet run.
  - [x] After cleanup, `~/.config/review-agent/config.toml` is in the state it was in before step 2, and `config.toml.before-slice-100` does not exist.

**Commit**: `feat: add findings command` (Tasks 28 to 30. Make this commit even when the walkthrough ends at a `BLOCKED:` line, so the tested code and the notes are committed together.)
