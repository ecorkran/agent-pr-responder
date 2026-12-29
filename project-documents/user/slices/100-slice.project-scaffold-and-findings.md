---
docType: slice-design
slice: project-scaffold-and-findings
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies: []
interfaces:
- 101
- 102
- 103
- 104
dateCreated: 20261122
dateUpdated: 20261123
status: complete
turns: 94
promptTokens: 5990191
cachedTokens: 5711208
cacheWriteTokens: 278839
completionTokens: 86577
durationSeconds: 898.5
costUsd: 9.319917
usageRounds: 5
pricedRounds: 5
usageByModel:
  claude-fable-5-2:
    rounds: 5
    costUsd: 9.319917400000001
    completionTokens: 86577
revision_number: 3
---

# Slice Design: project-scaffold-and-findings

## Overview

This slice creates the `review-agent` Python package and its first command:

```
review-agent findings <pull-request-url>
```

The command prints who the operator is, the round record so far, and every finding in full. A finding is one unresolved review thread started by a reviewer the repository's configuration allows. The command refuses a repository that has no configuration section, and it writes nothing to the host.

Strategic context: `user/architecture/100-arch.review-loop.md`. This slice builds subsystems 1 (command line), 2 (configuration) and the reads of 3 (host port) that `findings` uses, and fixes the format of 7 (round record) so it can be read.

## Value

- **The person can see what the loop will see.** Before any model runs or anything is written, `findings` shows exactly which threads count, whose comments are in them, and which unresolved threads are left out because their author is not an allowed reviewer.
- **Reading the host is proven by itself.** The slice plan splits reading the host, running the model, and writing to the host so each is proven on real pull requests before the next is added. This is the first of the three.
- **Later slices get their foundations.** Slices 101 to 104 build on the package, the configuration loader, the host port, the finding model and the round-record format defined here.

## Technical Scope

**Included:**

- The package scaffold: `pyproject.toml`, `uv` lock file, `ruff` and strict `pyright` configuration, `pytest` with one smoke test, the `review-agent` console script, an MIT `LICENSE`, and `.gitignore` entries for `.venv/`, `__pycache__/`, `.pytest_cache/` and `.ruff_cache/`.
- Configuration: the file, its location, the per-repository section, the `reviewers` key, and the lookup that refuses an unconfigured repository.
- Parsing a pull-request URL into host, owner, repository and number.
- The host port interface and its GitHub implementation, for four reads: the operator, the pull request, the review threads with every comment, and the pull request's top-level comments (to find the round record).
- The finding model and the rule that selects findings from threads.
- The round-record format: the marker, the model, and the parse and render functions.
- One function that reads all of the above for a pull request (`read_review_state`), the `findings` command that calls it, and the command's text output.

**Excluded:**

- Every write to the host, the workspace, the worker, the checks and the own review (slices 101 and 102).
- Reading submitted reviews (slice 102) and reading check status (slice 104). The slice plan entry for 100 was changed with this design to name the four reads above, and its notes say which slice adds the other two.
- Configuration keys other than `reviewers`. Each later slice adds the keys it uses (D3).
- Pull-request targets other than a URL (D2).
- Machine-readable output from `findings`. Slice 101 uses the Python objects, not the printed text.
- The README, CI and a pre-commit hook (slice 106).
- Anything on GitHub Enterprise beyond passing the host name on every call. Only github.com is available to test against.

## Dependencies

### Prerequisites

- No other slice.
- On the machine: Python 3.12 or later, `uv`, and `gh` signed in to the pull request's host. Only `gh api graphql` with `--hostname`, `-f` and `-F` is used. It was run with `gh` 2.102.0 on 20261122.
- Python packages: `pydantic` and `typer`, pinned in `pyproject.toml`. Development: `ruff`, `pyright`, `pytest`.

### Interfaces Required

- **GitHub's GraphQL API through `gh api graphql`.** Run on 20261122 with `gh` 2.102.0 against `https://github.com/cli/cli/pull/15081`:
  - `reviewThreads.nodes` gives `id`, `isResolved`, `isOutdated`, `path`, `line`, and `comments.nodes` gives `id`, `author { login }`, `body`, `createdAt`, `url`.
  - Copilot's review comments have the author login `copilot-pull-request-reviewer` (type `Bot`, with no `[bot]` suffix in GraphQL).
  - The threads query in D4, run with `-F pageSize=4`, gave two pages (four threads with `hasNextPage` true, then two with it false) when the second call passed the first page's `endCursor` as `-f cursor=…`.
  - The pull-request query in D4 gave `state` as `MERGED`, and the viewer query gave `login`. This pull request has no top-level comments.
  - A `-F` value that begins with `@` is read from a file ("open /nonexistent/file: no such file or directory"). The same value passed with `-f` is sent as text.
  - A pull request that does not exist gives exit code 1, the response on stdout with `"pullRequest": null` and an `errors` array, and `gh: {message}` on stderr.
  - A repository name of digits passed with `-F` reaches GraphQL as a number and the query fails ("Could not coerce value 2048 to String").
- Nothing from Squadron. Squadron is first used in slice 101.

## Architecture

### Component Structure

The package is at the repository root: `src/review_agent/`, tests in `tests/`.

| Module | Responsibility |
|---|---|
| `cli.py` | The Typer application and its callback (D1: output encoding, logging setup, the command runner), the `findings` command, and the one top-level error handler. The command builds the `GitHubHost` from the runner in the Typer context, calls `read_review_state`, prints the report, and raises the round-record error when the state holds one (D6). |
| `errors.py` | `ReviewAgentError` and its subclasses: `ConfigError`, `RepositoryNotConfiguredError`, `TargetError`, `HostError`, `FindingError`, `RoundRecordError`, `CommandStartError`, `CommandTimedOutError`, `CommandOutputError`. |
| `config.py` | Pydantic models for the configuration file, the file's path, loading it, and looking up a repository's section. |
| `target.py` | `PullRequestRef` and `parse_pull_request_url`. No I/O. |
| `process.py` | `CommandRunner` protocol, `CommandResult`, and the `subprocess` implementation. |
| `host/port.py` | `HostPort` protocol and the host types: `Operator`, `PullRequest`, `PullRequestState`, `ReviewThread`, `ThreadComment`, `PullRequestComment`. |
| `host/github.py` | `GitHubHost`, the one implementation of `HostPort`. Builds `gh` argument lists, runs them through a `CommandRunner`, checks and validates the response, and returns the port's types. |
| `host/github_responses.py` | Pydantic models of the GraphQL responses. |
| `host/github_queries.py` | The GraphQL query texts. |
| `findings.py` | `Finding`, `FindingSelection`, `select_findings` and `unanswered_findings`. No I/O. |
| `round_record.py` | The marker, `RoundRecord` and its parts, `RoundRecordLookup`, `parse_round_record`, `render_round_record`, `find_round_record`. No I/O other than logging. |
| `review_state.py` | `ReviewState` and `read_review_state`: the sequence in Data Flow. Imports nothing from `cli.py` or Typer. |
| `findings_report.py` | Turns a `ReviewState` into the printed text, and holds `escape_control_characters` (D7). No I/O. |

A row that names more than one class (`config`, `process`, `host/port`, `host/github_responses`, `findings`, `round_record`) is a package of that name with one file per class and its functions in their own file, as the Python rules require. The package exports the names, so `from review_agent.round_record import RoundRecord` holds.

`cli.py` is the only module that builds a `GitHubHost`. Every other module takes a `HostPort` or plain values, so tests replace `gh` with a `CommandRunner` that replays recorded output.

### Data Flow

`read_review_state(url, config_path, host)` returns a `ReviewState`. Slice 101's `respond` calls the same function.

1. `parse_pull_request_url(url)` gives a `PullRequestRef(host, owner, repository, number)`. A string that is not a pull-request URL is a `TargetError`.
2. Load the configuration file at `config_path`. A missing or invalid file is a `ConfigError`.
3. Look up the section for the ref's host, owner and repository. No section: `RepositoryNotConfiguredError`. **Nothing has contacted the host up to this point.**
4. `host.identify_operator(ref.host)` gives the operator's login.
5. `host.read_pull_request(ref)` gives the pull request.
6. `host.read_comments(ref)` gives the top-level comments. `find_round_record(comments, operator)` gives a `RoundRecordLookup`: the round record or none, the error when the record cannot be read (D6), and the count of marked comments by other authors.
7. `host.read_review_threads(ref)` gives every review thread. `select_findings(threads, reviewers, operator)` gives the findings and the unresolved threads that were left out.

`ReviewState` holds the ref, the repository's section, the operator, the pull request, the round-record lookup and the selection.

`review-agent findings <url>` builds a `GitHubHost`, calls `read_review_state` with the configuration path from `config.py`, passes the result to `findings_report`, prints the text to stdout and exits 0. When the lookup holds an error, it prints the same report and then raises that error.

Any `ReviewAgentError` is caught once, in `cli.py`, printed to stderr as `error: {message}`, and the process exits 1.

### State Management

The slice keeps no state. It reads one file (the configuration) and the host, and writes to stdout and stderr only.

## Technical Decisions

### D1 — Command-line framework: Typer
Status: decided
- Typer, pinned. Squadron already depends on it, so from slice 101 it adds no new package, and later commands (`respond`, the watcher, the end rule, the report) fit it as subcommands.
- Rejected: `argparse`. No dependency, but more code per command for the same result, and Typer arrives with Squadron anyway.
- **The application has a callback** (`@app.callback()`). It sets stdout and stderr to UTF-8, sets up logging (D8) and puts the command runner in the Typer context. Typer needs a callback here. With no command and no callback it cannot build a program at all. With one command and no callback it makes that command the whole program, so `review-agent findings <url>` would read `findings` as the URL.
- **The command runner is the seam for tests.** The callback uses the `CommandRunner` already in the context (`ctx.obj`) and creates the `subprocess` one only when there is none. Tests of the command pass a replaying runner with `CliRunner.invoke(app, args, obj=runner)`; nothing is patched.
- The architecture's technology list names neither Typer nor `tomllib` (D3). It is silent on both; neither contradicts it.

### D2 — The pull request is named by its URL only
Status: decided
- `findings` takes one argument, a pull-request URL: `https://{host}/{owner}/{repository}/pull/{number}`, with anything after the number ignored (`/files`, a query, a `#discussion_r…` fragment).
- The parser is one regular expression matched against the whole string, so it raises nothing; no match is a `TargetError`. It accepts only letters, digits, `.`, `_` and `-` in the owner and the repository, and only letters, digits, `.` and `-` in the host, which must begin with a letter or a digit. No value passed to `gh` can therefore contain `@`, which begins a file name in a `-F` field, and the host cannot be read as an option.
- A URL names the host, owner, repository and number by itself. The repository can then be checked against the configuration before any call to the host, which keeps the architecture's rule that an unconfigured repository is never touched. It also needs no local clone, which matches the architecture: the person's working clone is never used.
- Rejected for this slice: a bare number or a branch. Those need a clone in the current directory and its remotes to find the repository. `owner/repo#number` was rejected because it does not name the host, and assuming github.com would be a silent default.
- The slice plan's notes were changed with this design to say that `<pr>` in every command is a pull-request URL.

### D3 — Configuration: one TOML file, one key in this slice
Status: decided
- **Location.** `~/.config/review-agent/config.toml`, as the architecture says. One function in `config.py` returns this path. `load_config` and `read_review_state` take the path as an argument, so tests pass their own; tests of the command set `HOME` to a temporary directory.
- **Shape.** One table per repository under `repositories`, keyed by `host/owner/name`:

  ```toml
  [repositories."github.com/cli/cli"]
  reviewers = ["copilot-pull-request-reviewer"]
  ```

- **Keys.** This slice defines `reviewers` only: a required, non-empty list of logins as GraphQL reports them. The architecture names more keys (setup command, checks, own review, re-review, round limit, merge, worker profile and model). Each is added by the slice that first uses it, when its shape is known. Defining them now would force a person to write values nothing reads.
- **Strictness.** Unknown keys are an error naming the key (`extra="forbid"`), so a typing mistake does not pass silently. A key that is not three non-empty parts separated by `/` is an error. A missing or empty `reviewers` is an error naming `repositories."{key}".reviewers`. There are no defaults.
- **Reviewer entries.** Each entry must be non-empty and contain no whitespace. Any other wrong login, such as one with a `[bot]` suffix, shows on the `Left out` line (D5).
- **Matching.** Host, owner and repository are compared lowercased, as GitHub treats them. Two sections that are the same after lowercasing are an error. Reviewer logins are compared lowercased too. `load_config` returns a `Config` whose `repositories` is a mapping from the lowercased `host/owner/name` to the section; it is every configured repository, which slice 103 polls.
- **Parsing.** `tomllib` from the standard library, then Pydantic.
- Rejected: YAML (needs a package; TOML is in the standard library) and one file per repository (more files for no gain).

### D4 — Host calls: `gh api graphql`, host named on every call
Status: decided
- Every read is `gh api graphql --hostname={host} …`, with the host and its option as one argument and the query text from `github_queries.py`.
- **No prompt, no banner, no colour.** `GitHubHost` passes `env` on every call: the parent's environment with `GH_PROMPT_DISABLED`, `GH_NO_UPDATE_NOTIFIER` and `NO_COLOR` set to `1`. The runner gives every child an empty stdin. A prompt would otherwise wait for the timeout, and a banner or colour codes would land in output that is parsed.
- **Fields.** `-f` (raw string) for `owner`, `name`, `query` and `cursor`. `-F` (typed) for `number` and `pageSize` only, which are `Int!` and are integers in the program.
- **Lists** are paged by `GitHubHost`, one `gh` call per page. The threads and the top-level comments are separate queries. Each declares `$cursor: String` and reads `pageInfo { hasNextPage endCursor }` on the list it pages. The first call passes no `cursor`; each later call passes the previous page's `endCursor`, while `hasNextPage` is true. Each page is checked and validated by itself, and the pages' nodes are joined in order.
- **Page size** is the `$pageSize` variable, so the query text is the same at any size. `GitHubHost` takes it as a constructor argument; `cli.py` passes `PAGE_SIZE = 100`, one constant in `host/github.py`. The two-page fixture is recorded and replayed at 4. The threads query, as run on 20261122:

  ```graphql
  query($owner: String!, $name: String!, $number: Int!, $pageSize: Int!, $cursor: String) {
    repository(owner: $owner, name: $name) {
      pullRequest(number: $number) {
        reviewThreads(first: $pageSize, after: $cursor) {
          pageInfo { hasNextPage endCursor }
          nodes {
            id isResolved isOutdated path line
            comments(first: 100) {
              pageInfo { hasNextPage }
              nodes { author { login } body createdAt url }
            }
          }
        }
      }
    }
  }
  ```

  The comments query has the same shape, with `comments(first: $pageSize, after: $cursor)` in place of `reviewThreads` and `nodes { id author { login } body createdAt url }`.
- **Single reads.** The operator is `query { viewer { login } }`. The pull request is:

  ```graphql
  query($owner: String!, $name: String!, $number: Int!) {
    repository(owner: $owner, name: $name) {
      pullRequest(number: $number) {
        url title state author { login } headRefName headRefOid
      }
    }
  }
  ```

  `state` is `OPEN`, `CLOSED` or `MERGED`. `PullRequestState` is a `StrEnum` with those three values, and the report prints it in lower case.
- **Page bound.** A list read makes at most `MAX_PAGES = 10` calls (1,000 threads or comments at the production page size), one constant in `host/github.py`. A tenth page that reports a further page is a `HostError` naming the read and the bound. `gh api --paginate` is not used because it has no page limit.
- **Reading a response,** in this order:
  1. When stdout parses as JSON and has a non-empty `errors` array, the call fails with a `HostError` whose message is the `message` of each error. This applies whatever the exit code is, because GraphQL can report an error with exit code 0.
  2. Otherwise a non-zero exit is a `HostError` carrying `gh`'s stderr and the read's name (not its query text).
  3. Otherwise stdout that is not JSON, or that does not validate against the model in `github_responses.py`, is a `HostError` that includes the decoder's or validator's message.
- `GitHubHost` returns the port's types, never raw JSON and never the response models.
- **Comments inside a thread** are read 100 at a time in the threads query. A thread whose comments report a further page is returned with `comments_truncated` set, so the port never passes off a part of a thread as the whole. `select_findings` decides what that means (D5).
- A comment or a pull request whose author no longer exists has no `author`; its login is `None` and it matches no reviewer. The report prints such an author as `(deleted user)`, in a comment's heading and in the `Left out` line.
- **Timeout.** `GitHubHost` passes `GH_TIMEOUT_SECONDS = 60`, one constant in `host/github.py`, on every call, so a list read is bounded by ten calls of 60 seconds.
- Rejected: Squadron's code-host layer (the architecture review removed it from the host port), and `gh pr view --json` (it does not return review threads, so GraphQL is needed regardless; one mechanism is simpler than two).

### D5 — What is a finding
Status: decided
- `select_findings(threads, reviewers, operator)` returns a `FindingSelection` with two lists:
  - `findings`: every thread that is not resolved and whose first comment's author is in `reviewers`.
  - `excluded`: every other unresolved thread. The command prints their count and their authors' logins, so a person can see what a `reviewers` entry would add. This is the main way a wrong login in the configuration is noticed.
- An outdated thread that is not resolved is still a finding; the output marks it.
- A finding needs every comment of its thread, because `answered` reads the last one. A thread that would be a finding and has `comments_truncated` set is a `FindingError` naming its first comment's URL: a thread with more than 100 comments is not one this tool should act on. A truncated thread that is resolved or excluded is not an error.
- An unresolved thread with no comments is a `FindingError` naming the thread's id. GitHub does not create one, and a finding is defined by its first comment.
- `Finding` carries the thread id, path, line (may be absent), outdated flag, the first comment's URL, every comment, and two derived values:
  - `answered`: the last comment's author is the operator. The architecture's step 4 leaves such threads out of a round; that filter is `unanswered_findings`, defined here and first called by slice 101. `findings` prints them and marks them.
  - per comment, `trusted`: the author is an allowed reviewer or the operator. Only trusted comments reach the worker (slice 101). `findings` prints every comment and marks the ones that are not trusted.
- The marks in the printed text are for the reader only. Code uses the fields.

### D6 — Round-record format
Status: decided
- Nothing writes a round record until slice 102, but this slice reads one, so the format is fixed here and the parse and render functions live in one module.
- **Where.** One top-level comment on the pull request, written by the operator, whose body's first non-blank line is the marker `<!-- review-agent:round-record -->`. A comment that only mentions the marker further down is not a record.
- **Body.** The marker, a short readable summary, then the record as JSON in a fenced `json` code block inside a `<details>` element. JSON strings cannot contain a raw newline, so no text inside the record can close the fence. `render_round_record` builds the summary from round numbers, states and verdict counts only, never from `reason` or other free text, so the summary holds no fence and no `<details>`.
- **Finding it.** `find_round_record(comments, operator)` looks only at comments that begin with the marker and whose author is the operator. None: no record. One: parse it. More than one: `RoundRecordError` naming their URLs. A marked comment by anyone else is ignored and counted; `findings` prints the count on its `Ignored` line.
- **Parsing.** Take the first fenced block after the `<details>` tag, whatever its info string and surrounding whitespace, parse it as JSON and validate it. A marked comment by the operator that does not parse or validate is a `RoundRecordError`, never "no record".
- **A record that cannot be read does not hide the findings.** `find_round_record` returns the `RoundRecordError` in its `RoundRecordLookup`, not by raising it. `findings` prints the whole report with `Round record  error: {message}`, then raises the error, so it also ends with the `error:` line and exit code 1. The message says what to do: delete all but one of the comments, or correct the JSON or delete the comment. review-agent never repairs a record; a person ends this state by editing or deleting the comment on GitHub.
- **Model** (unknown keys are ignored):
  - `RoundRecord`: `schema_version` (1; any other value is an error), `rounds` (list of `Round`, oldest first).
  - `Round`: `number`, `state`, `review_id` and `review_submitted_at` (the answered review's GraphQL node id, a `str`, and its `submittedAt`, a timezone-aware `datetime`; both absent when there was none), `head_before`, `head_after` (absent until pushed), `verdicts` (thread id to `Verdict`), `reason` (set on a hand-off), `started_at` (a timezone-aware `datetime` in UTC, written as ISO 8601).
  - `RoundState`: `started`, `finished`, `handed_to_person`.
  - `Verdict`: `fixed`, `rejected`, `needs_person`.
- **Newer than.** A node id has no order, so slice 103 orders reviews by `submittedAt`: a review is newer than the one in the record when its `submittedAt` is later than the last round's `review_submitted_at`. Both values come from the submitted-reviews read that slice 102 adds.
- **Changing the model.** Once slice 102 has written a record to a host, a field may be added to version 1 only as an optional field: older records read as having no value for it, and an older reader ignores it. Any other change needs a new `schema_version`, and the reader must go on reading every earlier version.
- "How the pull request ended" is added by slice 104 as an optional field of `RoundRecord`, under the rule above. Its values belong to slice 104's design, because they depend on the PM's answer on what "passes" means (architecture, Open 1).
- Rejected: JSON inside an HTML comment (hidden from readers, and text containing `-->` would end it early); a comment per round (the architecture says one comment).

### D7 — Text from the host is escaped before it is printed
Status: decided
- A terminal acts on control sequences, and review text is untrusted. `escape_control_characters` first turns `\r\n` and a lone `\r` into `\n`, then replaces every C0 and C1 control character (U+0000 to U+001F, U+007F to U+009F), except newline and tab, with a visible escape such as `\x1b`. The bidirectional controls (U+202A to U+202E, U+2066 to U+2069) and the line and paragraph separators (U+2028, U+2029) are escaped the same way, so a comment cannot change how a path or a login is displayed.
- `findings_report` applies it to every string that came from the host: comment bodies, paths, logins, titles, branch names, URLs, thread ids, and the round record's `review_id`, `reason` and head values. The top-level handler applies it to the error message, which can carry `gh`'s output, and the log formatter applies it to every record (D8).
- Output is written with `typer.echo`. The callback reconfigures stdout and stderr to UTF-8, so host text prints the same under any locale. Rich markup is never applied to host text.

### D8 — Failures: which exception becomes which error
Status: decided
- Each exception is caught in the module that does the I/O or the parsing, around the one call that raises it, and raised again as the named error with `from`.

  | Module | Caught | Raised |
  |---|---|---|
  | `config.py` | `OSError` reading the file (missing, unreadable, a directory) | `ConfigError` naming the path |
  | `config.py` | `UnicodeDecodeError`, `tomllib.TOMLDecodeError` | `ConfigError` naming the path, with the decoder's message |
  | `config.py` | `pydantic.ValidationError` | `ConfigError` naming the path and each failing key |
  | `process.py` | `OSError` starting the command (not on `PATH`, not executable) | `CommandStartError` naming the program and the OS error |
  | `process.py` | `subprocess.TimeoutExpired` | `CommandTimedOutError` naming the program and the timeout, after the child's process group is killed |
  | `process.py` | `UnicodeDecodeError` decoding the child's output | `CommandOutputError` naming the program |
  | `host/github.py` | `json.JSONDecodeError`, `pydantic.ValidationError` | `HostError` (D4) |
  | `round_record.py` | `json.JSONDecodeError`, `pydantic.ValidationError` | `RoundRecordError` naming the comment's URL |

- `CommandStartError`, `CommandTimedOutError` and `CommandOutputError` are `ReviewAgentError`s, so they reach the top-level handler from every caller of the runner (`gh` here, `git` and the worker in slice 101) with no further mapping.
- **Logging.** Each handler in the table calls `logger.exception` before it raises, as the project's exception rule requires. Logging is the standard library's. The callback in `cli.py` sets it up on the `review_agent` logger, not the root: it removes the handler it added on an earlier call and adds one bound to the current stderr, at `ERROR`. The callback runs on every invocation, and the tests invoke the application many times in one process, so there is always exactly one handler. Its formatter writes each record as one line, `{logger name}: {message}`, with no traceback, and passes the text through `escape_control_characters` (D7). A failure that was wrapped therefore shows as one log line followed by the `error:` line.
- **The top-level handler** in `cli.py` is the process boundary. Besides it, one handler does not raise: `find_round_record` catches the `RoundRecordError` from `parse_round_record` and returns it in the lookup, because `findings` raises it after printing (D6). The top-level handler catches `ReviewAgentError` (prints `error: {message}`, exit 1) and `BrokenPipeError` on stdout (the reader closed the pipe; it points stdout at `os.devnull`, as the Python documentation's note on SIGPIPE says, so the flush at exit prints nothing, and exits 1).
- Any other exception is a defect in review-agent and is not caught: it ends the process with its traceback.

### Patterns and Conventions

- **Frozen `@dataclass`** for values passed inside the program: `PullRequestRef`, `CommandResult`, the host port's types, `Finding`, `FindingSelection`, `RoundRecordLookup`, `ReviewState`. Pydantic is for what is parsed from outside.
- **One class per file,** as the Python rules require (see Component Structure).
- One exit code for errors (1). Typer's own usage errors keep its exit code (2).

## Implementation Details

### API Contracts

**Command runner:**

```python
class CommandRunner(Protocol):
    def run(
        self,
        argv: Sequence[str],
        *,
        timeout: float,
        env: Mapping[str, str] | None = None,
    ) -> CommandResult: ...
```

- `CommandResult`: `returncode`, `stdout`, `stderr`. Both streams are decoded as UTF-8, strictly; output that is not UTF-8 is a `CommandOutputError`, never replaced characters.
- Raises `CommandStartError` when the program cannot be started, and `CommandTimedOutError` when the timeout passes. Neither has an exit code, so neither is a `CommandResult`.
- **Timeout.** The child is started in its own session (`start_new_session=True`). On a timeout the runner kills the whole process group, so a process the child started does not outlive it.
- **stdin** is empty (`subprocess.DEVNULL`) for every child.
- `env`, when given, is the child's whole environment. It is never merged with the parent's, so a caller that builds an environment for the worker cannot pass on `GH_TOKEN` by accident. `None` means the child inherits the parent's environment. The runner adds no variable. The program is looked up on the `PATH` of the environment given, so a caller that builds one from nothing must include `PATH`, and `HOME` for `gh` and `git`.
- `cwd` and input on stdin are not parameters in this slice, which has no use for them. Slice 101 adds them for `git` and the worker; a working directory that does not exist must then be its own error naming the directory, not a `CommandStartError` (issue not filed: the repository has no GitHub remote).
- Squadron's `ProcessRunner` is not imported: the architecture allows Squadron in the worker module only. It also differs: its `env` is merged with the parent's unless `replace_env` is set, its `cwd` is required, and it has its own result and exception types.

**Host port (the reads in this slice):**

```python
class HostPort(Protocol):
    def identify_operator(self, host: str) -> Operator: ...
    def read_pull_request(self, ref: PullRequestRef) -> PullRequest: ...
    def read_review_threads(self, ref: PullRequestRef) -> list[ReviewThread]: ...
    def read_comments(self, ref: PullRequestRef) -> list[PullRequestComment]: ...
```

- `Operator`: `host`, `login`. From `viewer { login }`.
- `PullRequest`: `ref`, `url`, `title`, `state` (`PullRequestState`), `author_login` (`str | None`), `head_ref`, `head_sha`.
- `ReviewThread`: `id`, `is_resolved`, `is_outdated`, `path`, `line` (`int | None`), `comments`, `comments_truncated` (`bool`).
- `ThreadComment`: `author_login` (`str | None`), `body`, `created_at`, `url`.
- `PullRequestComment`: `id`, `author_login` (`str | None`), `body`, `created_at`, `url`.

Slice 101 adds what its refusals need (for example whether the operator can push to the branch). Slice 102 adds the writes and the submitted reviews. Slice 103 adds the read that lists the operator's open pull requests in a repository. Slice 104 adds check status and the listing its measure reads.

**Review state, findings and round record:**

```python
def read_review_state(url: str, config_path: Path, host: HostPort) -> ReviewState: ...

def select_findings(
    threads: Sequence[ReviewThread], reviewers: Sequence[str], operator: Operator
) -> FindingSelection: ...
def unanswered_findings(selection: FindingSelection) -> list[Finding]: ...

def find_round_record(
    comments: Sequence[PullRequestComment], operator: Operator
) -> RoundRecordLookup: ...
def parse_round_record(comment: PullRequestComment) -> RoundRecord: ...
def render_round_record(record: RoundRecord) -> str: ...
```

- `RoundRecordLookup`: `record` (`RoundRecord | None`), `error` (`RoundRecordError | None`), `ignored_count` (`int`). At most one of `record` and `error` is set.
- `parse_round_record` raises `RoundRecordError`. `render_round_record` returns the whole comment body.

**Command output** (stdout; layout may be adjusted during implementation, content may not):

```
Pull request  https://github.com/cli/cli/pull/15081  (open)
Title         {title}
Author        {login}  (not the operator)
Head          {branch} @ {sha}
Operator      {login} on github.com
Round record  none
Ignored       1 round-record comment by another author

Findings: 3   (unresolved threads started by: copilot-pull-request-reviewer)
Left out: 1 unresolved thread started by: {login}

[1] PRRT_kwDODKw3uc64kEVt  pkg/cmd/event/shared/hint.go:35
    https://github.com/cli/cli/pull/15081#discussion_r4603268588
    copilot-pull-request-reviewer  2026-11-17T17:25:16Z
        {comment body, in full, indented}
    {login}  {time}  [not given to the worker]
        {comment body}

[2] …  [outdated]  [answered by the operator]
```

- When a round record exists, `Round record` is followed by one line per round: number, state, review id, head before and after, the count of each verdict, and the reason when there is one.
- When the round record cannot be read, the line is `Round record  error: {message}` (D6).
- The `Ignored` line is printed only when the count is not zero.

## Integration Points

### Provides to Other Slices

- **101:** `read_review_state` and `ReviewState`; `load_config` and the repository lookup (it adds the setup, checks, own-review and worker keys); `HostPort` and `GitHubHost`; `CommandRunner` (it adds `cwd` and input on stdin for `git` and the worker process); `select_findings`, `unanswered_findings` and the `trusted` flag; `Verdict`.
- **102:** `render_round_record`, `find_round_record` and the record model; the host port to extend with writes.
- **103:** `Config.repositories` as the list of repositories to poll; the host port to extend with the pull-request listing; the round record's `review_submitted_at`.
- **104:** the round record as the source for the end rule and the measure.

The slice plan lists slices 103 and 104 as depending on 102. Their dependency on this slice is through 102, which depends on 101 and so on 100.

### Consumes from Other Slices

Nothing.

## Success Criteria

### Functional Requirements

- [ ] `review-agent findings <url>` on a configured repository prints the pull request, the operator's login, the round record (or `none`), and every finding with every comment in full.
- [ ] A thread is a finding only when it is unresolved and its first comment's author is in the repository's `reviewers`. Resolved threads are not printed. Unresolved threads by other authors are counted and their authors listed, and their content is not printed.
- [ ] A finding whose last comment is the operator's is marked as answered. An outdated finding is marked as outdated. A comment by someone who is neither an allowed reviewer nor the operator is marked as not given to the worker.
- [ ] A repository with no configuration section is refused with exit code 1 and a message naming the configuration file and the section that is missing. No `gh` command is run.
- [ ] A missing configuration file, a file that is not valid TOML, an unknown key, a malformed repository key, a missing or empty `reviewers`, and an invalid `reviewers` entry are each an error naming the file and, where there is one, the key.
- [ ] An argument that is not a pull-request URL is an error. URLs with a trailing path, query or fragment are accepted.
- [ ] A round-record comment by the operator is parsed and printed. Two such comments, or one that does not parse, are an error: the findings are still printed, the `Round record` line carries the error, and the command ends with the `error:` line, which says what to do, and exit code 1. A marked comment by another author is ignored and counted, and the count is printed.
- [ ] A `gh` failure (cannot be started, timed out, not signed in to the host, pull request not found) ends with exit code 1 and a message that says which. For a failure `gh` reports, the message is GitHub's or `gh`'s own text.
- [ ] A control character in text from the host is printed escaped, in the report, in the `error:` line and in log lines. A comment with CRLF line endings prints as plain lines.
- [ ] The command makes no write to the host: every `gh` call it can make is a GraphQL query, not a mutation.

### Technical Requirements

- [ ] `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` (strict, `src` and `tests`) and `uv run pytest` all pass with zero errors.
- [ ] `ruff` configuration includes the guide's baseline rule sets (`project-guides/lint/python/ruff.toml`); `pyproject.toml` has the guide's `[tool.pyright]` block.
- [ ] Direct dependencies are pinned in `pyproject.toml`, and `uv.lock` is committed.
- [ ] `GitHubHost` is tested against recorded real `gh api graphql` output kept in `tests/fixtures/`. Each is the output of the production query text: the viewer, the pull request, the threads read at page size 4 (two pages, with resolved and unresolved threads), the top-level comments, and the response for a pull request that does not exist.
- [ ] `GitHubHost` tests, through the replaying `CommandRunner`, cover: a response with `errors` and exit code 0; a response with `errors` and a non-zero exit; a non-zero exit with no JSON on stdout; stdout that is not JSON; a tenth page that reports a further page. Each asserts a `HostError` and its message. They also cover a comment and a pull request with no author, a thread whose comments have a further page (`comments_truncated` is set), a page of top-level comments that holds comments, and `CommandStartError` and `CommandTimedOutError` from the runner, which pass through unchanged. Where no recording has the case, the response is written by hand in the test and labelled as such; it is not a file in `tests/fixtures/`.
- [ ] A test asserts the environment `GitHubHost` passes: the parent's variables, with `GH_PROMPT_DISABLED`, `GH_NO_UPDATE_NOTIFIER` and `NO_COLOR` set.
- [ ] A load test in `tests/load/` reads `MAX_PAGES` full pages of threads through the replaying `CommandRunner` and asserts that the read makes exactly `MAX_PAGES` calls and finishes within a time bound set as a constant in the test.
- [ ] The `subprocess` runner is tested for: a program that does not exist (`CommandStartError`); `env` replacing the environment (a variable set in the parent is absent in the child); a timeout, after which a process the child started is no longer running; output that is not UTF-8 (`CommandOutputError`); and a child that reads stdin, which gets end of file.
- [ ] A test builds the argument list for a repository whose name is digits and asserts that owner, name, query and cursor are passed with `-f`, only the number and the page size with `-F`, and the host as `--hostname={host}`.
- [ ] `select_findings` is tested for: a resolved thread, an unresolved thread by an allowed reviewer, one by another author, one by a deleted author, an outdated one, an answered one, a comment that is not trusted, a truncated thread that would be a finding (`FindingError`), a truncated thread that is resolved and one that is excluded (no error), and an unresolved thread with no comments (`FindingError`).
- [ ] `find_round_record` is tested for: no marked comment, one by the operator, two by the operator, one by the operator that does not parse, one by another author (ignored and counted), and one by the operator that mentions the marker below its first line (not a record).
- [ ] `render_round_record` followed by `parse_round_record` returns the same record, including one whose `reason` contains a code fence, and the parser is tested on a body with CRLF line endings and with extra text around the block.
- [ ] The URL parser is tested for accepted URLs (trailing path, query, fragment) and rejected ones, including an owner or repository with a character outside the allowed set, a host that begins with `-`, and `https://[x/pull/1`.
- [ ] The configuration loader is tested with a real TOML file for each error in the functional list.
- [ ] `findings_report` is tested with a comment body containing an ESC sequence, with one containing U+202E, with a comment body with CRLF line endings, for the `Ignored` line, and for the `Round record  error:` line.
- [ ] Tests of the command invoke `findings <url>` through Typer's test runner, with a replaying `CommandRunner` passed as `obj` (D1), and cover: the full output on recorded data; an unconfigured repository, with a runner that fails on any call; a `ReviewAgentError` giving exit code 1 and the `error:` line as the last line of stderr; a round record that cannot be read, giving the findings on stdout and exit code 1; a host response that fails validation and contains an ESC character, after which stderr contains no raw ESC; and two failing invocations in one process, each printing its log line once.
- [ ] A test asserts that no query text in `github_queries.py` contains a mutation.
- [ ] Every public module, class and function has a docstring, checked by ruff's `D1` rules on `src`.
- [ ] No committed fixture contains the login of the person who recorded it. Before each commit that changes a fixture, `grep -ri "$(gh api user --jq .login)" tests/fixtures` prints nothing.

### Integration Requirements

- [ ] Slice 101 can import `review_state` and the configuration, target, host port, findings and round-record modules without importing `cli.py` or Typer.
- [ ] `uv tool install --reinstall .` (or `uv run review-agent`) gives a working `review-agent` command built from the current source.

### Verification Walkthrough

Run from the repository root. Verified on 20261123 with `gh` 2.102.0; results below are what each step printed then, with the operator's login shown as `operator-login`.

1. **Install and check the build.**

   ```bash
   uv sync
   uv run ruff check && uv run ruff format --check && uv run pyright && uv run pytest
   uv run review-agent --help
   uv tool install --reinstall . && review-agent --help
   ```

   Expected: all four checks pass (152 tests on 20261123), and both helps list the `findings` command.

2. **An unconfigured repository is refused.** With no file at `~/.config/review-agent/config.toml`:

   ```bash
   uv run review-agent findings https://github.com/cli/cli/pull/15081; echo "exit $?"
   ```

   Expected stderr, then `exit 1`:

   ```
   review_agent.config.load: cannot read {home}/.config/review-agent/config.toml
   error: cannot read configuration {home}/.config/review-agent/config.toml: [Errno 2] No such file or directory: '{home}/.config/review-agent/config.toml'
   ```

3. **Configure one repository.**

   ```bash
   mkdir -p ~/.config/review-agent
   ```

   Create `~/.config/review-agent/config.toml`:

   ```toml
   [repositories."github.com/cli/cli"]
   reviewers = ["copilot-pull-request-reviewer"]
   ```

4. **Read the findings.**

   ```bash
   uv run review-agent findings https://github.com/cli/cli/pull/15081
   ```

   Expected, exit 0 (comment bodies shortened here):

   ```
   Pull request  https://github.com/cli/cli/pull/15081  (merged)
   Title         Event streaming (11/11): Support check suite events and suggest them from `gh run view` and `gh run watch`
   Author        babakks  (not the operator)
   Head          babakks/event-check-suite @ 8a46b4ed8669cf886f27656ecc32210159c880cb
   Operator      operator-login on github.com
   Round record  none

   Findings: 2   (unresolved threads started by: copilot-pull-request-reviewer)

   [1] PRRT_kwDODKw3uc64kEVt  pkg/cmd/event/shared/hint.go:35
       https://github.com/cli/cli/pull/15081#discussion_r4603268588
       copilot-pull-request-reviewer  2026-11-17T17:25:16Z
           🛑 Requirement: Handle pending commit statuses separately
           …

   [2] PRRT_kwDODKw3uc64kEWr  pkg/cmd/run/view/hint.go:15
       https://github.com/cli/cli/pull/15081#discussion_r4603268686
       copilot-pull-request-reviewer  2026-11-17T17:25:16Z
           🛑 Requirement: Verify the run belongs to the suggested PR
           …
   ```

   Check the count against an independent read that does not use `github_queries.py`:

   ```bash
   gh api graphql -f query='{ repository(owner: "cli", name: "cli") { pullRequest(number: 15081) { reviewThreads(first: 100) { nodes { isResolved path comments(first: 1) { nodes { author { login } } } } } } } }' \
     --jq '.data.repository.pullRequest.reviewThreads.nodes[] | select(.isResolved==false and .comments.nodes[0].author.login=="copilot-pull-request-reviewer") | .path'
   ```

   Expected: the same two paths. The pull request is merged, so these counts should not change; any pull request with a Copilot review serves, with its own count.

5. **A reviewer that is not allowed is left out.** Change `reviewers` to `["octocat"]` and run step 4 again. Expected:

   ```
   Findings: 0   (unresolved threads started by: octocat)
   Left out: 2 unresolved threads started by: copilot-pull-request-reviewer
   ```

6. **Another repository is still refused.** Restore the file from step 3, then:

   ```bash
   uv run review-agent findings https://github.com/astral-sh/uv/pull/1; echo "exit $?"
   ```

   Expected, with no log line because no host call or file error happened:

   ```
   error: configuration {home}/.config/review-agent/config.toml has no section repositories."github.com/astral-sh/uv"
   exit 1
   ```

7. **A bad configuration names its key.** Remove the `reviewers` line and run step 4. Expected, exit 1:

   ```
   review_agent.config.load: invalid configuration {home}/.config/review-agent/config.toml
   error: configuration {home}/.config/review-agent/config.toml is invalid: repositories."github.com/cli/cli".reviewers: Field required
   ```

8. **A pull request that does not exist.** Restore the file from step 3, then:

   ```bash
   uv run review-agent findings https://github.com/cli/cli/pull/99999999; echo "exit $?"
   ```

   Expected:

   ```
   error: pull request failed: Could not resolve to a PullRequest with the number of 99999999.
   exit 1
   ```

9. **On one of your own pull requests** that has an unresolved Copilot review thread, add the repository to the configuration and run `findings`. Expected: exit 0 and at least one finding. Find a candidate with `gh search prs --author @me`, then the independent query from step 4 with its owner, name and number.

   Caveat: not yet run. On 20261123 none of the operator's pull requests had an unresolved Copilot thread. The Project Manager deferred this step until one does.

10. **Clean up.** Delete `~/.config/review-agent/config.toml`, or restore the file you had before step 2.

Reading a round record is proven by the tests, on a body made by `render_round_record`. It is first seen on a host when slice 102 writes one.

## Implementation Notes

### Development Approach

Suggested order:

1. Scaffold: `pyproject.toml`, lint and type configuration, a Typer application with its callback and no command yet, `LICENSE`, the `.gitignore` entries, and one smoke test that runs `--help` through Typer's test runner. The four checks pass.
2. `errors.py`, `target.py`, `config.py`, with tests.
3. `round_record.py`, with tests.
4. `process.py`, `host/port.py`, `host/github_queries.py`, `host/github_responses.py`, `host/github.py`. Record real `gh api graphql` output for the fixtures first, then write the models against it. Recording them repeats the checks listed under Interfaces Required; if a shape differs, the design is corrected before the models are written. The recorded outputs are committed under `tests/fixtures/`, with the output of `gh --version` in `tests/fixtures/gh-version.txt`.
5. `findings.py`, with tests on the recorded threads.
6. `review_state.py`, `findings_report.py` and the `findings` command, with the tests of the command.
7. The verification walkthrough against github.com.

Testing: the pure modules are tested directly with real data. `GitHubHost` and the command are tested through a `CommandRunner` that returns a recorded result for an expected argument list, fails on any other, and can raise `CommandStartError` and `CommandTimedOutError`. No test calls the network; the load test in `tests/load/` covers the paged reads with generated pages.

### Special Considerations

- **Review text is untrusted.** This slice only prints it, escaped (D7). The `trusted` flag is computed here so that slice 101 has one place that decides what the worker sees.
- **Recorded fixtures come from a public pull request.** Keep them as `gh` returned them, so the parser is tested on the real shape. One value is replaced: the login of the person who recorded them, in the `viewer` response and anywhere else it appears, becomes the placeholder `operator-login`. The repository will be public (slice 106). Cases the recorded pull request does not have, such as a missing author, are hand-written responses in the tests, not fixtures.
- **GitHub Enterprise is not tested.** The host name is passed on every call, and that is all this slice can claim.
