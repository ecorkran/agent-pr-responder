---
docType: review
layer: project
reviewType: slice
slice: project-scaffold-and-findings
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/slices/100-slice.project-scaffold-and-findings.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261122
dateUpdated: 20261122
reviewedSha: d68351928735d5caaf70e7926733ab1fd749a65a
reviewedBlob: 4c44f17d55d5ce1c30873caca1a5ab82131396e6
reviewedBlobCurrent: false
revision_number: 2
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 28
injected:
  - key: input
    path: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
    chars: 41714
    sha256: bd79276f735e5f44708310b18a6c78406cdd950b47c443c0ca9b9a22583b3617
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 10971
    sha256: 7959eb6c08e35d707d66f986a015f04a4122240d32040de5f2ec223a30016c4a
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "project-documents/user/notes/100-squadron-interfaces.review-agent.md"
  - "project-documents/ai-project-guide/project-guides/lint/python/ruff.toml"
  - "project-documents/ai-project-guide/project-guides/lint/python/required"
  - "project-documents/ai-project-guide/project-guides/rules/python.md"
  - "project-documents/ai-project-guide/project-guides/templates/slice-design.md"
  - ".gitignore"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/core/process_runner.py"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/core/subprocess_text.py"
  - "project-documents/user/project-guides/000-concept.review-agent.md"
  - "project-documents/user/reviews/100-review.slice.project-scaffold-and-findings.md"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/codehost/github_cli.py"
  - "project-documents/ai-project-guide/project-guides/rules/testing.md"
  - "/Users/manta/source/repos/manta/squadron/.venv/lib/python3.13/site-packages/typer/main.py"
searches:
  - "list_files project-documents/user/**/* in ."
  - "list_files * in ."
  - "list_files project-documents/ai-project-guide/project-guides/lint/**/* in ."
  - "list_files {pyproject.toml,LICENSE*,.gitignore,src/**,tests/**,README*,uv.lock} in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {pyproject.toml,src/squadron/**/process*.py,src/squadron/**/*runner*.py} in /Users/manta/source/repos/manta/squadron"
  - "grep (?i)typer|typing|^requires-python|^version|^name|pydantic|dependencies in /Users/manta/source/repos/manta/squadron/pyproject.toml"
  - "grep (?i)(NFR|latency|throughput|performance|MIT|licen[cs]e|sub-?second|per second|seconds|timeout|budget) in /Users/manta/source/repos/manta/agent-kit/project-documents/user"
  - "grep (?i)(NFR|latency|throughput|non-functional|performance|licen[cs]e|MIT\\b|seconds|minutes|per hour|budget|cost cap|timeout) in /Users/manta/source/repos/manta/agent-kit/project-documents/user/project-guides"
  - "grep (?i)(NFR|latency|throughput|non-functional|licen[cs]e|MIT\\b|cost cap|timeout|\\bmeasure\\b|dry.run) in /Users/manta/source/repos/manta/agent-kit/project-documents/user/reviews/100-review.arch.review-loop.md"
  - "grep (-F|-f|--hostname|graphql|errors|hasNextPage|endCursor|first:|\\\"api\\\") in /Users/manta/source/repos/manta/squadron/src/squadron/codehost"
  - "grep _GH_ENV|GH_PROMPT|GH_NO_UPDATE|NO_COLOR|GH_PAGER|GH_FORCE_TTY|HOST_COMMAND_TIMEOUT_SECONDS\\s*[:=]|_GH_AUTH_EXIT_CODE\\s*[:=] in /Users/manta/source/repos/manta/squadron/src/squadron/codehost"
  - "grep copilot-pull-request-reviewer|\"__typename\"\\s*:\\s*\"Bot\"|isOutdated in /Users/manta/source/repos/manta/squadron"
  - "grep (?i)(costUsd|usageByModel|revision_number|telemetry|dateUpdated) in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide"
  - "grep ^Version:\\s*\\S+ in /Users/manta/source/repos/manta/squadron/.venv/lib/python3.13/site-packages"
sectionsInDocument: 33
sectionsCovered: 33
effort: xhigh
turns: 29
promptTokens: 1306639
cachedTokens: 1123090
cacheWriteTokens: 183525
completionTokens: 153768
durationSeconds: 677.5
costUsd: 0.442637
costBasis: provider
runId: run-20261123-p456-7b005091
squadronVersion: 0.24.37
findings:
  - id: F001
    severity: concern
    category: testability
    summary: "Command tests have no seam for the replaying runner"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:114"
  - id: F002
    severity: concern
    category: verification
    summary: "The recorded fixtures use a different query from production, and several production queries are never recorded"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:87"
  - id: F003
    severity: concern
    category: under-specification
    summary: "The pull-request and viewer queries are unspecified, and optional fields are typed as required"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:197"
  - id: F004
    severity: concern
    category: testing
    summary: "The \"thread with a missing author\" fixture has no stated source"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:396"
  - id: F005
    severity: concern
    category: architecture
    summary: "Resolved threads come back partial, against the architecture's \"every review thread in full\""
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:206"
  - id: F006
    severity: concern
    category: integration
    summary: "`review_id` cannot express \"newer than\" for slice 103"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:232"
  - id: F007
    severity: concern
    category: integration
    summary: "Slice 103 expects a list of repositories that the configuration API does not provide"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:367"
  - id: F008
    severity: concern
    category: correctness
    summary: "The runner does not kill the child's process group on timeout"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:290"
  - id: F009
    severity: concern
    category: error-handling
    summary: "A missing working directory is reported as a missing program"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:254"
  - id: F010
    severity: concern
    category: correctness
    summary: "A replaced environment without `PATH` can fail to find `gh`, `git` and the worker"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:291"
  - id: F011
    severity: concern
    category: error-handling
    summary: "Output decoding and stdout encoding are unspecified"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:249"
  - id: F012
    severity: concern
    category: correctness
    summary: "`gh` runs with prompts and stdin uncontrolled"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:292"
  - id: F013
    severity: concern
    category: correctness
    summary: "The round record's \"first fenced block\" rule can read the wrong block"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:228"
  - id: F014
    severity: concern
    category: testability
    summary: "Logging is configured in a callback that runs on every invocation"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:260"
  - id: F015
    severity: concern
    category: proportionality
    summary: "The design is far heavier than the plan's effort for this slice"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - id: F016
    severity: concern
    category: conventions
    summary: "\"Exception to one class per file\" departs from the project rule"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:267"
  - id: F017
    severity: note
    category: documentation
    summary: "Squadron's `ProcessRunner` does not have the shape the design describes"
    location: "/Users/manta/source/repos/manta/squadron/src/squadron/core/process_runner.py:73-98"
  - id: F018
    severity: note
    category: error-handling
    summary: "A broken stdout pipe does not exit silently"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:261"
  - id: F019
    severity: note
    category: security
    summary: "Escaping does not cover bidirectional overrides or line separators"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:241"
  - id: F020
    severity: note
    category: security
    summary: "The leading-dash and `@` reasoning in D2 is incomplete"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:150"
  - id: F021
    severity: note
    category: conventions
    summary: "Module labels and dependencies do not match behavior"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:110"
  - id: F022
    severity: note
    category: conventions
    summary: "The frontmatter has a future date and telemetry keys the convention does not define"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:13"
  - id: F023
    severity: note
    category: correctness
    summary: "A marked operator comment that discusses the marker blocks the command"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:227"
  - id: F024
    severity: note
    category: scope
    summary: "The measure rule for records without an end is a decision the architecture leaves open"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:236"
  - id: F025
    severity: pass
    category: dependencies
    summary: "The Typer callback reasoning matches Typer's code"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:144"
  - id: F026
    severity: pass
    category: architecture
    summary: "Refusal before any host call matches the architecture"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:122"
  - id: F027
    severity: pass
    category: scope
    summary: "The four host reads match the plan"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:59"
  - id: F028
    severity: pass
    category: architecture
    summary: "The `gh` calls use GraphQL, `--hostname` on every call, and the `-F`/`-f` split"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:175"
  - id: F029
    severity: pass
    category: conventions
    summary: "Scaffold items and the lint baseline exist as cited"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:56"
  - id: F030
    severity: pass
    category: architecture
    summary: "The round record's location and author match the architecture"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:225"
---

# Review: slice — slice 100

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] Command tests have no seam for the replaying runner

Line 114 says tests "replace gh with a CommandRunner", and line 407 requires `findings <url>` tests "with a replaying CommandRunner" and "a runner that fails on any call". But line 100 has `cli.py` build the `GitHubHost` itself, and nothing says how the command receives a runner: a parameter, a Typer context object, a factory, or a monkeypatch target. Criterion 407 cannot be implemented as written, and the no-network rule at line 499 cannot be enforced. Fix: name the seam in D1 or the component table.

### [CONCERN] The recorded fixtures use a different query from production, and several production queries are never recorded

Line 87 says the threads query was run "with `first: 4`" to get two pages. Production uses `first: 100` (line 182), and the comments query uses `first: 100` (line 197), which the design never ran. Line 499 says the replaying runner "fails on any other" argument list, so a fixture recorded with `first: 4` replays only if production sends `first: 4`. No recording is named for the top-level comments query or the viewer and pull-request queries (lines 84–89, 396), yet the round-record read (lines 125, 227) depends on the comments query. Fix: record the production query text. If a two-page read needs more than 100 threads, name a pull request that has them, or make the page size a parameter and say so. Record the other queries as well.

### [CONCERN] The pull-request and viewer queries are unspecified, and optional fields are typed as required

Line 197 calls the operator and pull-request reads "single queries" but gives no text or field list. The port types need `title`, `url`, `state`, `head_ref` and `head_sha` (lines 305–306). GraphQL reports the state as `OPEN`, `CLOSED` or `MERGED`, and line 306 lists lowercase values with no mapping. `PullRequest.author_login` (line 306) and `ThreadComment.author_login` (line 308) are typed as plain strings, but line 207 says a deleted author gives `None`, and a pull request's author is nullable too. Fix: write both queries, state the enum mapping, and type the optional fields as optional.

### [CONCERN] The "thread with a missing author" fixture has no stated source

Criterion 396 requires a recorded fixture with "a thread with a missing author", and line 504 allows only the recorder's login to change. The recorded pull request (line 459) has six threads, all started by Copilot, and the design never says any comment on it has a null author. The case must come from a named pull request that has one, or it is synthetic, which line 504 forbids. Fix: name the source, or move the case to a hand-written test labelled as such.

### [CONCERN] Resolved threads come back partial, against the architecture's "every review thread in full"

Architecture line 34 requires "every review thread in full (thread id, resolved or not, each comment and its author)", and the port contract at line 59 says "every comment". Line 206 exempts resolved threads from the 100-comment check, and criterion 397 requires that such a thread "is read without error". The port therefore returns a thread whose comments stop at 100, with no marker. The check's scope is also inconsistent in the other direction. Line 204 makes any unresolved thread over 100 comments a `HostError`, including a human thread that `findings` only counts (lines 214–215), so one long thread stops the whole command. Fix: mark a truncated thread in the port type. Limit the failure to findings, where `answered` (line 218) needs the last comment.

### [CONCERN] `review_id` cannot express "newer than" for slice 103

Line 232 defines `review_id` (the review answered) without giving a type. Line 367 says slice 103 uses it, and architecture line 40 has the watcher look for reviews "newer than the review named in the round record". A GraphQL node id is opaque and has no order, and the design does not say whether 103 compares `submittedAt` (which needs a second read) or a database id. The format is being fixed here (line 224), so the type and the comparison belong here. Fix: specify the type and source, and how 103 orders reviews.

### [CONCERN] Slice 103 expects a list of repositories that the configuration API does not provide

Line 367 says 103 uses "the configuration as the list of repositories to poll". Line 102 provides "loading it, and looking up a repository's section", and line 365 lists only "load_config and the repository lookup" for 101. Nothing in this slice returns all sections. Fix: name the accessor (for example a `repositories` mapping keyed by the normalized identity) and state that it is part of the provided interface.

### [CONCERN] The runner does not kill the child's process group on timeout

Line 290 defines the timeout behavior, and D8 (line 255) maps `TimeoutExpired`, but nothing says what happens to the child. `subprocess.run` kills only the direct child. Squadron's runner starts each child in its own session and kills the whole group on timeout, because `git submodule` spawns clones that otherwise hang (`/Users/manta/source/repos/manta/squadron/src/squadron/core/process_runner.py:104-110`, `:142`, `:157-160`). Slice 101 runs the worker, which runs shell tools, through this contract, and line 292 says the signature is fixed now. Fix: specify `start_new_session=True` and a group kill in `process.py`, with a test that a grandchild dies on timeout.

### [CONCERN] A missing working directory is reported as a missing program

Line 254 maps any `OSError` from starting the command to `CommandStartError` "naming the program and the OS error". CPython raises `FileNotFoundError` for a missing `cwd` as well as for a missing executable. Squadron's runner separates the two by checking the directory (`/Users/manta/source/repos/manta/squadron/src/squadron/core/process_runner.py:144-153`, citing squadron#112). Slice 101 passes `cwd` for `git` and the worker (line 365), so a deleted worktree would be reported as "could not start git". Fix: check `cwd` on that path and raise a distinct error that names the directory.

### [CONCERN] A replaced environment without `PATH` can fail to find `gh`, `git` and the worker

Line 291 says `env`, when given, is the child's whole environment and "is never merged". On POSIX, CPython searches for the executable in the `PATH` of the environment it is given, so a replaced environment without `PATH` may not find `gh` (for example under `/opt/homebrew/bin`) or `git`. The failure then surfaces as a start error. Squadron's runner records the same hazard: "a replaced environment loses PATH and HOME, which gh needs" (`/Users/manta/source/repos/manta/squadron/src/squadron/core/process_runner.py:122-123`). The architecture says the worker gets no host credential (architecture line 37), but the design does not say which variables a built environment keeps. Fix: list the variables the environment builder must keep, and say whether the runner adds any.

### [CONCERN] Output decoding and stdout encoding are unspecified

The D8 table (lines 249–257) has no row for decoding child output, and line 290 gives no encoding. Squadron once failed on an em dash in a diff because `subprocess` decoded with the locale codec, and it now pins UTF-8 with `errors="replace"` (`/Users/manta/source/repos/manta/squadron/src/squadron/core/subprocess_text.py:3-8`, `:25`). A `UnicodeDecodeError` from `gh` output is not in the table, so it would become a traceback. The `replace` choice would also be a silent fallback under the project's rules. Fix: pin UTF-8, map decode failures to a named error with a row in D8, and state the stdout encoding `typer.echo` uses for host text.

### [CONCERN] `gh` runs with prompts and stdin uncontrolled

Line 292 says `gh` in this slice passes "argv and timeout only", so each call inherits the operator's environment and stdin. Squadron sets `GH_PROMPT_DISABLED=1`, `GH_NO_UPDATE_NOTIFIER=1` and `NO_COLOR=1` on every `gh` call, and says why: "a wedged prompt blocks forever, and an update banner or colour codes land in output this module parses" (`/Users/manta/source/repos/manta/squadron/src/squadron/codehost/github_cli.py:92-98`, call at `:555-562`). Without these, a prompt waits for the 60-second timeout and the operator sees a timeout, not the prompt. Fix: pass the same variables and close stdin for `gh`, and say so in D4.

### [CONCERN] The round record's "first fenced block" rule can read the wrong block

Line 228 takes "the first fenced block after the marker" as the record. The body is the marker, then "a short readable summary", then the JSON (line 226). The summary's content is not specified. Line 229 has the record carry a `reason`, which is free text, and line 242 treats `reason` as host text, which can contain a code fence, for example from a check's output. A fence in the summary would be parsed as the record, the operator's own comment would fail, and line 229 would stop the command until a person edits it. Fix: take the fence inside `<details>`, or state that the summary never contains a fence and that `render_round_record` escapes one.

### [CONCERN] Logging is configured in a callback that runs on every invocation

Line 260 says the callback "configures it once". Typer runs the callback on every invocation, and the test runner calls the app many times in one process. A handler added to the root logger on each call keeps its earlier stream and accumulates. Later tests can then see duplicate lines or write to a closed stream, and the "`error:` is the last line of stderr" assertion (line 407) can fail for reasons unrelated to the code. Fix: state that the setup replaces its own handler and binds the stream on each call, and that the test fixture resets the root logger.

### [CONCERN] The design is far heavier than the plan's effort for this slice

The plan gives slice 100 effort 2/5 (`project-documents/user/architecture/100-slices.review-loop.md:16`). The design has eight decisions, thirteen modules (lines 98–112), a seven-row error table, thirty success criteria and a nine-step walkthrough. Cut or defer:
- Line 235, "Changing the model": a rule for changing a record that slice 102 has not yet written. Move it to 102.
- `--verbose` (line 144, line 260, the last bullet of 407): the architecture and plan do not ask for it. The callback is needed for Typer (D1), but the option and its traceback branch are not.
- `cwd`, `env` and `stdin` in `CommandRunner` (lines 277–287): this slice does not use them (line 292). Fix the environment semantics now (line 291). The three parameters can wait for 101, which adds them with the tests that need them. The design's reason for adding them now (the fake changes once) is weaker than the cost of carrying unused parameters.
- Line 506, "The repository folder is still `agent-kit`": a repository note, not a design decision.

Keep the load test. `rules/python.md:57` requires it for network paths.

### [CONCERN] "Exception to one class per file" departs from the project rule

Line 267 declares an "exception to one class per file" for the value types in `host/port.py`, `host/github_responses.py`, `round_record.py`, `config.py` and `findings.py`. The project rule says "One class per file for models/services; group related tiny utilities" (`project-documents/ai-project-guide/project-guides/rules/python.md:34`). A slice design cannot grant an exception to a project rule. Either conform, or raise the deviation with the PM to change the rule.

### [NOTE] Squadron's `ProcessRunner` does not have the shape the design describes

Line 293 says Squadron's `ProcessRunner` "has this shape". Squadron's `cwd` is a required keyword (`cwd: str | None`, line 80). It has a `replace_env` flag (line 84) that its merge-by-default behavior depends on, returns `ProcessResult` rather than `CommandResult`, and raises its own exception types. Not importing it still holds (architecture line 87), but the sentence should describe the real differences so that slice 101 does not copy the wrong default.

### [NOTE] A broken stdout pipe does not exit silently

Line 261 says a `BrokenPipeError` on stdout exits 1 "with no message". CPython flushes stdout again at exit, and when the pipe is closed that flush fails and prints "Exception ignored … BrokenPipeError" to stderr. The Python documentation's SIGPIPE note gives the fix: point stdout at `/dev/null` before returning. Either state that recipe or drop "with no message".

### [NOTE] Escaping does not cover bidirectional overrides or line separators

D7 escapes C0 and C1 controls only. Bidirectional overrides (U+202A–U+202E, U+2066–U+2069) and U+2028/U+2029 pass through, so a comment can change how a path or login displays without any control sequence. This is display spoofing rather than a control sequence, so it may be out of scope. The design should say so, since line 503 calls review text untrusted.

### [NOTE] The leading-dash and `@` reasoning in D2 is incomplete

The regex permits a leading `-` in the host, and the host is passed as a separate argument after `--hostname` (line 174), where it may be taken as an option. The stated rule covers only `@`. The design sends owner and name with `-f` (line 175), and Squadron's comment says `-f` values beginning with `@` are also read from a file (`/Users/manta/source/repos/manta/squadron/src/squadron/codehost/github_cli.py:607-609`). I could not run `gh` to settle which flag reads files. Fix: require the host to start with a letter or digit, pass `--hostname=<host>` as one argument, and verify the `@` claim.

### [NOTE] Module labels and dependencies do not match behavior

`round_record.py` is labelled "No I/O" (line 110), but the D8 table has it call `logger.exception` (line 257), and line 260 says every handler does so. `escape_control_characters` is in `findings_report.py` (line 112), yet the top-level handler and the log formatter in `cli.py` apply it (lines 242, 260–261), so the error path depends on a report module. Fix: say "no I/O other than logging", and move the escape into a small text module that both can import.

### [NOTE] The frontmatter has a future date and telemetry keys the convention does not define

`dateUpdated: 20261123` is a day after today's date, 2026-11-22. Lines 15–28 hold telemetry keys. `project-documents/ai-project-guide/file-naming-conventions.md:52` defines only `revision_number` for slice designs. Either the tooling owns these keys and the convention should list them, or they should be removed from the document.

### [NOTE] A marked operator comment that discusses the marker blocks the command

Any top-level comment by the operator that contains the marker string, for example a reply explaining the format, is treated as a round record. If it does not parse, line 228 makes it a `RoundRecordError` and the command stops. Fix: require the marker as the first line of the body.

### [NOTE] The measure rule for records without an end is a decision the architecture leaves open

Line 236 says a record with no value for "how the pull request ended" "is a pull request that has not ended, and the measure counts it that way." The architecture defines the measure as "the share of reviewed pull requests that reached a person" (architecture line 81) and leaves what passes to the PM (line 114). How an unended pull request counts is part of the measure, and this slice should not set it. Fix: remove the sentence and leave it to slice 104, or mark it `pending-pm` as the template requires.

### [PASS] The Typer callback reasoning matches Typer's code

Typer's `get_command` builds a group when there is a callback or more than one command, a single command when there is exactly one, and raises otherwise (`/Users/manta/source/repos/manta/squadron/.venv/lib/python3.13/site-packages/typer/main.py:1171-1206`). Squadron depends on `typer>=0.12.0` (`/Users/manta/source/repos/manta/squadron/pyproject.toml:24`), so D1's "no new package" holds.

### [PASS] Refusal before any host call matches the architecture

Data flow step 3 refuses an unconfigured repository before the first host call, as architecture line 54 requires.

### [PASS] The four host reads match the plan

The reads match plan entry 100 (`project-documents/user/architecture/100-slices.review-loop.md:16`). The plan's notes (line 33) assign submitted reviews to 102 and check status to 104, as the design says at line 67.

### [PASS] The `gh` calls use GraphQL, `--hostname` on every call, and the `-F`/`-f` split

Squadron's `_graphql` sends every variable with `-F` (`/Users/manta/source/repos/manta/squadron/src/squadron/codehost/github_cli.py:500-503`), which causes the digits failure at line 89. The design's `-f` for strings corrects this. Squadron also appends `--hostname` to every call (`:554`), and it reads in-band GraphQL errors even on exit 0 (`:516-519`), as the design does.

### [PASS] Scaffold items and the lint baseline exist as cited

The repository's `.gitignore` holds only `.context-forge.local.toml`, so the four ignore entries are needed. The lint baseline exists at `project-documents/ai-project-guide/project-guides/lint/python/ruff.toml`, and `rules/python.md:58-67` gives the pyright block. MIT is decided in the concept (`project-documents/user/project-guides/000-concept.review-agent.md:99`).

### [PASS] The round record's location and author match the architecture

One marked top-level comment, owned by the operator, matches architecture subsystem 7 (architecture line 39).

### Run Digest

- Response length: 28369 chars
- Response is newline-free: no
- Tool calls made: 28
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 29
- Tokens — prompt / cached / cache write / completion / reasoning: 1306639 / 1123090 / 183525 / 153768 / not computed
- Duration: 677.5 s
- Cost: $0.44 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 30
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 30
- Finding-shaped matches — surviving validation: 30

## Resolution

Changes are in `project-documents/user/slices/100-slice.project-scaffold-and-findings.md`.

- **F001** (no seam for the replaying runner): changed. D1 names the seam: the callback uses the `CommandRunner` in the Typer context and creates the `subprocess` one only when there is none; tests pass theirs with `CliRunner.invoke(app, args, obj=runner)`.
- **F002** (fixtures use a different query): changed. Page size is now the `$pageSize` variable and a `GitHubHost` constructor argument, so the two-page fixture at size 4 is the production query text. The criterion lists a recording for each query: viewer, pull request, threads, top-level comments, not found. All four queries were run against `cli/cli` pull request 15081 on 20261122.
- **F003** (pull-request and viewer queries unspecified): changed. D4 gives both queries and the `PullRequestState` enum (`OPEN`, `CLOSED`, `MERGED`, printed in lower case). `author_login` is `str | None` on all three types, and `line` is `int | None`.
- **F004** (missing-author fixture has no source): changed. The case is a hand-written response in the test, labelled as such, and not a fixture. That pull request also has no top-level comments, so a page that holds comments is hand-written too.
- **F005** (resolved threads come back partial): changed. `ReviewThread` has `comments_truncated`; the host no longer raises. `select_findings` raises a new `FindingError` only for a truncated thread that would be a finding, and for an unresolved thread with no comments.
- **F006** (`review_id` cannot express "newer than"): changed. `review_id` is the GraphQL node id (`str`), and `review_submitted_at` is added. D6 says slice 103 orders reviews by `submittedAt`.
- **F007** (no list of repositories for slice 103): changed. `load_config` returns a `Config` whose `repositories` mapping is keyed by the lowercased `host/owner/name`; it is named under Provides for 103.
- **F008** (process group not killed on timeout): changed. The runner starts the child in its own session and kills the group on timeout; a test requires that a grandchild dies.
- **F009** (missing working directory reported as missing program): deferred to slice 101. `cwd` is removed from the runner in this slice (F015), so the case cannot occur here. The contract says slice 101 must add a distinct error naming the directory. Issue not filed: the repository has no GitHub remote.
- **F010** (replaced environment without `PATH`): changed. The contract says the runner adds no variable and that a caller building an environment from nothing must include `PATH`, and `HOME` for `gh` and `git`. In this slice `GitHubHost` passes the parent's whole environment plus three variables.
- **F011** (decoding and stdout encoding unspecified): changed. Child output is decoded as strict UTF-8; a failure is a new `CommandOutputError` with a row in D8. The callback reconfigures stdout and stderr to UTF-8.
- **F012** (`gh` prompts and stdin uncontrolled): changed. `GitHubHost` sets `GH_PROMPT_DISABLED`, `GH_NO_UPDATE_NOTIFIER` and `NO_COLOR` on every call, and the runner gives every child an empty stdin.
- **F013** ("first fenced block" can read the wrong block): changed. The parser takes the first fence after the `<details>` tag, and `render_round_record` builds the summary from numbers, states and counts only. A round-trip test with a fence in `reason` is required.
- **F014** (logging configured on every invocation): changed. The callback sets up the `review_agent` logger, removes its earlier handler and binds a new one to the current stderr. A test runs two failing invocations in one process.
- **F015** (heavier than the plan's effort): partly applied.
  - Removed `--verbose` and its traceback branch.
  - Removed `cwd` and `stdin` from `CommandRunner`.
  - Removed the note on the repository folder.
  - Kept `env`: F012 needs it in this slice.
  - Rejected moving "Changing the model" to slice 102: it is two sentences, and the reader that must ignore unknown keys is built here.
  - The other findings in this review added text, so the design is not shorter overall.
- **F016** (exception to one class per file): changed. The exception is removed. Each row of the module table that names more than one class is a package with one file per class.
- **F017** (Squadron's `ProcessRunner` shape misdescribed): changed. The sentence now states the differences: `env` merged unless `replace_env`, required `cwd`, its own result and exception types.
- **F018** (broken pipe does not exit silently): changed. The handler points stdout at `os.devnull` before it exits.
- **F019** (bidirectional overrides and line separators): changed. D7 escapes U+202A to U+202E, U+2066 to U+2069, U+2028 and U+2029, with a test.
- **F020** (leading dash and `@`): changed. The host must begin with a letter or digit and is passed as `--hostname={host}`. Checked with `gh` 2.102.0: only `-F` reads a value beginning with `@` from a file; `-f` sends it as text. D2 and Interfaces Required say so.
- **F021** (module labels and dependencies): partly applied. `round_record` is now "no I/O other than logging". Rejected moving the escape function to its own module: the previous review had it folded into `findings_report.py`, and `cli.py` imports that module in any case.
- **F022** (future date and telemetry keys): rejected, no change. Squadron writes these keys and the date; a date set to 20261122 in the last revision was restamped to 20261123 by the tooling. Listing the keys in `file-naming-conventions.md` is a change to the guide, for the Project Manager.
- **F023** (a comment that discusses the marker blocks the command): changed. A record is a comment whose first non-blank line is the marker; a test covers a mention further down.
- **F024** (measure rule for records without an end): changed. The sentence is removed; the rule is left to slice 104.
- **F025** (pass, Typer callback): no change.
- **F026** (pass, refusal before any host call): no change.
- **F027** (pass, four host reads): no change.
- **F028** (pass, GraphQL, `--hostname`, `-F`/`-f`): no change needed; the argument is now `--hostname={host}` (F020).
- **F029** (pass, scaffold and lint baseline): no change.
- **F030** (pass, round record's location and author): no change.
