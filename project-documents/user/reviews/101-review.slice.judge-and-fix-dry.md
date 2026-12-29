---
docType: review
layer: project
reviewType: slice
slice: judge-and-fix-dry
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/101-slice.judge-and-fix-dry.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261124
dateUpdated: 20261124
reviewedSha: 50a5bf4d6481e3692eaa51a8e4f1b3d2fa74f3a0
reviewedBlob: 35e423ad80d417c5a6afd8e491d63510a0b56882
reviewedBlobCurrent: false
revision_number: 2
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 65
injected:
  - key: input
    path: "project-documents/user/slices/101-slice.judge-and-fix-dry.md"
    chars: 50785
    sha256: cda05e7ba0e86c69eee2343314bbdc118a46118b2f0feab86ef298970e915bd4
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 10971
    sha256: 7959eb6c08e35d707d66f986a015f04a4122240d32040de5f2ec223a30016c4a
    whole: true
filesRead:
  - "src/review_agent/process/command_runner.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/host/github_mapping.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/github_responses/pull_request_node.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/port/pull_request_state.py"
  - "src/review_agent/host/github_responses/viewer_data.py"
  - "src/review_agent/findings/select.py"
  - "src/review_agent/findings/finding_selection.py"
  - "src/review_agent/findings/finding.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/findings/finding_comment.py"
  - "src/review_agent/findings_report.py"
  - "src/review_agent/round_record/__init__.py"
  - "src/review_agent/logins.py"
  - "src/review_agent/target.py"
  - "src/review_agent/process/__init__.py"
  - "src/review_agent/process/command_result.py"
  - "src/review_agent/log_formatter.py"
  - "src/review_agent/config/path.py"
  - "tests/support/replaying_runner.py"
  - "tests/test_imports.py"
  - "tests/test_process.py"
  - "tests/test_config.py"
  - "tests/test_cli.py"
  - "tests/test_review_state.py"
  - "tests/test_github_queries.py"
  - "tests/test_github_responses.py"
  - "tests/support/gh.py"
  - "tests/fixtures/github/pull-request.json"
  - "tests/test_findings_report.py"
  - "tests/load/test_subprocess_output_load.py"
  - "pyproject.toml"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - "tests/test_cli_smoke.py"
  - "tests/test_github_host.py"
searches:
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit/project-documents/../"
  - "grep review_agent in ."
  - "list_files src/review_agent/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep setLevel|basicConfig|getLogger\\( in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files **/squadron*/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/*100* in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^### D[0-9]+ in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - "grep ^#+ |^Status|Squadron|squadron in /Users/manta/source/repos/manta/agent-kit/project-documents/user/notes/100-squadron-interfaces.review-agent.md"
  - "grep RecordedCall|\\.run\\(|env=|assert_all_called|gh_env|GH_ENV_OVERRIDES|NO_COLOR in /Users/manta/source/repos/manta/agent-kit"
  - "grep PullRequest\\(|RepositoryConfig\\(|\\[repositories|reviewers\\s*=|CONFIG\\b|VALID\\b|write_config|config_file in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep _kill_and_reap|REAP|child\\.wait|unbounded|reap in /Users/manta/source/repos/manta/agent-kit/project-documents/user/reviews/100-review.code.project-scaffold-and-findings.md"
sectionsInDocument: 38
sectionsCovered: 32
sectionsNotCovered:
  - "Technical Decisions"
  - "D3 \u2014 Workspace: a lock, a bare clone and one worktree per pull request"
  - "D4 \u2014 One isolated environment for everything run in the worktree"
  - "D9 \u2014 The own review sees the change through a snapshot commit"
  - "D10 \u2014 `CommandRunner` gains a working directory, stdin and a group kill"
  - "D11 \u2014 A failure after the worker starts is carried, not thrown away"
effort: xhigh
turns: 66
promptTokens: 1563575
cachedTokens: 1347749
cacheWriteTokens: 215792
completionTokens: 154886
durationSeconds: 1054.6
costUsd: 0.542584
costBasis: provider
runId: run-20261124-p4-ef355206
squadronVersion: 0.24.38
findings:
  - id: F001
    severity: pass
    category: alignment
    summary: "Round steps and slice-101 scope match the architecture and the plan"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:127-145"
  - id: F002
    severity: pass
    category: alignment
    summary: "The list of affected existing tests is complete"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:187"
  - id: F003
    severity: concern
    category: correctness
    summary: "Progress lines cannot appear as designed: the logger level is never set"
    location: "src/review_agent/cli.py:48-55"
  - id: F004
    severity: concern
    category: operator-walkthrough
    summary: "A first run on a clean machine fails at the lock, because nothing creates the state directory"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:209"
  - id: F005
    severity: concern
    category: sequencing
    summary: "The snapshot comparison is not ordered before the first git call that reads the worktree"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:134-143"
  - id: F006
    severity: concern
    category: state-killed-partway
    summary: "A killed parent leaves the worker child running, and nothing in the design stops it"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:304-306"
  - id: F007
    severity: concern
    category: integration
    summary: "Slice 102's commit would fail the exit comparison that D8 describes"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:286"
  - id: F008
    severity: concern
    category: correctness
    summary: "D8 says nothing in the clone changes, but its snapshot covers only part of the clone"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:282-284"
  - id: F009
    severity: concern
    category: error-handling
    summary: "CommandDirectoryError and the exit-time comparison can escape the report path"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:311-312"
  - id: F010
    severity: concern
    category: correctness
    summary: "The own-review exit policy passes `sq`'s error output to the worker as a review"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:297"
  - id: F011
    severity: concern
    category: security
    summary: "`pass_env` can override the isolated environment and point the worker at host credentials"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:225-230"
  - id: F012
    severity: concern
    category: architecture-alignment
    summary: "`pass_env` lets the person widen the worker's environment beyond the architecture's rule"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:183"
  - id: F013
    severity: concern
    category: proportionality
    summary: "The design is heavier than an effort-4/5 dry run needs, and it names cuts"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:83-94"
  - id: F014
    severity: note
    category: under-specification
    summary: "Timeouts, limits and identity values are named without values"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:219"
  - id: F015
    severity: note
    category: failure-timing
    summary: "Refusals that depend on configuration happen after the clone"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:277"
  - id: F016
    severity: note
    category: scope
    summary: "Forks are refused beyond what the architecture states"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:202"
  - id: F017
    severity: note
    category: alignment
    summary: "The reversal of slice 100's rule for read-only `findings` has a cost"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:186"
  - id: F018
    severity: note
    category: duplication
    summary: "The gh environment is defined twice, and the two definitions already differ"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:228"
  - id: F019
    severity: note
    category: input-validation
    summary: "Path segments `.` and `..` reach the state-directory paths and the deletions"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:151-153"
  - id: F020
    severity: note
    category: error-handling
    summary: "D11 says \"log them\" without the project's logging rule"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:311"
  - id: F021
    severity: note
    category: consistency
    summary: "A failed setup contradicts the output contract"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:410"
  - id: F022
    severity: note
    category: verification
    summary: "Squadron-dependent claims could not be checked in this checkout"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:83-94"
  - id: F023
    severity: note
    category: testability
    summary: "The test seam for the child is not in the API"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:463"
  - id: F024
    severity: note
    category: dependency-direction
    summary: "The worker package's initialiser must not import the child"
    location: "project-documents/user/slices/101-slice.judge-and-fix-dry.md:110-111"
---

# Review: slice — slice 101

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [PASS] Round steps and slice-101 scope match the architecture and the plan

Data Flow steps 1 to 5 cover architecture steps 1 to 8 and each is backed by a decision: D2 for the refusals, D3 for the workspace, D7 for the worker, D9 for the own review. Nothing is written to the host. Every item the plan entry for 101 assigns is present: refresh, worktree, setup, a child process with no host credential, one retry, the no-commit check (D8), the own review and checks with one pass back each, and the printed verdicts, replies and change. Closing crashed rounds and the nothing-to-answer write are deferred to 102, as the plan says (`project-documents/user/architecture/100-slices.review-loop.md`, entries 101 and 102).

### [PASS] The list of affected existing tests is complete

I searched `tests/` for every `RepositoryConfig(`, `PullRequest(`, config section and recorded GraphQL fixture. The sites are `tests/test_config.py` (`VALID`), `tests/test_cli.py` (`CONFIG`), `tests/test_review_state.py` (`CONFIG`), `tests/test_findings_report.py` (`RepositoryConfig` and the positional `PullRequest`) and `tests/fixtures/github/pull-request.json`. D1 (line 187) and D2 (line 205) name all of them. `RecordedCall` is built only in `tests/support/replaying_runner.py`.

### [CONCERN] Progress lines cannot appear as designed: the logger level is never set

D11 (line 315) and walkthrough step 4 (line 504) expect INFO progress lines on stderr once `respond` raises the `review_agent` handler to INFO. The handler is created at ERROR (`cli.py:52`), and the only `setLevel` call in `src/` is on that handler. The `review_agent` logger has no level, so it inherits the root's WARNING. `logger.info` checks the effective level first and drops the record before any handler sees it. The design must also set the logger's own level to INFO, and do so after the callback has run.

### [CONCERN] A first run on a clean machine fails at the lock, because nothing creates the state directory

`open_worktree` takes a flock on `<state dir>/lock` before anything else. The state directory (line 149) does not exist on a clean machine, and the design never creates it. Python's `open` does not create parent directories, so the open fails. The OSError rule (line 218) turns it into a `WorkspaceError`, so walkthrough step 4, the first run that reaches `open_worktree`, stops before any clone. `isolation/` (line 231) has the same parent problem. The design should say which directories it creates, with their parents, and in which order.

### [CONCERN] The snapshot comparison is not ordered before the first git call that reads the worktree

Line 143 says the snapshot is compared after each worker call. But step 1 reads the answer with `changed` (line 134; `read_answer(message, findings, changed)` at line 256). `changed` comes from `tree_id()`, which runs `git add --all` in the worktree (line 370). That git call applies clean filters that the clone's `config` names, and the worker can write that file. The design does not say the comparison comes first. As written, a worker-written `filter.<name>.clean` runs inside review-agent before D8 can detect it. State that the comparison is the first step after the worker returns, before any git call in the worktree, and test it with a scripted worker that edits the clone's config.

### [CONCERN] A killed parent leaves the worker child running, and nothing in the design stops it

The child runs in its own session (`start_new_session=True`, `src/review_agent/process/subprocess_runner.py:44`). The design kills its group only from the parent's cleanup (D10). If the parent is killed with SIGKILL or power is lost, or the terminal closes and sends SIGHUP (which ends Python without cleanup and does not reach the child's session), the child keeps running with shell and file tools in the worktree. The lock is released because the OS closes it, and the child does not hold it (Popen closes inherited descriptors by default). The next run then takes the lock, sees the marker and deletes the clone (line 287), and removes the leftover worktree (line 216), while the orphan may still be writing there. The success criterion at line 447 covers only success, failure and Ctrl-C. Record the child's process group in the state directory and kill it before the next run starts, or have the child exit when its stdin closes. Add a test that kills the parent.

### [CONCERN] Slice 102's commit would fail the exit comparison that D8 describes

D8's per-run comparison includes the worktree's HEAD (line 284) and deletes the clone on any difference (line 286). Slice 102 commits inside the `open_worktree` block (line 420), and line 470 promises it can do so "without changing either". A commit moves the worktree's HEAD, so the exit comparison fails on every successful round. Either the snapshot must exclude the parent's own commit, with the mechanism stated, or lines 420 and 470 must be changed.

### [CONCERN] D8 says nothing in the clone changes, but its snapshot covers only part of the clone

The heading promises that nothing in the clone changes. The snapshot compares HEAD, refs, `config`, `hooks/` and `info/`. The worker, running as the same OS user, can still change `objects/info/alternates`, which makes the clone borrow objects from another repository (`info/` covers only `clone/info/`). It can also change the worktree's administrative directory, `clone/worktrees/<name>/` (index, gitdir, commondir). Either narrow the heading to what is compared, or extend the snapshot. Slice 105's "not writable" requirement (line 422) must then cover the same paths.

### [CONCERN] CommandDirectoryError and the exit-time comparison can escape the report path

D10 adds `CommandDirectoryError` (line 303), and `Worktree.run` raises the runner's errors (line 121). D11 says the round functions catch `CommandStartError`, `CommandTimedOutError` and `CommandOutputError` (line 311), and that every error a step can raise is one of the four `failure` types (line 312). A worktree directory removed by hand between steps raises `CommandDirectoryError` from the own review or a check. That is none of the four, so it escapes `prepare_round` with no report, against line 446. Separately, the exit comparison in `open_worktree` (line 286) runs after `prepare_round` returns. A difference found there raises out of the block, and `run_dry_round` has no `DryRound` to print. Add `CommandDirectoryError` to the caught list, and decide how an exit-time failure is reported.

### [CONCERN] The own-review exit policy passes `sq`'s error output to the worker as a review

D9 sends the own review's output to the worker whatever the exit code. The design's own fact (line 94) says `sq review code` exits 2 on a FAIL verdict and 1 on an error. So a bad `--model` (which line 179 warns about) or a missing Squadron sign-in exits 1. The worker then receives Squadron's error text as the review and is called again, and the report shows "Own review: exit 1" as if the run were normal. Treat exit 1 from the own-review tool as an `OwnReviewError`, and state the exit-code meaning for the tool the design names. Walkthrough step 6 (line 516) should follow from that.

### [CONCERN] `pass_env` can override the isolated environment and point the worker at host credentials

D4 says `build_isolated_env` returns exactly the listed keys and sets `GH_CONFIG_DIR` to the empty `isolation/gh` directory (line 228). `DENIED_ENV_NAMES` (line 230) does not include `GH_CONFIG_DIR`, `GH_PROMPT_DISABLED`, `HOME` or any other key the function sets. So `pass_env = ["GH_CONFIG_DIR"]`, a name line 183 allows, can point the worker's `gh` at the person's configuration, whose `hosts.yml` holds the token when no keychain is used. The design does not say how a collision resolves. Reject `pass_env` names that the function sets, add the `GH_` configuration names to the denied list, and add a collision test. The exact-keys test (line 456) would not catch this case.

### [CONCERN] `pass_env` lets the person widen the worker's environment beyond the architecture's rule

The architecture gives the worker "the model credentials the provider profile needs, and no credential for the host" (`project-documents/user/architecture/100-arch.review-loop.md`, subsystem 5, line 37). Line 183 allows the profile's credential variables, which matches, and also "whatever the setup command and the checks need from the network", which the architecture does not list. Nothing ties a `pass_env` name to the profile, and the only check is a denylist (line 230). Such a denylist is the approach D4 rejects for the parent's environment (line 233: "wrong the day a new token variable appears"). A name such as `GITHUB_PAT` is accepted. Use an allowlist, or amend the architecture's environment rule to name the network variables.

### [CONCERN] The design is heavier than an effort-4/5 dry run needs, and it names cuts

Eleven decisions and about 550 lines, for a command that prints a report. Cut or defer, in order of size:
1. "Interfaces Required" (lines 83-94) restates `user/notes/100-squadron-interfaces.review-agent.md` and facts from other sessions. Keep the facts the code depends on (the D2 fields, the D3 `-c` settings, the empty-helper check) and point to the notes for the rest.
2. The automatic "remake the clone once" after a failed fetch (line 212). The architecture says clones "can be deleted and are made again" (`100-arch.review-loop.md`, line 89), so a `WorkspaceError` naming the path meets it.
3. Progress lines (lines 315 and 504). The plan entry does not ask for them. Drop them and edit step 4, or keep them with the logger fix above.
4. The `ref` argument of `open_worktree` (lines 120 and 342) duplicates `pull_request.ref` (`src/review_agent/host/port/pull_request.py:15`).
The snapshot and the lock stay: the architecture's no-commit and one-at-a-time rules need them.

### [NOTE] Timeouts, limits and identity values are named without values

`GIT_NETWORK_TIMEOUT_SECONDS` and `GIT_LOCAL_TIMEOUT_SECONDS` (line 219), `FEEDBACK_OUTPUT_LIMIT` (line 241) and the commit identity values (line 293) are constants with no values given. The git hang behaviour and the truncation tests depend on them.

### [NOTE] Refusals that depend on configuration happen after the clone

Line 71 says a profile of another provider type "is refused with an error naming the type". But the type is read inside the child (lines 271-277), which runs at worker call 1, after `open_worktree` and the setup command. Likewise `build_isolated_env` raises `ConfigError` for an unset `pass_env` name (line 347), and the design does not say whether that happens before or after the clone and fetch. Say where each check runs, and move checks that can run earlier before the first git call.

### [NOTE] Forks are refused beyond what the architecture states

Architecture Data Flow step 2 (`100-arch.review-loop.md`, line 55) refuses a pull request "whose branch the operator cannot push to". The design refuses every fork (lines 70 and 202), including forks where the operator has write access. The reason is sound, since the clone is of the configured repository, but the architecture does not state the narrowing. Record it in the architecture or raise it with the PM.

### [NOTE] The reversal of slice 100's rule for read-only `findings` has a cost

The design makes every new key required at load, so `findings` (read-only) fails on a slice-100 configuration until `checks` and `worker` are added. The reversal is stated, and the architecture's rule that a missing required value is an error naming the key (`100-arch.review-loop.md`, subsystem 2) supports it. It does change what a read-only command needs, and that should be called out in the walkthrough.

### [NOTE] The gh environment is defined twice, and the two definitions already differ

`GH_PROMPT_DISABLED` and `GH_NO_UPDATE_NOTIFIER` are set by `GH_ENV_OVERRIDES` (`src/review_agent/host/github.py:41-45`) and again by D4. `GitHubHost` also sets `NO_COLOR`, and D4 does not. Build both from one constant, and state whether the checks should get `NO_COLOR`.

### [NOTE] Path segments `.` and `..` reach the state-directory paths and the deletions

The URL parser accepts `.` and `..` as owner or repository (`src/review_agent/target.py:12-13`), and the configuration key check accepts them too (`src/review_agent/config/config.py:35`). D3 builds clone, worktree and marker paths from these segments and deletes at them (lines 211, 216, 217). The effect stays under the state directory, but the design should refuse such segments in one place.

### [NOTE] D11 says "log them" without the project's logging rule

The round functions catch the runner errors and record them as `problem`. The project's rule requires either a re-raise after `logger.exception`, or a specific catch with a comment saying why swallowing is correct. Say that these are logged with `logger.exception` at ERROR, as D3 does (line 218), and why recording them is correct.

### [NOTE] A failed setup contradicts the output contract

Line 410 says the Setup, Own review and Checks lines are "always printed". Line 314 says setup errors are raised directly, and line 132 makes a non-zero setup exit a `SetupFailedError`. So a failed setup prints nothing, and the Setup line never appears for it. Choose one: print the report with `Setup: failed`, or allow the setup line to be absent on failure.

### [NOTE] Squadron-dependent claims could not be checked in this checkout

`squadron-ai` is not installed in this checkout, so the claims about `resolve_effective_tools`, `composer.py`, `tool_names.py`, the `sq review code` flags and exit codes, and `sdk_type` (lines 92-94 and 271-278) were not checked. Re-check them at implementation time, as line 85 requires.

### [NOTE] The test seam for the child is not in the API

Line 463 tests `worker/child.py` "with a stub provider in place of Squadron's lookup", but no function or parameter in the API contracts (lines 322-365) names that seam. Name the function the test replaces, or the parameter it passes.

### [NOTE] The worker package's initialiser must not import the child

`tests/test_imports.py` (lines 4-26) asserts that importing the listed packages loads neither `typer` nor `review_agent.cli`. Squadron depends on Typer (`project-documents/user/slices/100-slice.project-scaffold-and-findings.md:146`), and `worker/child.py` is the only module that imports Squadron. Line 187 adds the new packages to `MODULES`. If `worker/__init__.py` re-exports the child, that test fails. The design should say the initialiser does not import the child.

### Run Digest

- Response length: 26330 chars
- Response is newline-free: no
- Tool calls made: 65
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 66
- Tokens — prompt / cached / cache write / completion / reasoning: 1563575 / 1347749 / 215792 / 154886 / not computed
- Duration: 1054.6 s
- Cost: $0.54 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 24
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 24
- Finding-shaped matches — surviving validation: 24

### Raw Response

I'll check the design against the slice 100 code it changes. The two documents are given in full, so I'm working from them and opening only the code.
The slice 100 code is under `src/review_agent/`. I'll read the modules this design changes, plus the tests and fixtures that pin them.
Several things are already visible: `CommandRunner.run` has no `cwd` or `stdin_text`, `_kill_and_reap` has an unbounded final `child.wait()`, and `cli.py` sets the logger handler to ERROR without setting a logger level. I'll read the config, host and error modules next.
Slice 100's `RepositoryConfig` has only `reviewers`, and `PullRequest` has no permission or cross-repository fields, as the design says. Next are the host mapping, the GraphQL query and its response models, and the state enum.
The host layer matches the design's description: `PullRequestNode` has no cross-repository or permission fields, the query is the one the design quotes, and `gh_env()` already duplicates the `GH_PROMPT_DISABLED` and `GH_NO_UPDATE_NOTIFIER` values. Next I'll check the findings and round-record modules that `respond` consumes (`unanswered_findings`, `Verdict`, `RoundRecordLookup`).
`unanswered_findings` and `Verdict` match what the design cites. Next I'll check the round-record model, which refusals 6 and 7 read.
`findings_report.py` shows that `author_login` can be `None` for a deleted user, so refusal 2 needs a rule for that case. I'll check `login_in`, the target ref fields that the state paths use, and the process package exports.
`login_in(None, …)` returns False, so a deleted author refuses under refusal 2 without extra code. The process package exports only `CommandRunner` and `SubprocessCommandRunner`, which means the design's new runner signature has to be carried through every implementation. Next are the test support and the tests that pin the current runner, the config and the pull-request query.
The existing tests pin the things the design changes: `test_imports.py` lists the module packages, `replaying_runner.py` has no `cwd` or `stdin_text`, and the config and CLI tests use the old section shape. I'll check the query and fixture pins, the positional `PullRequest` construction, and the subprocess load test.
The existing tests match the design's list of affected tests. One gap is the `findings_report` test that builds `PullRequest` positionally, which the design already plans for. Next I'll check the remaining pins: the log-level setup, the `env` assertions, `pyproject.toml`, and the slice plan entries for 101 and 102, which the design cites.
Two items need checking. First, nothing in `src/` sets a logger level, so the design's INFO progress lines depend on a level that is never set. Second, the design calls Squadron and the notes file "checked", so I'll see whether either is in the tree. I'll also check the slice 100 decisions the design cites by number.
Squadron is not installed in this repo, so the design's Squadron claims cannot be checked here. The notes file it cites does exist. I'll read the slice 100 decisions it relies on (D3, D6, D8) and the notes file's scope.
The notes file confirms that the design's Squadron facts come from a 0.24.37 read, and the slice 100 decisions it cites say what the design says they say. Next I'll find every caller of the runner and every test that builds `RecordedCall` or pins `env`, since the design changes both.
The runner, the replaying runner and the `gh` env all match what I expected. Next I'll confirm the design's list of affected tests is complete. Any test that builds a `RepositoryConfig`, a `PullRequest` or a config section and is not on that list would fail after the change.
The affected-test list in the design matches the code: `test_config.py`, `test_cli.py`, `test_review_state.py`, `test_findings_report.py` and the fixture. The design also says D10 closes "the slice 100 code review's two notes" on `_kill_and_reap`, so I'll check what that review actually said.
## Summary
[CONCERNS]

The design follows the architecture's round steps and boundaries and the slice plan's entry for 101. The list of existing tests it changes matches the code. Its defects sit in the details that the first real run and slice 102 depend on. The progress lines cannot print as written. A clean machine cannot take the lock. The snapshot comparison is not ordered before git reads the worktree. A killed parent leaves the worker running. Slice 102's commit would fail the exit comparison. The own review sends a tool error to the worker as a review. `pass_env` can override the isolated `gh` directory. The design is also heavier than a dry run needs. The Squadron claims could not be checked here, because `squadron-ai` is not installed in this checkout.

## Findings

### [PASS] Round steps and slice-101 scope match the architecture and the plan
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:127-145
category: alignment
Data Flow steps 1 to 5 cover architecture steps 1 to 8 and each is backed by a decision: D2 for the refusals, D3 for the workspace, D7 for the worker, D9 for the own review. Nothing is written to the host. Every item the plan entry for 101 assigns is present: refresh, worktree, setup, a child process with no host credential, one retry, the no-commit check (D8), the own review and checks with one pass back each, and the printed verdicts, replies and change. Closing crashed rounds and the nothing-to-answer write are deferred to 102, as the plan says (`project-documents/user/architecture/100-slices.review-loop.md`, entries 101 and 102).

### [PASS] The list of affected existing tests is complete
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:187
category: alignment
I searched `tests/` for every `RepositoryConfig(`, `PullRequest(`, config section and recorded GraphQL fixture. The sites are `tests/test_config.py` (`VALID`), `tests/test_cli.py` (`CONFIG`), `tests/test_review_state.py` (`CONFIG`), `tests/test_findings_report.py` (`RepositoryConfig` and the positional `PullRequest`) and `tests/fixtures/github/pull-request.json`. D1 (line 187) and D2 (line 205) name all of them. `RecordedCall` is built only in `tests/support/replaying_runner.py`.

### [CONCERN] Progress lines cannot appear as designed: the logger level is never set
location: src/review_agent/cli.py:48-55
category: correctness
D11 (line 315) and walkthrough step 4 (line 504) expect INFO progress lines on stderr once `respond` raises the `review_agent` handler to INFO. The handler is created at ERROR (`cli.py:52`), and the only `setLevel` call in `src/` is on that handler. The `review_agent` logger has no level, so it inherits the root's WARNING. `logger.info` checks the effective level first and drops the record before any handler sees it. The design must also set the logger's own level to INFO, and do so after the callback has run.

### [CONCERN] A first run on a clean machine fails at the lock, because nothing creates the state directory
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:209
category: operator-walkthrough
`open_worktree` takes a flock on `<state dir>/lock` before anything else. The state directory (line 149) does not exist on a clean machine, and the design never creates it. Python's `open` does not create parent directories, so the open fails. The OSError rule (line 218) turns it into a `WorkspaceError`, so walkthrough step 4, the first run that reaches `open_worktree`, stops before any clone. `isolation/` (line 231) has the same parent problem. The design should say which directories it creates, with their parents, and in which order.

### [CONCERN] The snapshot comparison is not ordered before the first git call that reads the worktree
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:134-143
category: sequencing
Line 143 says the snapshot is compared after each worker call. But step 1 reads the answer with `changed` (line 134; `read_answer(message, findings, changed)` at line 256). `changed` comes from `tree_id()`, which runs `git add --all` in the worktree (line 370). That git call applies clean filters that the clone's `config` names, and the worker can write that file. The design does not say the comparison comes first. As written, a worker-written `filter.<name>.clean` runs inside review-agent before D8 can detect it. State that the comparison is the first step after the worker returns, before any git call in the worktree, and test it with a scripted worker that edits the clone's config.

### [CONCERN] A killed parent leaves the worker child running, and nothing in the design stops it
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:304-306
category: state-killed-partway
The child runs in its own session (`start_new_session=True`, `src/review_agent/process/subprocess_runner.py:44`). The design kills its group only from the parent's cleanup (D10). If the parent is killed with SIGKILL or power is lost, or the terminal closes and sends SIGHUP (which ends Python without cleanup and does not reach the child's session), the child keeps running with shell and file tools in the worktree. The lock is released because the OS closes it, and the child does not hold it (Popen closes inherited descriptors by default). The next run then takes the lock, sees the marker and deletes the clone (line 287), and removes the leftover worktree (line 216), while the orphan may still be writing there. The success criterion at line 447 covers only success, failure and Ctrl-C. Record the child's process group in the state directory and kill it before the next run starts, or have the child exit when its stdin closes. Add a test that kills the parent.

### [CONCERN] Slice 102's commit would fail the exit comparison that D8 describes
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:286
category: integration
D8's per-run comparison includes the worktree's HEAD (line 284) and deletes the clone on any difference (line 286). Slice 102 commits inside the `open_worktree` block (line 420), and line 470 promises it can do so "without changing either". A commit moves the worktree's HEAD, so the exit comparison fails on every successful round. Either the snapshot must exclude the parent's own commit, with the mechanism stated, or lines 420 and 470 must be changed.

### [CONCERN] D8 says nothing in the clone changes, but its snapshot covers only part of the clone
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:282-284
category: correctness
The heading promises that nothing in the clone changes. The snapshot compares HEAD, refs, `config`, `hooks/` and `info/`. The worker, running as the same OS user, can still change `objects/info/alternates`, which makes the clone borrow objects from another repository (`info/` covers only `clone/info/`). It can also change the worktree's administrative directory, `clone/worktrees/<name>/` (index, gitdir, commondir). Either narrow the heading to what is compared, or extend the snapshot. Slice 105's "not writable" requirement (line 422) must then cover the same paths.

### [CONCERN] CommandDirectoryError and the exit-time comparison can escape the report path
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:311-312
category: error-handling
D10 adds `CommandDirectoryError` (line 303), and `Worktree.run` raises the runner's errors (line 121). D11 says the round functions catch `CommandStartError`, `CommandTimedOutError` and `CommandOutputError` (line 311), and that every error a step can raise is one of the four `failure` types (line 312). A worktree directory removed by hand between steps raises `CommandDirectoryError` from the own review or a check. That is none of the four, so it escapes `prepare_round` with no report, against line 446. Separately, the exit comparison in `open_worktree` (line 286) runs after `prepare_round` returns. A difference found there raises out of the block, and `run_dry_round` has no `DryRound` to print. Add `CommandDirectoryError` to the caught list, and decide how an exit-time failure is reported.

### [CONCERN] The own-review exit policy passes `sq`'s error output to the worker as a review
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:297
category: correctness
D9 sends the own review's output to the worker whatever the exit code. The design's own fact (line 94) says `sq review code` exits 2 on a FAIL verdict and 1 on an error. So a bad `--model` (which line 179 warns about) or a missing Squadron sign-in exits 1. The worker then receives Squadron's error text as the review and is called again, and the report shows "Own review: exit 1" as if the run were normal. Treat exit 1 from the own-review tool as an `OwnReviewError`, and state the exit-code meaning for the tool the design names. Walkthrough step 6 (line 516) should follow from that.

### [CONCERN] `pass_env` can override the isolated environment and point the worker at host credentials
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:225-230
category: security
D4 says `build_isolated_env` returns exactly the listed keys and sets `GH_CONFIG_DIR` to the empty `isolation/gh` directory (line 228). `DENIED_ENV_NAMES` (line 230) does not include `GH_CONFIG_DIR`, `GH_PROMPT_DISABLED`, `HOME` or any other key the function sets. So `pass_env = ["GH_CONFIG_DIR"]`, a name line 183 allows, can point the worker's `gh` at the person's configuration, whose `hosts.yml` holds the token when no keychain is used. The design does not say how a collision resolves. Reject `pass_env` names that the function sets, add the `GH_` configuration names to the denied list, and add a collision test. The exact-keys test (line 456) would not catch this case.

### [CONCERN] `pass_env` lets the person widen the worker's environment beyond the architecture's rule
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:183
category: architecture-alignment
The architecture gives the worker "the model credentials the provider profile needs, and no credential for the host" (`project-documents/user/architecture/100-arch.review-loop.md`, subsystem 5, line 37). Line 183 allows the profile's credential variables, which matches, and also "whatever the setup command and the checks need from the network", which the architecture does not list. Nothing ties a `pass_env` name to the profile, and the only check is a denylist (line 230). Such a denylist is the approach D4 rejects for the parent's environment (line 233: "wrong the day a new token variable appears"). A name such as `GITHUB_PAT` is accepted. Use an allowlist, or amend the architecture's environment rule to name the network variables.

### [CONCERN] The design is heavier than an effort-4/5 dry run needs, and it names cuts
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:83-94
category: proportionality
Eleven decisions and about 550 lines, for a command that prints a report. Cut or defer, in order of size:
1. "Interfaces Required" (lines 83-94) restates `user/notes/100-squadron-interfaces.review-agent.md` and facts from other sessions. Keep the facts the code depends on (the D2 fields, the D3 `-c` settings, the empty-helper check) and point to the notes for the rest.
2. The automatic "remake the clone once" after a failed fetch (line 212). The architecture says clones "can be deleted and are made again" (`100-arch.review-loop.md`, line 89), so a `WorkspaceError` naming the path meets it.
3. Progress lines (lines 315 and 504). The plan entry does not ask for them. Drop them and edit step 4, or keep them with the logger fix above.
4. The `ref` argument of `open_worktree` (lines 120 and 342) duplicates `pull_request.ref` (`src/review_agent/host/port/pull_request.py:15`).
The snapshot and the lock stay: the architecture's no-commit and one-at-a-time rules need them.

### [NOTE] Timeouts, limits and identity values are named without values
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:219
category: under-specification
`GIT_NETWORK_TIMEOUT_SECONDS` and `GIT_LOCAL_TIMEOUT_SECONDS` (line 219), `FEEDBACK_OUTPUT_LIMIT` (line 241) and the commit identity values (line 293) are constants with no values given. The git hang behaviour and the truncation tests depend on them.

### [NOTE] Refusals that depend on configuration happen after the clone
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:277
category: failure-timing
Line 71 says a profile of another provider type "is refused with an error naming the type". But the type is read inside the child (lines 271-277), which runs at worker call 1, after `open_worktree` and the setup command. Likewise `build_isolated_env` raises `ConfigError` for an unset `pass_env` name (line 347), and the design does not say whether that happens before or after the clone and fetch. Say where each check runs, and move checks that can run earlier before the first git call.

### [NOTE] Forks are refused beyond what the architecture states
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:202
category: scope
Architecture Data Flow step 2 (`100-arch.review-loop.md`, line 55) refuses a pull request "whose branch the operator cannot push to". The design refuses every fork (lines 70 and 202), including forks where the operator has write access. The reason is sound, since the clone is of the configured repository, but the architecture does not state the narrowing. Record it in the architecture or raise it with the PM.

### [NOTE] The reversal of slice 100's rule for read-only `findings` has a cost
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:186
category: alignment
The design makes every new key required at load, so `findings` (read-only) fails on a slice-100 configuration until `checks` and `worker` are added. The reversal is stated, and the architecture's rule that a missing required value is an error naming the key (`100-arch.review-loop.md`, subsystem 2) supports it. It does change what a read-only command needs, and that should be called out in the walkthrough.

### [NOTE] The gh environment is defined twice, and the two definitions already differ
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:228
category: duplication
`GH_PROMPT_DISABLED` and `GH_NO_UPDATE_NOTIFIER` are set by `GH_ENV_OVERRIDES` (`src/review_agent/host/github.py:41-45`) and again by D4. `GitHubHost` also sets `NO_COLOR`, and D4 does not. Build both from one constant, and state whether the checks should get `NO_COLOR`.

### [NOTE] Path segments `.` and `..` reach the state-directory paths and the deletions
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:151-153
category: input-validation
The URL parser accepts `.` and `..` as owner or repository (`src/review_agent/target.py:12-13`), and the configuration key check accepts them too (`src/review_agent/config/config.py:35`). D3 builds clone, worktree and marker paths from these segments and deletes at them (lines 211, 216, 217). The effect stays under the state directory, but the design should refuse such segments in one place.

### [NOTE] D11 says "log them" without the project's logging rule
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:311
category: error-handling
The round functions catch the runner errors and record them as `problem`. The project's rule requires either a re-raise after `logger.exception`, or a specific catch with a comment saying why swallowing is correct. Say that these are logged with `logger.exception` at ERROR, as D3 does (line 218), and why recording them is correct.

### [NOTE] A failed setup contradicts the output contract
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:410
category: consistency
Line 410 says the Setup, Own review and Checks lines are "always printed". Line 314 says setup errors are raised directly, and line 132 makes a non-zero setup exit a `SetupFailedError`. So a failed setup prints nothing, and the Setup line never appears for it. Choose one: print the report with `Setup: failed`, or allow the setup line to be absent on failure.

### [NOTE] Squadron-dependent claims could not be checked in this checkout
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:83-94
category: verification
`squadron-ai` is not installed in this checkout, so the claims about `resolve_effective_tools`, `composer.py`, `tool_names.py`, the `sq review code` flags and exit codes, and `sdk_type` (lines 92-94 and 271-278) were not checked. Re-check them at implementation time, as line 85 requires.

### [NOTE] The test seam for the child is not in the API
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:463
category: testability
Line 463 tests `worker/child.py` "with a stub provider in place of Squadron's lookup", but no function or parameter in the API contracts (lines 322-365) names that seam. Name the function the test replaces, or the parameter it passes.

### [NOTE] The worker package's initialiser must not import the child
location: project-documents/user/slices/101-slice.judge-and-fix-dry.md:110-111
category: dependency-direction
`tests/test_imports.py` (lines 4-26) asserts that importing the listed packages loads neither `typer` nor `review_agent.cli`. Squadron depends on Typer (`project-documents/user/slices/100-slice.project-scaffold-and-findings.md:146`), and `worker/child.py` is the only module that imports Squadron. Line 187 adds the new packages to `MODULES`. If `worker/__init__.py` re-exports the child, that test fails. The design should say the initialiser does not import the child.

## Coverage
- Overview: checked scope against architecture steps 1 to 8 and the plan entry for 101.
- Value: checked the dry-run and prepared-round claims against architecture line 70 and the plan.
- Technical Scope: checked included and excluded items against the plan entries for 101 and 102; forks and providers flagged.
- Dependencies: checked frontmatter dependencies against the plan; flagged the unverified Squadron claims.
- Prerequisites: checked `git`, `gh`, `claude`, `sq` and the Squadron pin against `pyproject.toml`; the pin is planned, not present.
- Interfaces Required: checked against the notes file it cites; restatement flagged as a cut; Squadron claims not verifiable here.
- Architecture: checked the module layout and names against `src/review_agent/`.
- Component Structure: checked new and changed modules, errors and test-import constraint against the code.
- One runner, two environments: checked the runner ownership and the seam against `process/` and `cli.py`.
- Data Flow: checked read order against `review_state.py`, the refusal placement, and the `changed` dependency (sequencing finding).
- State Management: checked the state paths; flagged the clean-start and orphaned-worker gaps.
- D1 — Configuration keys: checked keys against `config/` and the reversal; flagged `pass_env` and the placeholders.
- D2 — Refusals: checked refusal inputs against `round_record/`, `findings/`, `host/port`, and the GraphQL query and mapping; `login_in(None)` refuses.
- D3 — Workspace: checked the lock, clone, refresh, environment and failure rules; flagged clean-start, path segments and the timeout values.
- D4 — One isolated environment: checked against `host/github.py`'s environment; flagged the `GH_CONFIG_DIR` collision and the duplicate definition.
- D5 — Each worker call stands alone: checked the prompt content against `Finding` and `FindingComment`; no defects beyond the missing constant value.
- D6 — The worker's answer: checked against `Verdict` and the retry rule; the `changed` ordering is flagged.
- D7 — The worker process and Squadron: checked against the runner's start-new-session behaviour and the child boundary; provider-check timing flagged.
- D8 — Nothing in the clone changes: checked the snapshot against the layout; ordering, coverage and the slice-102 conflict flagged.
- D9 — The own review: checked the snapshot-commit mechanism and the exit-code policy; `sq` exit 1 flagged.
- D10 — CommandRunner: checked against `process/command_runner.py` and `subprocess_runner.py` (stdin, the unbounded final wait, the timeout-only kill); the review notes it cites match.
- D11 — Failures carried: checked the failure list against the D10 errors; `CommandDirectoryError` and the exit-time path flagged; logging rule noted.
- Implementation Details: checked the signatures against the existing types.
- API Contracts: checked against `PullRequest`, `RepositoryConfig`, `RoundRecordLookup`, `Finding` and `Verdict`; missing test seam flagged.
- Command output: checked the lines against the D-sections; setup-failure contradiction flagged.
- Integration Points: checked the consumed slice-100 names against the code (all present); the slice-102 claim fails.
- Provides to Other Slices: checked each named item for 102, 103 and 105; the 102 claim fails.
- Consumes from Other Slices: checked each named slice-100 item and changed item against the code and tests; they match.
- Success Criteria: checked each criterion against the decisions; the criteria on failure reporting and no host writes are flagged.
- Functional Requirements: checked each criterion against the D-sections and the walkthrough.
- Technical Requirements: checked the named tests and the replaying-runner change against the existing tests.
- Integration Requirements: checked the slice-102 promise (fails) and the `findings` compatibility claim (matches).
- Verification Walkthrough: walked steps 1 to 8 against the code; step 2 refusal order and step 4 progress lines flagged, and step 4 fails on a clean machine.
- Risk Assessment: checked the risk against the architecture's Authority section; consistent.
- Technical Risks: checked against the Squadron interface notes; not verifiable here.
- Mitigation Strategies: the child-first spike is a sound mitigation; no finding.
- Implementation Notes: checked the build order; the child spike and the workspace order are sound.
- Development Approach: checked the suggested order against the dependencies; no finding.
- Special Considerations: checked the stated limits and model-spend count (at most four worker calls, one own review); consistent.

## Resolution

Resolved 20261124 in `project-documents/user/slices/101-slice.judge-and-fix-dry.md`. No GitHub issue could be filed: the repository has no GitHub remote.

- [pass] Round steps and scope match the architecture and the plan: no change.
- [pass] The list of affected existing tests is complete: no change.
- [concern] Progress lines, logger level never set: fixed. D11 now has `respond` set both the `review_agent` logger's level and its handler's level to `INFO`, after the callback.
- [concern] First run fails at the lock: fixed. D3 creates the state directory with its parents before the lock, and the other directories with their parents when first needed; a test covers a first run.
- [concern] Snapshot comparison not ordered before the first git call: fixed. Data Flow and D8 make the comparison the first thing after a call returns, files before git parts; a test has a worker write a clean filter that must never run.
- [concern] A killed parent leaves the worker child running: fixed. D7 gives the child a thread that kills its own process group when its parent is gone; a criterion and a test kill the parent.
- [concern] Slice 102's commit would fail the exit comparison: fixed. D8's per-run comparison leaves out the worktree's `HEAD`.
- [concern] D8's heading promises more than the snapshot covers: fixed. The heading is now "The clone snapshot", `objects/info` is added, and what is not compared is stated; slice 105 must make the whole clone directory unwritable to the worker.
- [concern] `CommandDirectoryError` and the exit-time comparison escape the report: fixed. D11 catches `CommandDirectoryError`; an exit-time difference deletes the clone and is logged at `ERROR` without raising.
- [concern] Own-review exit policy passes `sq`'s error output to the worker: fixed. D9: exit 0 or 2 means the review ran; any other code is an `OwnReviewError`. Walkthrough step 6 follows.
- [concern] `pass_env` can override the isolated environment: resolved by removing `pass_env`. D4's environment is a fixed list that no configuration key adds to.
- [concern] `pass_env` widens the worker's environment beyond the architecture: resolved by the same removal. D4 copies a fixed set of proxy and certificate names. Passing any other variable is deferred in Technical Scope (issue not filed).
- [concern] Design heavier than needed: applied cuts 1, 2 and 4 (Interfaces Required trimmed to what the code depends on, no automatic clone remake after a failed fetch, `ref` dropped from `open_worktree`). Cut 3 rejected: progress lines are kept with the logger fix, because a worker call can run for an hour.
- [note] Constants without values: fixed. Git timeouts 600 and 60 seconds, `FEEDBACK_OUTPUT_LIMIT` 20,000 characters, identity `review-agent` and `review-agent@localhost`.
- [note] Configuration-dependent refusals after the clone: the unset `pass_env` case is gone with `pass_env`. The provider-type check stays in the child, and D7 now says where it runs and why: only the child may read Squadron's profiles.
- [note] Forks refused beyond the architecture: D2 records the narrowing and that it is raised with the Project Manager. The architecture was not edited.
- [note] Cost of reversing slice 100's rule for `findings`: no change. Walkthrough step 2 already says a slice 100 configuration no longer loads and that `findings` names the missing keys.
- [note] gh environment defined twice: fixed. D4 uses slice 100's `GH_ENV_OVERRIDES` from a shared module, so the commands also get `NO_COLOR=1`.
- [note] `.` and `..` path segments: fixed. `parse_pull_request_url` refuses them, with a test.
- [note] D11 "log them": fixed. D11 names `logger.exception` and why the errors are recorded and not raised again.
- [note] Failed setup contradicts the output contract: fixed. A failed setup prints no report; the three lines are required in every report that is printed.
- [note] Squadron claims not checkable in this checkout: D7 and D9 now name the Squadron file each rule was read from, and Interfaces Required says each is read again at the pinned version before code is written.
- [note] Test seam for the child not in the API: fixed. `load_provider` and `run_agent` are in API Contracts and D7.
- [note] Worker package initialiser must not import the child: fixed, stated in Component Structure.
