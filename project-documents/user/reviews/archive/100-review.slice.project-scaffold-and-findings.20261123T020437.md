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
reviewedSha: 8cb9291e82cc13a805471c011f80f670977bbe96
reviewedBlob: ba9b0e4a918c8b8a378c7a2becb45eab9a4c8717
reviewedBlobCurrent: false
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 23
injected:
  - key: input
    path: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
    chars: 25676
    sha256: bf3ccba939f011f60daba52f602cf7420788c460dc5d97d5796a6fb36c1837a8
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 10971
    sha256: 7959eb6c08e35d707d66f986a015f04a4122240d32040de5f2ec223a30016c4a
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "project-documents/ai-project-guide/project-guides/lint/python/ruff.toml"
  - "project-documents/user/notes/100-squadron-interfaces.review-agent.md"
  - "/Users/manta/source/repos/manta/squadron/pyproject.toml"
  - "project-documents/ai-project-guide/project-guides/rules/python.md"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/codehost/github_cli.py"
  - "project-documents/user/reviews/100-review.arch.review-loop.md"
  - "project-documents/ai-project-guide/project-guides/guide.ai-project.004-slice-design.md"
  - "project-documents/ai-project-guide/project-guides/templates/slice-design.md"
  - "/Users/manta/source/repos/manta/squadron/src/squadron/core/process_runner.py"
searches:
  - "list_files project-documents/user/**/* in ."
  - "list_files **/ruff.toml in ."
  - "list_files {pyproject.toml,src/**,tests/**,README.md,LICENSE,uv.lock} in ."
  - "grep tool\\.pyright|logger\\.exception|except Exception|pyright in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide"
  - "list_files **/pyproject.toml in /Users/manta/source/repos/manta/squadron"
  - "grep slurp|--hostname|--field|-F, --raw-field|Typed parameters|typed in /Users/manta/source/repos/manta/squadron/src/squadron/codehost"
  - "grep paginate|slurp|\"-F\"|\"-f\"|--field|--raw-field|api\", \"graphql|HOST_COMMAND_TIMEOUT_SECONDS =|class ProcessTimedOutError|class ProcessNotFoundError in /Users/manta/source/repos/manta/squadron/src/squadron"
  - "grep class .*Runner|def run\\(|ProcessTimedOutError|ProcessNotFoundError|class ProcessResult in /Users/manta/source/repos/manta/squadron/src/squadron"
  - "grep slice-design|docType: slice|## Slice Design|interfaces:|dependencies: in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide"
  - "grep (?i)\\bMIT\\b|license in /Users/manta/source/repos/manta/agent-kit/project-documents/user"
  - "grep usageByModel|costUsd|promptTokens in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide"
  - "grep isOutdated|isCrossRepository|headRefOid|headRefName|viewer|reviewThreads|pageInfo|endCursor|isResolved|author \\{|databaseId|__typename|REVIEW_THREADS_QUERY|ISSUE_QUERY in /Users/manta/source/repos/manta/squadron/src/squadron/codehost/github_queries.py"
sectionsInDocument: 31
sectionsCovered: 31
effort: xhigh
turns: 24
promptTokens: 866552
cachedTokens: 745018
cacheWriteTokens: 121512
completionTokens: 128422
durationSeconds: 563.0
costUsd: 0.258115
costBasis: provider
runId: run-20261123-p456-7b005091
squadronVersion: 0.24.37
findings:
  - id: F001
    severity: concern
    category: architecture
    summary: "No module owns the findings sequence, so slice 101 must import `cli.py` or copy it"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:110-121"
  - id: F002
    severity: concern
    category: integration
    summary: "The `CommandRunner` contract cannot express the failures D4 requires and omits what slice 101 needs"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:98"
  - id: F003
    severity: concern
    category: error-handling
    summary: "GraphQL errors can arrive with exit 0, which the design does not handle"
    location: "/Users/manta/source/repos/manta/squadron/src/squadron/codehost/github_cli.py:513-519"
  - id: F004
    severity: concern
    category: correctness
    summary: "`-F` and `-f` are left open, and `-F` alters some repository names"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:158"
  - id: F005
    severity: concern
    category: error-handling
    summary: "The design breaks the project's exception rule, since its wrapping handlers log nothing"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:197-198"
  - id: F006
    severity: concern
    category: error-handling
    summary: "Exceptions other than `ReviewAgentError` escape the one handler"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:113"
  - id: F007
    severity: concern
    category: versioning
    summary: "The round-record format has no versioning path for \"how the pull request ended\""
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:185-190"
  - id: F008
    severity: concern
    category: scope
    summary: "The design defers scope the slice plan assigns to slice 100"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:66"
  - id: F009
    severity: concern
    category: proportionality
    summary: "Several parts of the design are not needed by slice 100"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:142"
  - id: F010
    severity: concern
    category: verification
    summary: "Verification step 1 cannot pass on the scaffold as described"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:348"
  - id: F011
    severity: concern
    category: verification
    summary: "Step 8 cannot run as written, and the record it creates outlives the step"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:338"
  - id: F012
    severity: concern
    category: testing
    summary: "The success criteria for failure paths and selection have no test requirement"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:274-282"
  - id: F013
    severity: concern
    category: security
    summary: "The recorded fixtures would publish the operator's login"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:279"
  - id: F014
    severity: concern
    category: security
    summary: "Printed review text is not sanitized for the terminal"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:360"
  - id: F015
    severity: concern
    category: consistency
    summary: "The design promises a count line that the output does not print"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:182"
  - id: F016
    severity: note
    category: scope
    summary: "The plan's `<pr>` argument is narrowed to a URL"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:134-138"
  - id: F017
    severity: note
    category: architecture
    summary: "Typer and tomllib are not in the architecture's technology list"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:129-132"
  - id: F018
    severity: note
    category: dependencies
    summary: "The plan's dependency lists omit slice 100 for slices 103 and 104"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:8-11"
  - id: F019
    severity: note
    category: error-handling
    summary: "A thread with no comments, and a deleted author, are unhandled"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:169-170"
  - id: F020
    severity: note
    category: configuration
    summary: "Entries in `reviewers` are not validated"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:151"
  - id: F021
    severity: note
    category: conventions
    summary: "Internal models do not follow the Python rules' class and DTO conventions"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:99"
  - id: F022
    severity: note
    category: template
    summary: "The frontmatter carries run telemetry that the template does not define"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:15-28"
  - id: F023
    severity: note
    category: verification
    summary: "The walkthrough asserts a pull request that I could not check"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:334"
  - id: F024
    severity: note
    category: verification
    summary: "Several GraphQL and `gh` facts are unverified here"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:83"
  - id: F025
    severity: pass
    category: architecture
    summary: "The round record's location and authorship match the architecture"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:180"
  - id: F026
    severity: pass
    category: architecture
    summary: "Nothing contacts the host before the configuration refusal"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:114"
  - id: F027
    severity: pass
    category: dependencies
    summary: "The Squadron dependency claim holds"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:131"
  - id: F028
    severity: pass
    category: conventions
    summary: "The lint baseline and pyright block exist as cited"
    location: "project-documents/user/slices/100-slice.project-scaffold-and-findings.md:277"
---

# Review: slice — slice 100

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] No module owns the findings sequence, so slice 101 must import `cli.py` or copy it

Data Flow steps 1–8 belong to no module. The component table gives `cli.py` only "the Typer application, the `findings` command, and the one top-level error handler" (line 94), so the sequence ends up in `cli.py`. Slice 101's `respond` needs the same steps 1–4 of the architecture's round flow (architecture lines 54–57): load the section, read the operator and pull request, read the round record, read and select the findings. Integration Requirement line 286 holds only per module. Slice 101 would therefore import `cli.py` or copy about eight steps, which breaks the no-duplication rule. The copied function is also likely to exceed the ~50-line guideline. Fix: add a module with no CLI imports (for example `review_state.py`) that returns one `ReadState` holding the section, operator, pull request, round record, ignored-record count and selection. `cli.py` should only format output and handle errors.

### [CONCERN] The `CommandRunner` contract cannot express the failures D4 requires and omits what slice 101 needs

Line 98 defines `CommandRunner` as "run an argument list, return exit code, stdout, stderr." D4 requires a missing `gh` (line 160) and a timeout (line 163) to be `HostError`s, but neither has an exit code, so the contract cannot report either. The contract also has no `cwd`, `env`, `replace_env` or `stdin`. Line 251 gives it to slice 101 for `git` and the worker, and the architecture requires the worker to run with a constructed environment (architecture line 37). Squadron's `ProcessRunner` already has this shape: `run(argv, *, cwd, timeout, env, stdin, replace_env)` returning a `ProcessResult`, and it raises `ProcessNotFoundError` and `ProcessTimedOutError` (`/Users/manta/source/repos/manta/squadron/src/squadron/core/process_runner.py:73-98`, exceptions at `:42-70`). Its docstring (`:8-10`) explains why the two failures must stay distinct. Fix: state the signature and both exceptions, give the timeout value (line 163 says only "one named constant"), and require the test fake to raise both.

### [CONCERN] GraphQL errors can arrive with exit 0, which the design does not handle

D4 treats a non-zero exit as a `HostError` carrying `gh`'s stderr (line 160), and treats a response that fails validation as a `HostError` with the validation message (line 159). Squadron's `gh` layer does more. It checks the parsed stdout for an `errors` array even on exit 0, with the comment "GraphQL reports failure in-band with exit 0" (`:518`). On a non-zero exit it reads `status` and `errors` from stdout (`:626-639`) and falls back to stderr. For a pull request that does not exist, a response of `{"data":{"repository":null},"errors":[...]}` with exit 0 would reach Pydantic and produce a validation message, not `gh`'s message. Success criterion line 271 requires `gh`'s message. Fix: check `errors` before validation, state which stream carries the message, and record a not-found fixture. The `--slurp` response is an array of page objects. Line 158 does not say how it is unwrapped or validated.

### [CONCERN] `-F` and `-f` are left open, and `-F` alters some repository names

Line 158 says variables are passed "as `-F`/`-f` fields" without saying which goes where. `gh`'s typed `-F` fields convert integer-looking values to numbers, so a repository named `2048` would reach GraphQL as an integer where a `String!` variable is declared, and the query would fail. Squadron's comment at `github_cli.py:604-609` also records that `gh` reads any field value beginning with `@` from a file. Squadron's `_graphql` passes `owner` and `name` with `-F` (`:498-503`), so copying that helper carries the bug forward. Fix: use `-F` only for `number` (an Int) and the null cursor, and `-f` for owner, name and query. Also state that the URL parser restricts owner and repository to GitHub's name characters, so `@` never reaches a field. Line 136 does not say so.

### [CONCERN] The design breaks the project's exception rule, since its wrapping handlers log nothing

Lines 197–198 allow handlers that "catch one specific exception and raise a `ReviewAgentError` from it" and say "No logging framework in this slice." The rules require every try/except to "re-raise after logging at ERROR level via `logger.exception`" (`project-documents/ai-project-guide/project-guides/rules/python.md:39`, `rules/general.md:36`). A wrapper that raises a new error without logging is a re-raise, so the design breaks the rule it cites. Fix: configure minimal logging in the top-level handler and call `logger.exception` in each wrapper, or name an explicit, justified exception to the rule in the design.

### [CONCERN] Exceptions other than `ReviewAgentError` escape the one handler

Line 121 catches only `ReviewAgentError`. Line 113 says only "a missing or invalid file" is a `ConfigError`, and nothing maps the other failures: `tomllib.TOMLDecodeError` (line 153 names `tomllib`), `OSError` and `UnicodeDecodeError` when the config is unreadable or is a directory, Pydantic `ValidationError` (line 151 requires an error naming the key, so it must be translated), JSON decoding of `gh` stdout that is not JSON, and `BrokenPipeError` when stdout closes early. Each one prints a traceback instead of `error: {message}`. Fix: name each exception and the error it becomes, in the module that performs the I/O.

### [CONCERN] The round-record format has no versioning path for "how the pull request ended"

`schema_version` must be 1, and "any other value is an error" (line 185). After slice 102 writes the first record, a change needs a new version (line 190). Line 189 defers "how the pull request ended" to slice 104. That field is part of the record (architecture line 39), and the measure reads the records (architecture line 81). Slice 102 will write version 1 records without it, and slice 104 cannot add it without a new version. The design gives no read rule for version 1 under a version 2 reader, so the measure would miss every record written before 104. The deferral also lacks the status line the template requires for PM-dependent decisions (`templates/slice-design.md:75`). Fix: state the read rule now, or add the optional outcome field to version 1 before 102 writes the first record, which line 190 permits.

### [CONCERN] The design defers scope the slice plan assigns to slice 100

The plan entry for 100 includes "the read side of the host port" (`project-documents/user/architecture/100-slices.review-loop.md:16`). Architecture line 34 lists the host port's reads as including submitted reviews and check status. Line 66 narrows the read side to the four reads `findings` uses and defers submitted reviews and check status. The design says so openly, and the rationale holds: nothing in slice 100 uses them. But the plan still assigns them to 100, and the design does not say the plan changes. Under the scope rule, deferring plan-assigned scope is a finding. Fix: update the plan entry to the narrowed reads, in the same change as this design.

### [CONCERN] Several parts of the design are not needed by slice 100

- **`XDG_CONFIG_HOME`** (line 142): architecture line 89 places configuration at `~/.config/review-agent/`, and nothing in slice 100 needs the override. Cut it.
- **`--config PATH`** (line 142): the design says the container (slice 105) and the tests use it. Tests can pass a path to `load_config`, and slice 105 can add the flag when it needs it.
- **README** (line 55): the plan gives the README to slice 106 (plan line 26). Move it.
- **Unused model fields**: `PullRequest.base_ref` and `is_cross_repository` (line 215) and `PullRequestComment.updated_at` (line 218) are read by nothing in this slice. Line 220 says slice 101 adds what its refusals need, and the push refusal is 101's.

Together these add a second config-location mechanism, a README the plan assigns elsewhere, and fields nothing reads. Cut them.

### [CONCERN] Verification step 1 cannot pass on the scaffold as described

The development approach says "The four checks pass on an empty package." `pytest` exits with status 5 when it collects no tests, so `uv run pytest` fails on an empty package and the chain in step 1 (line 297) stops there. Fix: the scaffold adds one smoke test (for example, asserting that the package imports and reports a version), or the scaffold's check list omits pytest until slice 100 has tests.

### [CONCERN] Step 8 cannot run as written, and the record it creates outlives the step

Step 8 asks the reader to post "the output of `render_round_record` for a sample record (the tests contain one)." It gives no file and no command, so the reader would have to write Python to get the text. Step 3 has a similar gap: `~/.config/review-agent/` may not exist, and the step gives no `mkdir -p`. Step 8 also leaves a host record by hand. The design says to delete it afterwards, but until slice 102 ships, slices 101 and 102 may change the model (line 190). If the comment is not deleted, a changed model makes `findings` and `respond` on that pull request fail with `RoundRecordError` (line 183). Fix: keep the sample under `tests/fixtures/`, give the exact `gh pr comment --body-file` command and the removal command, or drop step 8 and rely on the recorded fixtures.

### [CONCERN] The success criteria for failure paths and selection have no test requirement

The functional criteria require that a `gh` failure ends with exit 1 and `gh`'s message (line 271); that two round-record comments, or one that does not parse, is an error, and a comment by another author is ignored and counted (line 270); that resolved threads are not printed and outdated and answered threads are marked (lines 265–266); and that a missing `gh` or a timeout is handled (line 160, line 163). The technical requirements (lines 279–282) cover three recorded threads, the CRLF parse, a textual mutation check and the config errors. Nothing requires tests for the rest, so the in-band error case in an earlier finding would ship untested. Fix: add one requirement per criterion, run through the fake `CommandRunner`.

### [CONCERN] The recorded fixtures would publish the operator's login

The fixtures are recorded from real `gh` output and "kept as `gh` returned them" (line 361). The `viewer { login }` response behind `identify_operator` (line 214) contains the operator's own login. Slice 106 makes the repository public (plan line 26), so the login would be published. Fix: replace the operator's login in the committed fixtures with a placeholder, and say so in the design.

### [CONCERN] Printed review text is not sanitized for the terminal

Line 360 says comment bodies "are printed as text and never interpreted." The terminal does interpret control sequences. Comment bodies, file paths (git file names can contain control characters) and logins all reach stdout unescaped, so a review comment can write to the operator's terminal. The architecture treats review text as untrusted input (architecture line 48). Fix: escape C0 and C1 control characters, including ESC, except newline and tab, in `findings_report`, and test it with an ESC sequence. If `rich` is used, do not interpret markup in review text.

### [CONCERN] The design promises a count line that the output does not print

Line 182 says `findings` "prints the count" of marked comments by other authors. The output specification (lines 222–243) has no such line, and the note at line 245 covers only the round lines. Fix: add the count to the output specification.

### [NOTE] The plan's `<pr>` argument is narrowed to a URL

Plan lines 16 and 19 write `findings <pr>` and `respond <pr>`. D2 accepts only a URL and rejects a bare number and a branch. The rationale is sound (no clone, host named), and it should carry through to slices 101 and 102. But the plan uses `<pr>` for all three commands, so the plan should say "URL" before slice 101 is designed.

### [NOTE] Typer and tomllib are not in the architecture's technology list

The architecture's Technology section (architecture lines 83–89) lists Python, uv, ruff, pyright, pytest, Pydantic, `gh`, `git` and Squadron. It does not list Typer (D1) or `tomllib` (D3). The choices are sound, and Squadron already depends on Typer, but the architecture should record them or the design should note that the architecture is silent.

### [NOTE] The plan's dependency lists omit slice 100 for slices 103 and 104

The frontmatter lists 101–104 as interfaces, and Integration Points (lines 251–254) say 103 uses the configuration and the round record's `review_id`, and 104 uses the round record. The plan lists 103 and 104 as depending only on 102 (plan lines 21–22). The direct dependency is real, so either the plan should list 100 or the design should say the dependency is transitive.

### [NOTE] A thread with no comments, and a deleted author, are unhandled

Line 169 defines a finding by "the first comment's author," which is undefined for a thread with no comments. The design does not say whether such a thread is a finding or an error. Line 170 lists the authors of excluded threads, and a deleted author has `login` of `None` (line 162), which would print as "None." Fix: state both cases.

### [NOTE] Entries in `reviewers` are not validated

Line 151 requires a non-empty list. It does not reject empty strings or whitespace, and it does not say what happens to a login with a `[bot]` suffix, which is the form REST reports. The "Left out" line (line 170) makes such a mistake visible, but rejecting the value at load time would be clearer.

### [NOTE] Internal models do not follow the Python rules' class and DTO conventions

The rules say one class per file for models (`rules/python.md:34`) and `@dataclass` for internal data transfer objects (`rules/python.md:22`). The design puts five host models in `host/port.py` and four round-record models in `round_record.py`. It also calls the internal `PullRequestRef`, `Finding` and `FindingSelection` "models" without saying which convention applies. Decide, and record any exception.

### [NOTE] The frontmatter carries run telemetry that the template does not define

Lines 15–28 include `turns`, `promptTokens`, `costUsd`, `usageByModel` and similar keys. The template (`project-documents/ai-project-guide/project-guides/templates/slice-design.md:2-10`) defines the frontmatter schema and says to write it from the template. Confirm that the tooling generates these keys and that the validator accepts them.

### [NOTE] The walkthrough asserts a pull request that I could not check

Step 6 says `astral-sh/uv` pull request 1 "does not exist." I could not check that. The step's result does not depend on it, because the refusal comes first, so the sentence can be dropped.

### [NOTE] Several GraphQL and `gh` facts are unverified here

Squadron's thread query (`/Users/manta/source/repos/manta/squadron/src/squadron/codehost/github_queries.py:39-45`) confirms `isResolved`, `path`, `line`, `author{login}`, `body` and `url`. It does not confirm `id`, `isOutdated` or `createdAt`. Nothing I read confirms `gh api --paginate --slurp` at 2.102.0 (line 78). I had no shell to run `gh`, so these rest on the design's own 20261122 check. Re-run that check when the fixtures are recorded.

### [PASS] The round record's location and authorship match the architecture

Line 180 puts the marker in one top-level comment, and line 182 matches only comments by the operator. Both match architecture line 39 ("one marked comment … owned by the operator").

### [PASS] Nothing contacts the host before the configuration refusal

Step 3 refuses an unconfigured repository before any host call, as architecture step 1 requires (architecture line 54).

### [PASS] The Squadron dependency claim holds

`squadron-ai` 0.24.37 depends on `typer>=0.12.0` and `pydantic>=2.0` (`/Users/manta/source/repos/manta/squadron/pyproject.toml:21-24`). D1's claim that slice 101 adds no new package for Typer is therefore correct.

### [PASS] The lint baseline and pyright block exist as cited

`project-documents/ai-project-guide/project-guides/lint/python/ruff.toml` exists with the baseline rule set, and `rules/python.md:58-67` gives the `[tool.pyright]` block the design names. The template's required headings are all present (`templates/slice-design.md`), so the design passes the structure check.

### Run Digest

- Response length: 27279 chars
- Response is newline-free: no
- Tool calls made: 23
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 24
- Tokens — prompt / cached / cache write / completion / reasoning: 866552 / 745018 / 121512 / 128422 / not computed
- Duration: 563.0 s
- Cost: $0.26 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 28
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 28
- Finding-shaped matches — surviving validation: 28
