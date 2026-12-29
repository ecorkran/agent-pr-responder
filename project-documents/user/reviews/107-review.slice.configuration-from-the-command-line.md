---
docType: review
layer: project
reviewType: slice
slice: configuration-from-the-command-line
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/107-slice.configuration-from-the-command-line.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261202
dateUpdated: 20261202
reviewedSha: c1c7b3c56ff477a19b6996f521a4bcb4146a4a83
reviewedBlob: 175b981bb5ff9b1d1ce2d05ff16b45e446805bd4
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md"
    chars: 26993
    sha256: 628edc218c6526c35d8a3195b2a6f7256977b4af58bb9d2d84efa53f49bf9828
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 15148
    sha256: a036385f631b2331a866b96bd6748397ca4ffd0aafda6f4914043e30e629ff74
    whole: true
filesRead:
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/config/merge_method_hint.py"
  - "src/review_agent/config/path.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/config/worker_config.py"
  - "src/review_agent/config/watch_config.py"
  - "src/review_agent/config/command.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/watch/watch_loop.py"
  - "src/review_agent/end_report.py"
  - "src/review_agent/measure_report.py"
  - "src/review_agent/watch/watcher.py"
  - "src/review_agent/watch/end_line.py"
  - "tests/test_config.py"
  - "docs/container.md"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "tests/support/config_text.py"
  - "pyproject.toml"
  - "tests/test_cli.py"
  - "tests/test_cli_watch.py"
  - "src/review_agent/config/own_review_placeholder.py"
  - "src/review_agent/terminal_escape.py"
  - "tests/test_watcher.py"
  - "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "src/review_agent/measure.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "tests/test_dockerfile_pins.py"
  - "Dockerfile"
  - "src/review_agent/log_formatter.py"
searches:
  - "list_files **/{config,cli,errors,terminal_escape,merge_method_hint,watcher,end_report,measure_report}*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/architecture/100-slices*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep merge_method_hint|_toml_key|report_errors|escape_control_characters|tomlkit|tomli_w|tomli-w|def config_path|lookup_repository|REPOSITORIES_KEY in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/config/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep config|merge_method|hint|ready in /Users/manta/source/repos/manta/agent-kit/src/review_agent/watch/watcher.py"
  - "grep ready_hint|end_line\\(|render_end_report|render_measure_report|_result\\(|_would\\(|_ready_sentence|merge_method_hint in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep render_end_report|render_measure_report|ready_hint|end_line|merge_method_hint|_toml_key|sections_without_merge in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files **/*.md in /Users/manta/source/repos/manta/agent-kit/docs"
  - "grep \\bra\\b|CONFIG|bind|mount|config\\.toml|XDG_CONFIG|-v |\\$CONFIG in /Users/manta/source/repos/manta/agent-kit"
  - "grep 107|configuration-from|config get|config set|tomlkit|merge_method|config in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep ^#+ |D7|D8|bind|directory mount|file mount in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md"
  - "grep class MergeMethod|MERGE = |SQUASH = |REBASE = |\\\"merge\\\"|\\\"squash\\\"|\\\"rebase\\\" in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host"
  - "grep ERROR_EXIT_CODE|STDOUT_FD|Path\\.home|setenv\\(\"HOME\"|monkeypatch.*home|PATH|shell in /Users/manta/source/repos/manta/agent-kit"
  - "grep letter case|\\[repositories|config\\.toml|config_path|Path\\.home|HOME|merge_method_hint|sections_without|ready at|set merge_method in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep tools|Bash|shell|allowed_tools|create_agent|Squadron|squadron in /Users/manta/source/repos/manta/agent-kit/src/review_agent/worker"
  - "grep geteuid|getuid|skipif|chmod|PermissionError|EACCES|as root|root in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep pytest|tests/|target|stage|USER|root in /Users/manta/source/repos/manta/agent-kit/Dockerfile"
  - "grep registered_commands|--help|\\\"watch\\\", \\\"report\\\"|commands\\b|tomlkit|import tomli|tomllib in /Users/manta/source/repos/manta/agent-kit"
  - "grep tomlkit in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review_agent/**/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/pyproject.toml in /Users/manta/source/repos/manta/agent-kit"
  - "grep merge_method_hint|def load_config|_toml_key|MERGE_METHOD_KEY in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/slices/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep class |^[A-Z_]+ = |ERROR_EXIT in /Users/manta/source/repos/manta/agent-kit/src/review_agent/errors.py"
  - "grep def escape_control_characters|TEXT_ENCODING\\s*=|def  in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep merge_method_hint|config_path|MERGE_METHOD_KEY|report_errors|ERROR_EXIT_CODE in /Users/manta/source/repos/manta/agent-kit"
  - "grep class MergeMethod|merge|squash|rebase in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/port.py"
  - "grep class MergeMethod in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep render_end_report\\(|render_measure_report\\(|end_line\\(|ready_hint\\(|_would\\(|_did\\(|_result\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep name = \"tomlkit\"|name = \"tomli-w\"|name = \"squadron-ai\" in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/container.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep 107|command line|config get|config set in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "grep ^### D6|^### D8|^### D1 |^### D9|hint in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "grep \\(10[4-7]\\)|106|107 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep _toml_key|sections_without_merge|worker = \\{|\\[repositories\\.\".*\"\\.worker\\]|\\.worker\\] in /Users/manta/source/repos/manta/agent-kit"
  - "grep PATH|def build_isolated_env|def isolated_env|HOME in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep help|commands|registered|add_typer in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep container\\.md|docs/|pyproject|line count|splitlines|ruff|pyright in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files **/Dockerfile* in /Users/manta/source/repos/manta/agent-kit"
  - "grep run_round\\(|config|load_config in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/run_round.py"
  - "grep ^### D[0-9]+|^#+ .*D[0-9] in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md"
  - "grep add_typer|config|typer\\.Typer in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep from review_agent\\.cli import|review_agent\\.cli\\.|cli\\.(ERROR_EXIT_CODE|report_errors|app)|monkeypatch\\.setattr\\(cli|mock\\.patch.*cli in /Users/manta/source/repos/manta/agent-kit/tests"
turns: 100
promptTokens: 3323804
cachedTokens: 3031342
cacheWriteTokens: 292380
completionTokens: 230913
durationSeconds: 1035.5
costUsd: 0.673626
runId: run-20261202-p4-6974cbb0
squadronVersion: 0.24.49
findings:
  - id: F001
    severity: concern
    category: integration
    summary: "D8 names two callers of the hint; the code has more, and several existing tests pin the old text"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:201-203"
  - id: F002
    severity: concern
    category: error-handling
    summary: "`unset watch.poll_seconds` leaves a file the watcher refuses, and D4 calls it valid"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:164"
  - id: F003
    severity: concern
    category: authority
    summary: "An agent can change the configuration, so a plain-mode worker can change its own merge permission"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:46"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F004
    severity: concern
    category: integration
    summary: "The hint printed in the container names a command that edits the host's file"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:201-203"
  - id: F005
    severity: concern
    category: error-handling
    summary: "`replace_file` keeps the mode but not the owner; on Linux a container write leaves the host user unable to edit the file"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:193"
  - id: F006
    severity: concern
    category: error-handling
    summary: "A mistyped quote is written as a literal string, which the model accepts"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:154"
  - id: F007
    severity: concern
    category: layering
    summary: "The TOML form of `get` is produced by tomlkit in a module outside `config/`"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:147"
  - id: F008
    severity: concern
    category: layering
    summary: "The configuration package names the command line, so the dependency runs the wrong way"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:94"
  - id: F009
    severity: concern
    category: scope
    summary: "The design adds listing views that the architecture's \"one key\" bound excludes"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:145-146"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F010
    severity: concern
    category: proportionality
    summary: "The design's size is out of proportion to a 2/5 slice"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:85-98"
  - id: F011
    severity: concern
    category: sequencing
    summary: "Development Approach uses tomlkit before the step that adds it"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:421-422"
  - id: F012
    severity: concern
    category: error-handling
    summary: "A file killed mid-write leaves a temporary file that nothing removes"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:193"
  - id: F013
    severity: concern
    category: scope
    summary: "D8 changes the sentence slice 104 requires, and the Project Manager's decision is not recorded"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:201-202"
  - id: F014
    severity: concern
    category: under-specification
    summary: "The core write mechanism is left to \"read the docs\", and tomlkit's errors and second parse are not covered"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:431"
  - id: F015
    severity: concern
    category: correctness
    summary: "D3's claim that a wrong type is refused is false for `int` and `bool` fields"
    location: "src/review_agent/config/repository_config.py:26"
  - id: F016
    severity: concern
    category: dependencies
    summary: "The container build installs with `--frozen`, so adding `tomlkit` without regenerating `uv.lock` yields an image with no `tomlkit`"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:72"
  - id: F017
    severity: pass
    category: alignment
    summary: "The config commands match architecture Subsystem 2"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md#Overview"
  - id: F018
    severity: note
    category: consistency
    summary: "The write's success criterion contradicts the \"table is added\" test"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:274"
  - id: F019
    severity: note
    category: error-handling
    summary: "Refusals log at ERROR with a message that calls the unchanged file invalid"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:184-186"
  - id: F020
    severity: note
    category: consistency
    summary: "known_keys must unwrap `WatchConfig | None` and `dict[str, RepositoryConfig]`, which D3 rejects as costly"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:157"
  - id: F021
    severity: note
    category: testing
    summary: "The \"directory not writable\" test fails as root unless it is marked"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:406"
  - id: F022
    severity: note
    category: documentation
    summary: "Walkthrough step 0 edits the file by hand, though `unset` exists"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:303"
  - id: F023
    severity: note
    category: consistency
    summary: "Interfaces Required and the component table disagree about where `report_errors` lives"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:78"
  - id: F024
    severity: note
    category: testing
    summary: "No Test Case for a case-insensitive `--repository` lookup"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:396-411"
  - id: F025
    severity: note
    category: documentation
    summary: "The architecture's technology list and the lock file do not mention tomlkit"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:72"
  - id: F026
    severity: pass
    category: architecture
    summary: "The command set and the configuration's authority match the architecture"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:31-39"
  - id: F027
    severity: pass
    category: integration
    summary: "A running watcher picks up a changed interval at its next poll"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:119"
  - id: F028
    severity: pass
    category: dependencies
    summary: "`config_cli` must import `error_boundary`, not `cli`, and the design says so"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:96-98"
  - id: F029
    severity: note
    category: error-handling
    summary: "A killed or interrupted `set` leaves a temp file that nothing removes, and durability is not stated"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:193"
  - id: F030
    severity: note
    category: error-handling
    summary: "A refused `set` may print two stderr lines"
    location: "src/review_agent/config/load.py:43"
  - id: F031
    severity: note
    category: testing
    summary: "Two claims about the file's text are not tested or not true"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:195"
  - id: F032
    severity: note
    category: consistency
    summary: "Known-key reflection contradicts D3's reason for rejecting annotation reading"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:157"
  - id: F033
    severity: note
    category: state
    summary: "Two concurrent `set` commands can lose a change, which the architecture does not mention"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:123"
  - id: F034
    severity: note
    category: duplication
    summary: "`read_key` should reuse `repository_key` rather than lowercase the key again"
    location: "project-documents/user/slices/107-slice.configuration-from-the-command-line.md:107"
---

# Review: slice — slice 107

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 21 findings | $0.2832 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 20 findings | $0.3867 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 23 → 16 findings | $0.0037 |

## Findings

### [CONCERN] D8 names two callers of the hint; the code has more, and several existing tests pin the old text

D8 says the `config_path` parameter is removed from `merge_method_hint`, that "the two callers (end_report.py, measure_report.py) and their tests are updated," and that the watcher's ready line changes "with this one function." The actual chain is longer. `end_report.ready_hint(run, config_path)` (`src/review_agent/end_report.py:128-130`) is called from `src/review_agent/watch/end_line.py:37,46`; `end_line(run, config_path)` is called from `src/review_agent/watch/watcher.py:166`; `render_end_report(run, path)` and `render_measure_report(measure, path)` are called from `src/review_agent/cli.py:174,184` and pass the path only to the hint. Existing tests that break under the new sentence:
- `tests/test_cli_end.py:127` and `tests/test_cli_report.py:80` assert `"set merge_method"`, which `config set --repository … merge_method` no longer contains.
- `tests/test_config.py:459-466` asserts the section text, "any letter case," and the path.
- `tests/test_end_report.py:72`, `tests/test_measure_report.py:60`, `tests/test_watcher_end.py:143`, `tests/test_watcher.py:125-126` assert the old section text or call the old signature.

The design should list the signature changes (`ready_hint`, `end_line`, `render_end_report`, `render_measure_report`) and the cli and watcher call sites, and Development Approach step 7 (line 423) should name them.

Also raised in run 2: "The hint's `config_path` removal cascades past the two callers D8 names, and `cli.py` changes too" (src/review_agent/watch/end_line.py:13)
Also raised in run 2: "Existing tests that the new hint signature breaks are not named" (tests/test_config.py:459-466)

Reviewer: haiku-xhigh, run 1

### [CONCERN] `unset watch.poll_seconds` leaves a file the watcher refuses, and D4 calls it valid

D4 says removing the key "leaves a file with no `[watch]` table, which is valid." It loads, since `Config.watch` is optional (`src/review_agent/config/config.py:26`). The watcher needs the table: `require_watch` runs at startup (`src/review_agent/watch/watch_loop.py:58`) and on every poll (`src/review_agent/watch/watcher.py:72-78`). After the `unset`, startup refuses, and a running watcher's polls each fail. Each poll lists no pull requests and runs no rounds; it only logs. `docs/container.md:48` says the same, and architecture line 40 requires an interval "set in the configuration." D6's promise (refuse what a load refuses, accept what it accepts) does not cover this. Fix: refuse `unset watch.poll_seconds` with the watcher's message, add a Test Case line (file unchanged, exit 1), and change success criterion line 278 to match.

Also raised in run 2: "`unset watch.poll_seconds` leaves a file the watcher refuses to start with, which the design calls valid" (src/review_agent/watch/watch_loop.py:58)

Reviewer: haiku-xhigh, run 1

### [CONCERN] An agent can change the configuration, so a plain-mode worker can change its own merge permission

The Value says "An agent can change the configuration safely," and Overview line 33 presents `set` as usable by "a person or their agent." The architecture says "No model … decides what the agent may do" (line 45) and that configuration "fixes … whether the agent may merge" (line 50). The worker gets file and shell tools (line 37). Its environment passes `PATH` and `HOME` (`src/review_agent/workspace/build_isolated_env.py:12`; `tests/test_isolated_env.py:45`). In plain mode, one OS user and no worker user, a worker shell running `review-agent config set -r R merge_method squash` gets a validated write, and the watcher's end rule then merges (architecture line 76). In the container the configuration is root-only (`docs/container.md:18`), so this is a plain-mode risk. The design should say whether the worker's environment can run `config`, and either refuse writes from it or record the risk in the architecture's Authority section.

Also raised in run 2: "Authority: a sanctioned command that changes reviewers, commands and merging is reachable by the worker on a plain machine" (project-documents/user/slices/107-slice.configuration-from-the-command-line.md:46)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The hint printed in the container names a command that edits the host's file

The watcher and `end` print the hint into the container's log (`docs/container.md:155`). The container's configuration is `$CONFIG/review-agent/config.toml` on the host, reached through `ra` (`docs/container.md:42, 66-75`). A person who copies the printed `review-agent config set --repository …` on the host edits `~/.config/review-agent/config.toml` instead, and the container never sees the change. The walkthrough runs `uv run review-agent`, so the printed bare `review-agent` is not on the path there either. Success criterion line 281 ("running the command they give … sets the key") holds only when `review-agent` is installed on the host's `PATH`. `set` prints the path (D9), which would reveal the mistake, but nothing tests the printed command. Decide what the hint prints in each context (for example `ra review-agent …` in the container), and add a walkthrough step that runs the printed command.

Also raised in run 2: "In the container the hint's bare command does not run where the person reads it" (project-documents/user/slices/107-slice.configuration-from-the-command-line.md:201)

Reviewer: haiku-xhigh, run 1

### [CONCERN] `replace_file` keeps the mode but not the owner; on Linux a container write leaves the host user unable to edit the file

D7 writes a temporary file "with the old file's permission bits" and renames it over the old one. The owner and group are not kept. The container runs as root (`docs/container.md:18`), so the new file is owned by root. On Linux a bind mount keeps host owners (`docs/container.md:211`). The host user, who edits `config.toml` in place (`docs/container.md:42`), then gets a permission error on the next edit. Walkthrough step 10 only greps, so it does not show this. The `ra` shorthand already grants `CHOWN` (`docs/container.md:68`), so the fix is to copy the owner and group (`os.chown`) as well as the mode, and to test ownership. Success criterion line 407 covers only the mode.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A mistyped quote is written as a literal string, which the model accepts

D3 says text that does not parse as TOML "is taken as a string as written." For a string key, a typo writes a bad value that validates. `set worker.model '"claude-sonnet-5-5'` (unterminated) writes the string `"claude-sonnet-5-5`, which `WorkerConfig.model` accepts (`min_length=1`, `src/review_agent/config/worker_config.py:14`). `request_review_from` accepts it too: only whitespace is refused (`src/review_agent/config/repository_config.py:74-77`). D6 does not catch it, because the load accepts the same text. The bad model name surfaces only when a round runs. This is a silent fallback value, which the project rules forbid. Fix: a value that starts with a quote, bracket or brace, or contains a quote character, and does not parse as TOML, is refused with the TOML parse error. Add a Test Case line for it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The TOML form of `get` is produced by tomlkit in a module outside `config/`

D2 says "The TOML form of a value is produced by `tomlkit`." The component table puts printing in `config_report.py` (line 97), which sits outside `config/`. Line 100 says nothing outside `config/` imports `tomlkit`, and line 288 says it is "imported only under `config/`." No row assigns the value-rendering function to a module under `config/`, so the obvious place breaks the stated boundary. Name the rendering function (for example `config/command_value.py: to_toml_text`) and place it under `config/`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The configuration package names the command line, so the dependency runs the wrong way

`config/command_line.py` holds the command, subcommand and option names, and `config/merge_method_hint.py` uses them to build CLI text (D8, line 201). The command line is the entry point that calls into Configuration (architecture lines 31-32). Configuration should not know how it is invoked. The sentence is presentation, and `end_report.py` and `measure_report.py` already own presentation at the top level. Move `command_line.py` and the sentence's builder to the top level beside `config_cli.py`, or record why `config/` owns the names.

Also raised in run 2: "D8 puts command-line vocabulary in `config/`, reversing the dependency the subsystems imply" (project-documents/user/slices/107-slice.configuration-from-the-command-line.md:94)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The design adds listing views that the architecture's "one key" bound excludes

Architecture Subsystem 2 says the command "reads and changes one key" (line 32). The slice plan's entry for 107 asks to "read and change a key" (`project-documents/user/architecture/100-slices.review-loop.md:23`). D2 adds two views: `get --repository R` with no key lists every key of the section, and `get` with no key prints the path, every top-level key, and every section name. These need `list_keys` (line 92), most of `config_report.py`, walkthrough steps 1-2 (lines 305-319), and the "top-level view" in success criterion line 279. Defer both views. Step 2's checks can use `get KEY` per key.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The design's size is out of proportion to a 2/5 slice

Relative effort is 2/5 (line 41), the plan's entry is 2/5 with Risk Low, and the slice's job is one key at a time. The design adds ten new modules, one dependency, nine decisions, an 11-step walkthrough and 22 test cases. Cuts, in order of size:
- Listing views (see the finding above), with `list_keys`, `config_report.py` and walkthrough steps 1-2.
- Merge `key_path.py` and `known_keys.py`. Both read the same models, and `parse_key` needs `known_keys` for its error message.
- Symlink handling (D7 bullet 1, line 192; test line 405), unless the Project Manager's file is a symbolic link. The repository shows no such file, and the design gives no reason beyond "a dotfiles directory."
- Prose that repeats Test Cases: D5 bullet 3 (line 175; test line 397) and D6 bullet 2 (line 185; test line 403).
- Success criteria lines 273-297, which repeat the test cases and walkthrough. Keep one list.

Also raised in run 2: "Proportionality: the design is far larger than a 2/5, Low-risk slice, and the cuts are named below" (project-documents/user/slices/107-slice.configuration-from-the-command-line.md:269-392)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Development Approach uses tomlkit before the step that adds it

Step 5 builds `config get`, and its TOML form uses `tomlkit` (D2, line 147). Step 6 is "Add `tomlkit`." Step 5 cannot be built in the order written. Move the dependency to step 5 or before it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A file killed mid-write leaves a temporary file that nothing removes

D7 says "On any failure the temporary file is removed." A kill (SIGKILL, power loss, a container stop) between the write and `os.replace` skips that cleanup. The leftover sits in `review-agent/` and only a person can remove it. The loader reads only `config.toml`, so nothing breaks, but the design must say what happens. Use a fixed temporary name in the same directory, so the next `set` overwrites a leftover, and add a Test Case for the leftover.

Reviewer: haiku-xhigh, run 1

### [CONCERN] D8 changes the sentence slice 104 requires, and the Project Manager's decision is not recorded

Slice 104's D6 (`104-slice.end-rule-and-the-measure.md:225`) requires the sentence to carry the section name and "the configuration file's path", with the letter-case clause, citing the Project Manager's 20261201 note. D8 drops the path and the clause, and says 104 "is left as written" (line 266), so 104 now describes output that no longer exists. The stated reason ("the command knows the path") does not cover the container case (next finding). The change needs the Project Manager's decision, and 104's D6 should be amended in the same change.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The core write mechanism is left to "read the docs", and tomlkit's errors and second parse are not covered

Three outcomes depend on how tomlkit is called, and the design names no call: a new key lands in the section and not in a following sub-table (line 175, tested at 397, and the PM's layout is at `tests/test_config.py:32`); a replaced value keeps its trailing comment and quoting (line 396, criterion 274); and a value equal to the current one leaves the bytes unchanged (line 399). The design defers all three to "read tomlkit's documentation then" (line 431). `tomlkit` is not in `uv.lock` or `.venv`, so I could not run any of this. Two more gaps: D6's guarantee that `set` "cannot refuse what a load accepts" (line 184) ignores that tomlkit's parse is a second parser, and `report_errors` catches only `ReviewAgentError` and `BrokenPipeError` (`cli.py:82-94`), so a tomlkit exception or an `OSError` outside `replace_file` becomes a traceback. State the insertion and replacement calls, verify them on both layouts before the design is final, and map tomlkit and I/O failures to `ConfigError` with `logger.exception`, as `load_config` does (`load.py:35-46`).

Reviewer: haiku-xhigh, run 2

### [CONCERN] D3's claim that a wrong type is refused is false for `int` and `bool` fields

Line 155 says a value of the wrong type is "refused with the load's message." `round_limit` is `int` (`repository_config.py:26`) and `request_review` is `bool | None` (line 34). Pydantic is pinned at 2.14.4 (`pyproject.toml:11`), and the design does not set strict mode. I have not run this; it rests on Pydantic v2's lax-mode conversions. A numeric string is accepted for an `int`, and strings such as "yes" or "on" are accepted for a `bool`. So `set round_limit '"3"'` writes `round_limit = "3"` and is accepted. An unquoted `set request_review yes` is not TOML, so it is taken as the string "yes", written as `request_review = "yes"`, and accepted as `True`. D6 still holds, since the load accepts the same text, but the file holds a string where the key's type is meant. Check the new value's TOML type against the field's type, or validate it strictly, and add a Test Case line for `set request_review yes`.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The container build installs with `--frozen`, so adding `tomlkit` without regenerating `uv.lock` yields an image with no `tomlkit`

Line 72 adds `tomlkit` to `pyproject.toml`, and walkthrough step 10 (line 383) needs a rebuilt image. The image installs with `uv sync --frozen --no-dev --no-editable` (`Dockerfile:29`), and the container test stage does the same (`Dockerfile:75`). `--frozen` installs from `uv.lock` without checking it against `pyproject.toml`. `uv.lock` has no `tomlkit` entry (the only match is `tomli-w`, via squadron-ai). The build succeeds, and `ra review-agent config set` fails with an `ImportError` traceback that `report_errors` does not catch. The design should require `uv.lock` to be regenerated in the same change.

Reviewer: haiku-xhigh, run 2

### [PASS] The config commands match architecture Subsystem 2

The architecture says `config get|set|unset` "reads and changes one key, validates the result as a load does, and keeps the rest of the file as it was" (`project-documents/user/architecture/100-arch.review-loop.md:32`). D6 (lines 184–186) and D5 (lines 173, 177) implement that. The facts the design relies on check out: `cli.py` is 252 lines; `MergeMethod` is `merge`, `squash`, `rebase` in that order (`src/review_agent/host/port/merge_method.py:11-13`), which the walkthrough's expected error depends on; `WorkerConfig` and `RepositoryConfig` forbid extra keys; `tomli-w` is in `uv.lock`; the new dependency's pin style matches `pyproject.toml`.

Reviewer: haiku-xhigh, run 1

### [NOTE] The write's success criterion contradicts the "table is added" test

Line 274 says a `set` changes only "the line of the changed key." Test line 402 adds a `[watch]` table, which adds a header line and a key line. Limit the single-line rule to existing tables, or add the header case.

Reviewer: haiku-xhigh, run 1

### [NOTE] Refusals log at ERROR with a message that calls the unchanged file invalid

`parse_config` is the validator `load_config` uses, and `load_config` logs each failure with `logger.exception` (`src/review_agent/config/load.py:43`). A `set` refusal therefore prints a log line ("invalid configuration <path>") and then the `error:` line. The file on disk is still valid, and the log names it as invalid. The existing test `tests/test_cli.py:196` counts log lines, so this is established behavior. Have the `set` path word the message as the change being invalid, and say in D9 that the log line also appears.

Reviewer: haiku-xhigh, run 1

### [NOTE] known_keys must unwrap `WatchConfig | None` and `dict[str, RepositoryConfig]`, which D3 rejects as costly

D3 rejects choosing types from the model fields because it "needs a second reading of every annotation (optional, enum, list of lists, nested model)." D1's `known_keys` must read the same annotations: `watch` is `WatchConfig | None` (`src/review_agent/config/config.py:26`), and `repositories` is `dict[str, RepositoryConfig]` (`config.py:25`). The reflection's cost is the same in both places. Name the unwrapping in D1 (line 134).

Reviewer: haiku-xhigh, run 1

### [NOTE] The "directory not writable" test fails as root unless it is marked

Root ignores directory and file modes. The repository has a `skip_as_root` marker for exactly this (`tests/support/root_marker.py:12`), and existing permission tests use it (`tests/test_check_worker_isolation.py:256,262`). Say so in the Test Case line, and do the same for the permission-bits test (line 407).

Reviewer: haiku-xhigh, run 1

### [NOTE] Walkthrough step 0 edits the file by hand, though `unset` exists

Step 0 says "remove the line if it has one." `config unset -r … merge_method` removes it and exits 0 when the key is not set (D4). Using the command makes the walkthrough a test of the feature.

Reviewer: haiku-xhigh, run 1

### [NOTE] Interfaces Required and the component table disagree about where `report_errors` lives

Line 78 lists `cli.report_errors` as the interface. The component table moves it to `error_boundary.py` (line 98). `cli.py` keeps an import, so both work. Name the one that is meant.

Reviewer: haiku-xhigh, run 1

### [NOTE] No Test Case for a case-insensitive `--repository` lookup

D1 decides the case-insensitive match (line 133) and success criterion line 275 states it, but the Test Cases list has no line for it. The walkthrough's step 4 covers it end to end. Add one line.

Reviewer: haiku-xhigh, run 1

### [NOTE] The architecture's technology list and the lock file do not mention tomlkit

Architecture Technology (lines 83-89) lists the stack and does not name `tomlkit`. Adding the dependency also changes `uv.lock`, which the design does not mention. Add the lock step to the design, and the library to the architecture's list.

Reviewer: haiku-xhigh, run 1

### [PASS] The command set and the configuration's authority match the architecture

Architecture Subsystem 2 (100-arch line 32) describes this slice's behavior: `config get|set|unset` changes one key, validates the result as a load does, and keeps the rest of the file. Excluding section creation keeps "a repository with no section is never touched" (100-arch line 32) and matches the plan's "change a key" scope (100-slices line 23).

Reviewer: haiku-xhigh, run 2

### [PASS] A running watcher picks up a changed interval at its next poll

`Watcher.poll` reloads the file and returns `watch_config.poll_seconds` (`src/review_agent/watch/watcher.py:72-73, 87`), and `watch()` sleeps for that value after each poll (`src/review_agent/watch/watch_loop.py:44-46`). The claim and criterion line 296 hold.

Reviewer: haiku-xhigh, run 2

### [PASS] `config_cli` must import `error_boundary`, not `cli`, and the design says so

`cli.py` imports `config` (`cli.py:18`) and would import `config_cli` through `add_typer`, so `config_cli` importing `cli` would be circular. Moving `report_errors` and `ERROR_EXIT_CODE` out of `cli.py` (`cli.py:46, 79-94`) is therefore required, not optional.

Reviewer: haiku-xhigh, run 2

### [NOTE] A killed or interrupted `set` leaves a temp file that nothing removes, and durability is not stated

D7 removes the temp file "on any failure". A SIGKILL between `mkstemp` and `os.replace`, or a Ctrl-C raised outside an `except OSError`, leaves a `config.toml.*` file holding the full new text, and no command cleans it up. Without `fsync` before the rename, a power loss on some filesystems can leave an empty `config.toml`, which a later load refuses. A `try/finally` removal covers `KeyboardInterrupt` and satisfies the `BLE` rule without a broad `except`. The window is small and no data is lost beyond the change, so this is a note.

Reviewer: haiku-xhigh, run 2

### [NOTE] A refused `set` may print two stderr lines

`load_config` logs `logger.exception("invalid configuration %s", path)`, which `OneLineFormatter` writes as a `review_agent.config.load: …` line on stderr (`src/review_agent/log_formatter.py:13-15`, `cli.py:66-76`). If `parse_config` keeps that log, a refused `set` prints that line and then `error:`. Criterion line 280 expects one `error:` line, and the walkthrough (line 347) expects the error last. Decide whether `set`'s refusal logs.

Reviewer: haiku-xhigh, run 2

### [NOTE] Two claims about the file's text are not tested or not true

Line 195 says the new text carries "the line endings `tomlkit` rendered, which are the file's own." New lines written by `tomlkit` are likely LF, so a CRLF file would end up mixed. Line 156 says tables can be set ("lists and tables included"), but no Test Case sets a table key. Add a line for `set worker '{…}'` in both layouts.

Reviewer: haiku-xhigh, run 2

### [NOTE] Known-key reflection contradicts D3's reason for rejecting annotation reading

D3 rejects choosing types from annotations because it "needs a second reading of every annotation (optional, enum, list of lists, nested model)" (line 157). D1's `known_keys.py` must unwrap `WatchConfig | None` (`config/config.py:26`) and recurse into `worker: WorkerConfig` (`repository_config.py:30`). The cost is smaller there, but the design should say how `known_keys` reads annotations.

Reviewer: haiku-xhigh, run 2

### [NOTE] Two concurrent `set` commands can lose a change, which the architecture does not mention

Line 123 accepts a lost update. It is a user-level race, not an internal one, and the architecture says "nothing in review-agent is concurrent" (100-arch line 88). Say that the race is accepted and why.

Reviewer: haiku-xhigh, run 2

### [NOTE] `read_key` should reuse `repository_key` rather than lowercase the key again

Line 107 says to find the section "by the lowercased key." `config/load.py:65-67` already has `repository_key`, which does that. Reuse it so the rule lives in one place.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 23741 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 100
- Tokens — prompt / cached / cache write / completion / reasoning: 3323804 / 3031342 / 292380 / 230913 / not computed
- Duration: 1035.5 s
- Cost: $0.67
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

Findings are in the frontmatter's order. "Design" is `107-slice.configuration-from-the-command-line.md`.

- F001 (hint callers and tests): Cut. The change to slice 104's sentence is removed from the design (old D8, `config/command_line.py`, the walkthrough step, the test line), so no caller, signature or existing test changes.
- F002 (`unset watch.poll_seconds`): Decided. D4 no longer removes an emptied table; the empty `[watch]` fails the load's validation, so the `unset` is refused. Success criteria and walkthrough step 5 changed; Test Case added.
- F003 (plain-mode worker can change the configuration): Decided. The worker on a plain machine can already write the file, so the command adds nothing; this is now recorded in the architecture's Authority section and in the design's Special Considerations. Overview and Value now say "the coding agent they work with" / "a person's agent".
- F004 (hint in the container): Cut with F001; the hint is unchanged. The `docs/container.md` paragraph now also says that the command run on the host without `ra` changes the host's own file.
- F005 (owner not kept): Decided. D7 keeps the owner and group as well as the mode; Test Case added (as root, in the container test stage); walkthrough step 8 compares `ls -l` before and after.
- F006 (mistyped quote written as a string): Decided. D3 refuses text that is not TOML and holds a quote or starts with `[` or `{`; error-table row and Test Case added.
- F007 (tomlkit outside `config/`): Decided. `render_value` is in `config/command_value.py`; `config_report.py` is removed.
- F008 (configuration names the command line): Cut with F001; `config/command_line.py` is removed.
- F009 (listing views): Cut. `get` takes exactly one key; `list_keys`, `config_report.py`, the two views and their walkthrough steps are removed, and the cut is listed under Excluded. Not deferred, so no issue.
- F010 (size): Decided. Removed the listing views, the hint change, symlink handling (the Project Manager's file is a regular file), table-valued keys, `known_keys.py` (merged into `key_path.py`) and `read_key.py` (same). Functional Requirements cut to five lines that point at Test Cases. Twelve modules became seven; nine decisions became eight.
- F011 (tomlkit used before it is added): Decided. Development Approach adds `tomlkit` and the lock file at step 3, before `get`.
- F012 (temporary file left by a kill): Decided. D7 uses the fixed name `config.toml.tmp`, which the next command overwrites; Test Case added.
- F013 (changes slice 104's sentence without the Project Manager): Cut with F001. Slice 104's D6 stays true and the design says so under Excluded.
- F014 (write mechanism left to the docs): Decided. D5 now names each `tomlkit` call and its result, run against `tomlkit` 0.15.3 on a file with both `worker` layouts. `edit.py` maps `TOMLKitError` and `OSError` to `ConfigError`; D6's claim is narrowed to "cannot write what a load refuses"; Test Case added for a file `tomlkit` cannot parse. The "read the documentation" note is removed.
- F015 (wrong type accepted for `int` and `bool`): Decided. D6 adds a read-back check: the value a load reads at the key must have the same TOML form as the value given. Test Case added for `round_limit '"3"'` and `request_review yes`.
- F016 (`uv.lock` and `--frozen`): Decided. Prerequisites, Technical Requirements and Development Approach step 3 require the lock file regenerated in the same commit.
- F017 (pass): no change.
- F018 (criterion contradicts the added-table test): corrected; the criterion now allows the lines a new `[watch]` table adds.
- F019 (refusal log line wording): no change. A note; the log line is the load's established behavior.
- F020 (known-keys reflection vs D3): corrected. D1 states how `parse_key` walks `model_fields` and which annotations it unwraps; D3's rejection no longer cites the cost of reading annotations.
- F021 (`skip_as_root` marker): no change. A note for the task breakdown.
- F022 (walkthrough step 0 by hand): no change. A note.
- F023 (`report_errors` location): corrected; Interfaces Required names `error_boundary.py`.
- F024 (no test line for letter case): no change. A note; the success criterion and walkthrough step 2 cover it.
- F025 (architecture technology list, lock file): the lock file is resolved under F016. The architecture's list is not changed: a note.
- F026, F027, F028 (pass): no change.
- F029 (killed `set`, durability): the leftover is resolved under F012. No `fsync` added: a note.
- F030 (two stderr lines): no change. A note; the criterion asks for one `error:` line, which holds.
- F031 (line endings, tables): corrected by removing text. The line-ending claim is deleted (a new line in a CRLF file is written with LF), and a key may no longer name a table.
- F032 (reflection vs D3): same correction as F020.
- F033 (concurrent `set`): no change. The design already states the race is accepted and why.
- F034 (`read_key` reuse of `repository_key`): rejected. `repository_key` takes a `PullRequestRef`, and `--repository` gives a string; the data flow now states the rule without implying that function.
