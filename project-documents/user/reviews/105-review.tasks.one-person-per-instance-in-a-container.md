---
docType: review
layer: project
reviewType: tasks
slice: one-person-per-instance-in-a-container
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261201
dateUpdated: 20261201
reviewedSha: 99a78ec4ccf4844b03ef70bf06568dc89f5be1ed
reviewedBlob: 83d06a45b0180fe1cd501a9427f3b802ea031a21
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md"
    chars: 37599
    sha256: cd4e5aae661427816607b0309e0c112c9d1e7f5428fd16397e5317297edfd00f
    whole: true
  - key: against
    path: "project-documents/user/slices/105-slice.one-person-per-instance-in-a-container.md"
    chars: 41559
    sha256: 0ad37dece75501ca9c772cde3dc7054e7ea581172b541fe5c4c1db2da687a506
    whole: true
filesRead:
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/workspace_paths.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/run_git.py"
  - "src/review_agent/process/command_runner.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/process/__init__.py"
  - "src/review_agent/process/runner_errors.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/config/path.py"
  - "src/review_agent/cli.py"
  - "tests/support/recording_runner.py"
  - "tests/support/replaying_runner.py"
  - "tests/support/workspace_setup.py"
  - "tests/support/round_helpers.py"
  - "tests/support/run_stage.py"
  - "tests/conftest.py"
  - "tests/test_imports.py"
  - "tests/test_isolated_env.py"
  - "tests/test_process_worker.py"
  - "tests/test_worktree.py"
  - "tests/test_commit_push.py"
  - "tests/test_workspace_worktree.py"
  - "tests/test_run_round_hand_off.py"
  - "tests/support/round_setup.py"
  - "tests/support/git_repos.py"
  - "pyproject.toml"
  - "src/review_agent/workspace/file_operations.py"
  - "tests/test_workspace_lock.py"
  - "tests/test_process.py"
  - "src/review_agent/worker/process_worker.py"
  - "src/review_agent/workspace/build_git_args.py"
  - "src/review_agent/workspace/state_dir.py"
  - "src/review_agent/workspace/repository_env.py"
  - "tests/fixtures/gh-version.txt"
  - "tests/test_workspace_read_only.py"
  - "tests/test_cli.py"
  - "tests/test_cli_smoke.py"
  - "tests/test_worker_imports.py"
  - "tests/test_run_round.py"
  - "src/review_agent/workspace/admin_dir.py"
  - "src/review_agent/process/gh_environment.py"
  - "project-documents/ai-project-guide/tool-guides/docker/02-entrypoint-and-process-model.md"
  - "project-documents/ai-project-guide/tool-guides/docker/01-image-and-build.md"
searches:
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/* in ."
  - "list_files {Dockerfile,.dockerignore,CHANGELOG.md,DEVLOG.md,pyproject.toml,docs/*,tests/fixtures/*,tests/load/*} in ."
  - "list_files {tests/conftest.py,tests/support/workspace_setup.py,tests/test_imports.py,tests/test_isolated_env.py,tests/test_process_worker.py,tests/test_worktree.py,tests/test_workspace_worktree.py,tests/test_workspace_lock.py,tests/test_run_round.py,tests/test_round_helpers.py,tests/test_run_round_hand_off.py,\u2026 in ."
  - "list_files src/review_agent/{workspace,worker,process,worker_user}/*.py in ."
  - "grep ^(class |def |[A-Z_]+ = ) in /Users/manta/source/repos/manta/agent-kit/src/review_agent/workspace"
  - "grep STDERR_TAIL|stderr_tail|STDERR_TAIL_CHARACTERS in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/*.py in ."
  - "grep def run\\(|def run_as|class \\w+\\(.*Runner|class \\w+\\(CommandRunner|class RecordedCall|class RecordingRunner|class ReplayingCommandRunner in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\bWorkspace\\(|\\bWorktree\\(|build_isolated_env\\(|end_run\\(|local_workspace\\(|failing_end_run|failing_runner\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep chmod|0o[0-7]{3}|mode|geteuid|getuid|root in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep _start\\b|Popen|_workspace\\b|monkeypatch\\.setattr\\(.*cli|STDERR|geteuid|find_os_user|worker_user in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep __main__|def main|sys\\.exit|^import|^from in /Users/manta/source/repos/manta/agent-kit/src/review_agent/worker/child.py"
  - "grep -p|--print|add_argument|typer\\.Option\\(\"- in /Users/manta/source/repos/manta/agent-kit/src/review_agent/cli.py"
  - "grep NO_REPOSITORY|no_repository|NO_REPO in /Users/manta/source/repos/manta/agent-kit"
  - "grep open_worktree\\(|\\.run_lock\\(\\)|read_commit_identity\\( in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep ^## |Unreleased in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep \\.run\\(|gh-version|gh_version in /Users/manta/source/repos/manta/agent-kit"
  - "grep subprocess\\.run|CliRunner|invoke\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep review-agent-scratch|scratch in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "list_files {uv.lock,.gitignore,.env,.env.*,.python-version,README.md} in ."
  - "grep ^\\.env|\\.env$|\\.env\\b in /Users/manta/source/repos/manta/agent-kit/.gitignore"
  - "grep listdir|iterdir\\(|os\\.walk|rglob|\\.glob\\(|GIT_CONFIG_COUNT|GIT_CONFIG_KEY in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep restored_sigterm|install_sigterm_handler in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files **/process/subprocess_runner.py in ."
  - "list_files **/workspace/workspace.py in ."
  - "list_files **/tests/support/workspace_setup.py in ."
  - "list_files project-documents/user/**/105-* in ."
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files src/review_agent/workspace/*.py in ."
  - "grep \\bWorkspace\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\bWorktree\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep build_isolated_env\\(|end_run\\(|gh_config_dir in /Users/manta/source/repos/manta/agent-kit"
  - "grep def run\\(|def run\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep class \\w+|def run\\(|timeout: float|stdin_text: str \\| None = None in /Users/manta/source/repos/manta/agent-kit/tests/support/run_stage.py"
  - "grep geteuid|_workspace|monkeypatch|runner in /Users/manta/source/repos/manta/agent-kit/tests/test_cli_report.py"
  - "grep _workspace\\b|cli\\._|review_agent\\.cli|open_worktree\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep subprocess|CliRunner|invoke\\(|from review_agent.cli import in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep STDERR_TAIL_CHARACTERS|NO_REPOSITORY|MINIMUM_GIT_VERSION|RUNNER_ERRORS|GIT_LOCAL_TIMEOUT_SECONDS =|MODULES in /Users/manta/source/repos/manta/agent-kit"
  - "grep chmod|0o[0-7]{3}|S_IRWX|mode 000|os\\.geteuid|getuid|as root|root in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files {tests/fixtures/gh-version.txt,docs/**,CHANGELOG.md,DEVLOG.md,pyproject.toml,README.md,Dockerfile,.dockerignore,.gitignore,tests/fixtures/**/*.txt,tests/container/**,src/review_agent/worker_user/**,src/review_agent/process/os_user.py,src/review_agent/process/stderr_tail.py,src/review_agent/workspace\u2026 in ."
  - "grep run_round|answer_in_worktree|open_worktree|run_lock\\(|worktree in /Users/manta/source/repos/manta/agent-kit/src/review_agent/end"
  - "grep Unreleased in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep __all__|STDERR|process_worker|worker\\.|import in /Users/manta/source/repos/manta/agent-kit/tests/test_worker_imports.py"
  - "grep worker user|run as root|runs as root|Identity|Deployment|sign-in|unprivileged in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture"
  - "grep class \\w+\\)?:|PermissionError|Popen|monkeypatch\\.setattr\\(.*subprocess|mock\\.patch|unittest\\.mock in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep _start\\(|_start\\b|popen|RecordedCall\\(|ExpectedCall\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\.run\\(|run_git\\(|run_git_result\\( in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep git_global_config|Resolution|resolved|Status:|accepted in /Users/manta/source/repos/manta/agent-kit/project-documents/user/reviews/105-review.slice.one-person-per-instance-in-a-container.md"
  - "grep review-agent-scratch|scratch in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "list_files project-documents/ai-project-guide/{project-guides/rules/python.md,tool-guides/*} in ."
  - "list_files project-documents/ai-project-guide/tool-guides/**/* in ."
  - "grep root|non-root|USER |--init|tini|capabilit in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/tool-guides/docker"
turns: 136
promptTokens: 7130174
cachedTokens: 6624350
cacheWriteTokens: 505720
completionTokens: 374052
durationSeconds: 1599.6
costUsd: 1.472157
runId: run-20261202-p5-9d22e637
squadronVersion: 0.24.48
findings:
  - id: F001
    severity: concern
    category: sequencing
    summary: "Task 11 breaks Task 10's worker-user tests, and no task names the update"
    location: "src/review_agent/workspace/workspace.py:100-134"
  - id: F002
    severity: concern
    category: test-coverage
    summary: "No task runs the real command-line workspace function as a non-root process with the variable unset"
    location: "src/review_agent/cli.py:219-221"
  - id: F003
    severity: concern
    category: clarity
    summary: "The model sign-in check names a command the CLI does not have"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:304"
  - id: F004
    severity: concern
    category: clarity
    summary: "The gh version comes from a banner file that nothing reads, and the Dockerfile has no way to parse it"
    location: "tests/fixtures/gh-version.txt:1"
  - id: F005
    severity: concern
    category: environment
    summary: "The worker's home directory is not required to exist or be owned by the worker"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:247"
  - id: F006
    severity: concern
    category: security
    summary: "`.dockerignore` lets anything under `src/` and `tests/` into the image, which design D9 forbids"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:243"
  - id: F007
    severity: concern
    category: error-handling
    summary: "The handler rule in the context section contradicts two handlers the plan specifies"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:45"
  - id: F008
    severity: concern
    category: rule-contradiction
    summary: "Task 3 runs a `run_as` call through `SubprocessCommandRunner`, which the file forbids"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:82"
  - id: F009
    severity: concern
    category: build-correctness
    summary: "The test stage does not put `pytest` on PATH"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:248"
  - id: F010
    severity: concern
    category: wrong-claim
    summary: "The Context Summary says no Docker tool guide applies; two do"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:42"
  - id: F011
    severity: concern
    category: commit-cadence
    summary: "Task 21 can change code but its only commit marker says `docs:`"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:318"
  - id: F012
    severity: pass
    category: coverage
    summary: "Success criteria and Test Cases are covered by tasks"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:337"
  - id: F013
    severity: pass
    category: existing-code
    summary: "Named existing code, call sites and overrides match the repository"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:115"
  - id: F014
    severity: pass
    category: sequencing
    summary: "Commit markers sit at working, tested points"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:166"
  - id: F015
    severity: note
    category: clarity
    summary: "Steps 8–9 of the walkthrough summary drop the commands the design gives"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:310"
  - id: F016
    severity: note
    category: clarity
    summary: "Task 11 compares `os.geteuid()` with a literal 0 instead of `ROOT_UID`"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:175"
  - id: F017
    severity: note
    category: sequencing
    summary: "The package-export rule is broken between Tasks 11 and 13"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:203"
  - id: F018
    severity: note
    category: existing-code
    summary: "The named \"examples\" for the root skip are already skipped, and one file is omitted"
    location: "tests/test_file_operations.py:12"
  - id: F019
    severity: note
    category: clarity
    summary: "`tempfile.mkdtemp` creates a 0700 directory, so the mode 755 in Task 18 needs an explicit `chmod`"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:265"
  - id: F020
    severity: note
    category: test-quality
    summary: "Task 16's \"exit 1\" tests can pass without proving no runner call, and they change the SIGTERM handler"
    location: "tests/test_cli_watch.py:43"
  - id: F021
    severity: note
    category: test-safety
    summary: "`local_workspace` with a worker user and no runner defaults to `SubprocessCommandRunner`"
    location: "tests/support/workspace_setup.py:69"
  - id: F022
    severity: note
    category: clarity
    summary: "\"No worker process remains\" after a timeout only holds inside a block"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:279"
  - id: F023
    severity: note
    category: commit-hygiene
    summary: "Task 21's commit label (\"docs:\") covers any code fixes the walkthrough forces"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:318"
  - id: F024
    severity: note
    category: sequencing
    summary: "Task 22 cannot finish if Task 21 blocks on the model sign-in"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:320"
  - id: F025
    severity: note
    category: proportionality
    summary: "Proportionality: Tasks 1 and 23 could fold into neighbouring tasks"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:55"
  - id: F026
    severity: note
    category: uncategorized
    summary: "Task 6 makes `git_global_config` required, though it is ignored without a worker user"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:114"
  - id: F027
    severity: note
    category: uncategorized
    summary: "The \"only handlers that do not re-raise\" rule is wrong about existing code"
    location: "src/review_agent/workspace/end_run.py:77-80"
  - id: F028
    severity: note
    category: uncategorized
    summary: "Exporting `end_worker_processes` from the package warns on every kill-child run"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:203"
  - id: F029
    severity: note
    category: uncategorized
    summary: "`mkdtemp` makes a mode-0700 directory; the fixture line only half-says so"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:265"
  - id: F030
    severity: note
    category: uncategorized
    summary: "Task 20's shared marker meets two modules that already skip as root"
    location: "tests/test_file_operations.py:12"
  - id: F031
    severity: note
    category: uncategorized
    summary: "`tests/fixtures/gh-version.txt` holds a full `gh --version` line, not a bare version"
    location: "tests/fixtures/gh-version.txt:1"
  - id: F032
    severity: note
    category: uncategorized
    summary: "Task 16's stub-user `respond` test needs a stop after the isolation check"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:233"
  - id: F033
    severity: note
    category: uncategorized
    summary: "Task 21 uses placeholders it does not define"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:300"
  - id: F034
    severity: note
    category: uncategorized
    summary: "If Task 21 stops BLOCKED, Tasks 22 and 23 have no stated path"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:306"
  - id: F035
    severity: note
    category: uncategorized
    summary: "Repeated and unrequested bullets"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:338"
  - id: F036
    severity: pass
    category: uncategorized
    summary: "Traceability, sequencing and proportionality hold"
    location: "project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md"
---

# Review: tasks — slice 105

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 21 findings | $0.7303 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 17 findings | $0.7409 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 13 → 11 findings | $0.0010 |

## Findings

### [CONCERN] Task 11 breaks Task 10's worker-user tests, and no task names the update

Task 11 makes `open_worktree` call `end_worker_processes`, which runs the kill child through `self._runner.run(..., run_as=user)` (task lines 176–177). Task 10 builds `local_workspace(..., RecordingRunner(...), worker_user=...)` (line 155). Task 2 says a `run_as` call that reaches a `RecordingRunner` with no `as_user` raises `AssertionError` (line 72). `end_worker_processes` catches only `RUNNER_ERRORS` (line 176), so that error propagates. At the start, the open fails. At the end, `end_run`'s first step raises before the removals, so Task 10's "worktree, index and marker removed" assertions fail. The mechanical-update rule (line 48) lists signature changes, moved names and pinned counts, not a new runner call. Task 11 should say to give those tests an `as_user` answer, or name the file.

Also raised in run 2: "Task 10's tests break at Task 11, and no task names the fix" (project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:155)

Reviewer: haiku-xhigh, run 1

### [CONCERN] No task runs the real command-line workspace function as a non-root process with the variable unset

Task 15 replaces `_workspace` with `_round_workspace` for `respond`/`watch`. Task 15's `tests/conftest.py` change (line 223) replaces that function for the whole suite. Task 5 tests `resolve_worker_user` with a stub only. Task 16 (lines 229–233) covers the root refusals and the not-root-with-variable-set refusal. So the path every plain-machine `respond` and `watch` takes (design line 349) is never run through the real function. Add a Task 16 case: `os.geteuid` patched to 1000 with the variable unset, `respond`/`watch` proceed, and `Workspace.check_isolation` is not called.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The model sign-in check names a command the CLI does not have

Line 304 gives `docker run --rm {mounts} --user worker --entrypoint` with the bundled `claude` path, then `review-agent -p "Reply with OK."`. `cli.py` has no `-p` option. The command works only if the reader joins the halves into `docker run --rm {mounts} --user worker --entrypoint <bundled claude> review-agent -p "Reply with OK."`. The task should state that full command, since a literal reading runs `review-agent -p`.

Also raised in run 2: "The model sign-in check runs a command that does not exist" (project-documents/user/tasks/105-tasks.one-person-per-instance-in-a-container.md:304)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The gh version comes from a banner file that nothing reads, and the Dockerfile has no way to parse it

The file holds `gh version 2.102.0 (2026-09-30)` and a release URL. A grep for `gh-version` and `gh_version` in `src/` and `tests/` finds nothing. Line 245 pins gh "at the version in" the file but does not say how to get `2.102.0` from it. Either copy the file in the build and extract the number, or set `ARG GH_VERSION` and have a test compare it to the fixture, so the value is defined once.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The worker's home directory is not required to exist or be owned by the worker

Line 247 says the worker has home `/home/worker`, but not that the directory is created and owned by `worker`. Docker copies the image directory's owner into a new named volume (design line 219). The model sign-in (walkthrough step 4, design line 404) and the tools' caches need a writable home, so without `useradd --uid 10001 --create-home` (or equivalent) they fail with permission errors. Line 253's checks do not test it. Add an `ls -ld /home/worker` owner check.

Reviewer: haiku-xhigh, run 1

### [CONCERN] `.dockerignore` lets anything under `src/` and `tests/` into the image, which design D9 forbids

Line 243 excludes everything, then re-allows `src/` and `tests/` whole. Design D9 (line 229) says `.env`, `.context-forge.local.toml` and anything else in a checkout cannot reach a layer. A `.env` or `__pycache__` under `src/` or `tests/` would be copied; `tests/__pycache__` already exists in this checkout. Add `**/.env*`, `**/.context-forge.local.toml` and `**/__pycache__` after the allow lines.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The handler rule in the context section contradicts two handlers the plan specifies

Line 45 says the only handlers that do not re-raise are `end_run`'s carried failure and the kill child's `ProcessLookupError`. Line 66 (`find_os_user`'s `KeyError` gives None) and line 200 (a path that cannot be examined is false on all three) also do not re-raise. The general rule allows that when a comment says why. As written, line 45 forbids them, and an implementer could re-raise the probe's `OSError` and break the per-path answer line 200 specifies. Name both in line 45, or say each needs the comment.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 3 runs a `run_as` call through `SubprocessCommandRunner`, which the file forbids

Line 49 says that outside `tests/container/`, calls with `run_as` go "never `SubprocessCommandRunner`". Line 82 asks `tests/test_process.py` to call `SubprocessCommandRunner.run(run_as=<current user>)` as a non-root user and expect `CommandStartError`. The start is refused at `setgroups`, so nothing runs as another user, but the file's rule has no exception for this. The design asks only for the pure `popen_user_arguments` test (Technical Requirements, line 356). Drop the test, test the refusal through a stub `Popen`, or move it to `tests/container/`.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The test stage does not put `pytest` on PATH

Task 17 says `test` "adds the development dependencies and the tests in a working directory holding `pyproject.toml`" and sets `ENTRYPOINT ["pytest"]`. It does not say which environment receives the dev group. A plain `uv sync --frozen` in that directory creates `<workdir>/.venv`, which is not on PATH. Line 247 puts `/opt/review-agent/.venv/bin` first, and that venv was built with `--no-dev`, so it has no pytest. The entrypoint then fails with "not found" and Task 19's run fails. Name the install target, for example `UV_PROJECT_ENVIRONMENT=/opt/review-agent/.venv` for the test stage.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The Context Summary says no Docker tool guide applies; two do

Line 42 says no tool guide in `tool-guides/` covers Docker. `project-documents/ai-project-guide/tool-guides/docker/` has `01-image-and-build.md`, which covers exact-version pins, digest pins and checksum verification of downloads (Task 17's `gh` step), and `02-entrypoint-and-process-model.md`, which covers `docker run --init` and stop timeouts (D10). Both agree with the plan, so the design needs no change. The task should point the implementer to them.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 21 can change code but its only commit marker says `docs:`

Line 302-306 allows a failing step caused by this slice to be fixed "with a test", so Task 21 can change code. Its single marker, `docs: record the slice 105 walkthrough`, would then carry code fixes under a docs message, which breaks "Keep commits semantic." Commit the fixes as `fix:` before the docs commit.

Reviewer: haiku-xhigh, run 2

### [PASS] Success criteria and Test Cases are covered by tasks

Cross-checked the design's Functional Requirements (lines 341–349), Technical Requirements (353–360), Integration Requirements (364–365) and Test Cases (477–504) against Tasks 2–23. Each line has a task, with two exceptions: the plain-machine requirement (line 349) and its command-level path are covered only by the CONCERN below. Load tests need no CI task, because the design restates no NFR.

Reviewer: haiku-xhigh, run 1

### [PASS] Named existing code, call sites and overrides match the repository

Verified: every `build_isolated_env` caller named in Task 6 exists (`tests/test_isolated_env.py`, `tests/test_process_worker.py`, `tests/test_worktree.py`, `tests/support/round_setup.py`, `tests/support/git_repos.py`). The `Workspace(` constructions named in Task 9 exist, as do `PushTimesOut`, `PushThenTimeout`, `FailingWorktreeAdd` and `failing_end_run`. `NO_REPOSITORY` (`workspace/repository_env.py:19`), `MINIMUM_GIT_VERSION` (`workspace/constants.py:7`), `STDERR_TAIL_CHARACTERS` (`worker/process_worker.py:20`), `make_directory`/`remove_file`/`remove_tree` (`workspace/file_operations.py`) and `Workspace.home` (`workspace/workspace.py:72`) exist. `WorkspaceError` lives in `errors.py`, so `worker_user` can import it without a cycle. `end` takes only the run lock (`end/end_pull_request.py:77`), as Task 15 assumes.

Reviewer: haiku-xhigh, run 1

### [PASS] Commit markers sit at working, tested points

Each marker follows a test or check point. Test tasks follow their implementation tasks (3→2, 5→4, 7→6, 10→9, 12→11, 14→13, 16→15, 19→18). Markers are plain lines, not checkboxes. The one exception is Task 21's label (see NOTE below).

Reviewer: haiku-xhigh, run 1

### [NOTE] Steps 8–9 of the walkthrough summary drop the commands the design gives

Line 310 omits the design's step 8 setup edit and `respond {pr2} --dry-run` run, and line 311 omits the design's start-and-wait before step 9 (design lines 452–466). Task 21 does refer to the design's steps, so the commands are reachable, but the summary alone is not runnable.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 11 compares `os.geteuid()` with a literal 0 instead of `ROOT_UID`

Task 4 defines `ROOT_UID = 0` (line 94) for `resolve_worker_user`. Task 11's child checks "`os.geteuid()` is 0" with a literal. The rule at line 46 says comparison values are defined once and imported.

Reviewer: haiku-xhigh, run 1

### [NOTE] The package-export rule is broken between Tasks 11 and 13

Task 11 creates `end_processes.py` and uses `end_worker_processes` in `end_run`, but the export into `worker_user/__init__.py` is added in Task 13 (line 203). Line 44 requires each package's `__init__.py` to export its names. Say in Task 11 which import path `end_run` uses, and export it there.

Reviewer: haiku-xhigh, run 1

### [NOTE] The named "examples" for the root skip are already skipped, and one file is omitted

`tests/test_file_operations.py:12` and `tests/test_workspace_read_only.py:15` already skip the whole module when `os.geteuid() == 0`, with the same reason string. Task 20 (line 292) names the first file as needing the shared marker and does not name the second. Replace both per-module skips with the shared marker.

Reviewer: haiku-xhigh, run 1

### [NOTE] `tempfile.mkdtemp` creates a 0700 directory, so the mode 755 in Task 18 needs an explicit `chmod`

`mkdtemp` ignores umask and creates mode 0700. Without a `chmod(0o755)`, the worker cannot enter the state directory, and the failure looks like an isolation problem.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 16's "exit 1" tests can pass without proving no runner call, and they change the SIGTERM handler

`CliRunner` turns the `AssertionError` from `failing_runner()` into exit code 1, so "exit 1" alone does not show that no call was made. Assert `runner.calls == []`. `watch_command` installs the SIGTERM handler before the refusal. The existing `test_cli_watch.py:43` applies `restored_sigterm` module-wide, and Task 16's file should too.

Reviewer: haiku-xhigh, run 1

### [NOTE] `local_workspace` with a worker user and no runner defaults to `SubprocessCommandRunner`

Task 9 adds `worker_user` to `local_workspace`. Its default runner is `SubprocessCommandRunner` (line 70), which contradicts the no-real-switch rule at line 49 (task file). The kill child refuses to run as root and fails as a non-root user, so it is not dangerous, but the helper should not default to the real runner when a worker user is given.

Reviewer: haiku-xhigh, run 1

### [NOTE] "No worker process remains" after a timeout only holds inside a block

Task 19 (line 279) asserts that after a command times out, no worker process remains. That is true only when the command runs inside `open_worktree`, which then runs the end-of-run kill. The task should say so.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 21's commit label ("docs:") covers any code fixes the walkthrough forces

Line 312 requires code fixes with tests when a step fails. Those would land in a commit labelled `docs:`. Commit code fixes separately with a semantic label.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 22 cannot finish if Task 21 blocks on the model sign-in

Task 22 requires every documented command to be run, including the model-dependent `respond` and `watch` steps. If Task 21 stops at the BLOCKED line, Task 22 cannot complete. Line 320 does not say it waits, or that the parts not needing the model can be written first.

Reviewer: haiku-xhigh, run 1

### [NOTE] Proportionality: Tasks 1 and 23 could fold into neighbouring tasks

Task 1 is one branch command and could go into Task 2's setup. Task 23 repeats Task 4's import check and the coverage check, and its CHANGELOG line could go into Task 22. Neither is wrong; both could be merged without losing a gate.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 6 makes `git_global_config` required, though it is ignored without a worker user

Line 114 says `git_global_config` is unused without a worker user, but the signature takes a required `Path`. Every existing caller (`tests/support/git_repos.py:24`, `tests/support/round_setup.py:24`, `tests/test_isolated_env.py:43,59,65`, `tests/test_process_worker.py:28,57`, `tests/test_worktree.py:27`) must pass a path that does nothing, and the task does not say which. The design review (105-review, F026) left this unchanged. Typing it `Path | None` removes the question.

Reviewer: haiku-xhigh, run 2

### [NOTE] The "only handlers that do not re-raise" rule is wrong about existing code

Line 45 says the only handlers that do not re-raise are `end_run`'s carried failure and the kill child's `ProcessLookupError`. Existing code has others: `end_run._clone_changed` logs and returns `True` (end_run.py:77-80), and `subprocess_runner._kill_group` suppresses at `subprocess_runner.py:150`, with `_kill_and_reap` swallowing at lines 159-164 and 167-169. Those have comments and fit rule (b), but a reader may take the rule as a violation. Scope the rule to this slice's handlers.

Reviewer: haiku-xhigh, run 2

### [NOTE] Exporting `end_worker_processes` from the package warns on every kill-child run

Task 11 puts `end_worker_processes` in `worker_user/end_processes.py` (line 175), and Task 13 has `worker_user/__init__.py` export it (line 203). `python -I -m review_agent.worker_user.end_processes` imports the package first, and that import loads the module `-m` is about to run. Python then prints a RuntimeWarning on stderr. The exit code is unaffected, but a failing kill child's stderr tail starts with the warning. Keep `end_worker_processes` out of `__init__`.

Reviewer: haiku-xhigh, run 2

### [NOTE] `mkdtemp` makes a mode-0700 directory; the fixture line only half-says so

`tempfile.mkdtemp` creates its directory with mode 0700. Line 265 says to use it and then "mode 755" without saying to `chmod`. Taken literally, the worker cannot enter the state directory and the shared-path check fails. Add an explicit `chmod(0o755)` after `mkdtemp`.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 20's shared marker meets two modules that already skip as root

`tests/test_file_operations.py:12` and `tests/test_workspace_read_only.py:15` already skip the whole module as root with `pytestmark = skipif(os.geteuid() == 0)`. Task 20 names only the unremovable tree and the state directory as examples. Say whether the module-level skips are replaced by the shared marker, since a module skip also hides non-permission tests when run as root.

Reviewer: haiku-xhigh, run 2

### [NOTE] `tests/fixtures/gh-version.txt` holds a full `gh --version` line, not a bare version

The file reads `gh version 2.102.0 (2026-09-30)` plus a URL. Task 17 (line 245) says `gh` is "at the version in" that file, but the download URL and checksum name need the bare `2.102.0`. Say that the Dockerfile takes `2.102.0` from it, or hard-code the ARG and keep it in sync.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 16's stub-user `respond` test needs a stop after the isolation check

With `Workspace.check_isolation` patched to record its call, `respond` continues into `run_round`, and `failing_runner()` fails the test. Say the patch should raise a marker exception that the test expects after recording the call.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 21 uses placeholders it does not define

Line 300 defines `{person}`, `{config}` and `{name}`. Lines 302-310 use `{mounts}`, `{caps}` and `{pr2}` without definition. `{pr2}` is not defined in the design either (design line 458), and step 8 (line 310) drops the design's setup steps: setting `setup`, stopping, and opening `{pr2}`. Define `{mounts}` and `{caps}` by reference, and say to open `{pr2}` in step 8.

Reviewer: haiku-xhigh, run 2

### [NOTE] If Task 21 stops BLOCKED, Tasks 22 and 23 have no stated path

Line 306 correctly stops at the model sign-in. Task 22 must run `respond`, `findings`, `end` and `report` in the instance, and Task 23 needs steps 1 to 9. The file does not say whether Task 22 writes the parts that need no model, which the blocked-work rule requires. Say so.

Reviewer: haiku-xhigh, run 2

### [NOTE] Repeated and unrequested bullets

Line 338 repeats Task 4's `test_imports` change (line 96). Line 339 adds a `CHANGELOG.md` entry the design does not ask for. `CHANGELOG.md` has an `[Unreleased]` heading, so the entry fits project convention.

Reviewer: haiku-xhigh, run 2

### [PASS] Traceability, sequencing and proportionality hold

Every D1 to D12 decision, API contract, Test Cases line (28 lines, design 477-504), and Functional, Technical and Integration requirement maps to a task. Each of the nine walkthrough steps has a task. Every existing caller of `Workspace`, `Worktree`, `build_isolated_env`, `end_run`, and the three named `run` overrides (plus `PushThenTimeout`) is named and exists. Sequencing is forward-only, and each implementation task has its test task next. Commit markers sit at 15 working, tested points. At 23 tasks and 343 lines the file is proportionate to the design.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 18787 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 136
- Tokens — prompt / cached / cache write / completion / reasoning: 7130174 / 6624350 / 505720 / 374052 / not computed
- Duration: 1599.6 s
- Cost: $1.47
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

Resolved 20261202 in `105-tasks.one-person-per-instance-in-a-container.md`.

- **[concern] Task 11 breaks Task 10's tests**: changed. Task 11 has an item giving Task 10's `RecordingRunner`s an `as_user` answer that exits 0.
- **[concern] Real command-line function not run as non-root with the variable unset**: changed. Task 16 adds the case: non-root, variable unset, `respond` and `watch` reach the missing-configuration `error:` with no `IsolationError` and no runner call.
- **[concern] Model sign-in check names a command the CLI does not have**: changed. Task 21 gives the whole `docker run … --entrypoint …/_bundled/claude review-agent -p …` command and says it runs `claude -p`.
- **[concern] gh version from a banner file**: changed. The Dockerfile pins `ARG GH_VERSION` to the bare version on the fixture's first line. A new `tests/test_dockerfile_pins.py` checks that the two match, and skips where the Dockerfile is absent.
- **[concern] Worker's home not required to exist or be owned by the worker**: changed. Task 17 creates it with `useradd --create-home`, owned by `worker`, and a check runs `ls -ld /home/worker`.
- **[concern] `.dockerignore` lets anything under `src/` and `tests/` in**: changed. `**/__pycache__`, `**/.env*` and `**/.context-forge.local.toml` are excluded again after the allow lines, and a check `find` in the test image lists nothing.
- **[concern] Handler rule contradicts two handlers**: changed. The rule covers this slice's handlers only, names all four that do not re-raise (`find_os_user`'s `KeyError` and the probe's per-path `OSError` included), and leaves existing handlers alone.
- **[concern] Task 3 runs a `run_as` call through `SubprocessCommandRunner`**: changed. That test is cut. The design asks only for the pure `popen_user_arguments` test, which stays. Task 20 no longer names it.
- **[concern] Test stage does not put `pytest` on PATH**: changed. The `test` stage installs the development group into `/opt/review-agent/.venv` (`UV_PROJECT_ENVIRONMENT`, `uv sync --frozen --no-editable`).
- **[concern] Context Summary says no Docker tool guide applies**: changed. It now points to `tool-guides/docker/01-image-and-build.md` and `02-entrypoint-and-process-model.md`.
- **[concern] Task 21 can change code but its marker says `docs:`**: changed. Code fixes are committed first at a `fix:` marker, before the `docs:` marker.
- **[pass] Success criteria and Test Cases covered**: no change.
- **[pass] Named existing code matches**: no change.
- **[pass] Commit markers at working points**: no change.
- **[note] Steps 8–9 drop the design's commands**: no change. Task 21 refers to the design's steps, and a note adds no material.
- **[note] Literal 0 instead of `ROOT_UID`**: corrected. Task 11's child compares with `ROOT_UID`.
- **[note] Package-export rule broken between Tasks 11 and 13**: corrected, together with the RuntimeWarning note. Neither `end_worker_processes` nor `check_worker_isolation` is exported from `worker_user/__init__.py`, and the rule in the Context Summary names the exception.
- **[note] Root-skip examples already skipped**: corrected. Task 20 names other examples and says the two modules already skip as root at module level.
- **[note] `mkdtemp` makes 0700 (run 1)**: corrected. Task 18 says to `chmod` the directory to 755.
- **[note] Task 16 "exit 1" proof and SIGTERM handler**: no change. Task 16 already asks for no runner call, and a note adds no material.
- **[note] `local_workspace` defaults to `SubprocessCommandRunner`**: no change. The kill child is not dangerous there (as the note says), and a note adds no material.
- **[note] "No worker process remains" only inside a block**: corrected. Task 19 says the command runs inside `open_worktree` and checks after the block.
- **[note] Task 21's `docs:` label covers code fixes**: resolved with the matching concern.
- **[note] Task 22 cannot finish if Task 21 blocks**: no change. Under the BLOCKED rule the work pauses until the sign-in exists, and a note adds no material.
- **[note] Tasks 1 and 23 could fold**: no change. The note says neither is wrong.
- **[note] `git_global_config` required though ignored**: no change. The signature is the design's (left unchanged at design review F026).
- **[note] Handler rule wrong about existing code**: corrected with the handler concern. The rule now covers this slice's handlers only.
- **[note] Exporting `end_worker_processes` warns on every kill-child run**: corrected. See the package-export note.
- **[note] `mkdtemp` makes 0700 (run 2)**: corrected with the run 1 note.
- **[note] Task 20's marker meets two modules that skip as root**: corrected with the root-skip note. The module-level skips stay as they are.
- **[note] `gh-version.txt` holds a full banner**: corrected with the gh version concern.
- **[note] Task 16's stub-user test needs a stop**: corrected. The patched `check_isolation` records the call and raises an exception of the test's own, which the test expects.
- **[note] Task 21 placeholders undefined**: no change. `{mounts}`, `{caps}` and `{pr2}` come from the design's walkthrough, which Task 21 runs, and a note adds no material.
- **[note] No stated path for Tasks 22 and 23 if Task 21 blocks**: no change. Same reason as the Task 22 note.
- **[note] Repeated and unrequested bullets**: the repeated `test_imports` bullet is removed from Task 23. The `CHANGELOG.md` line stays, because it follows project convention, as the note says.
- **[pass] Traceability, sequencing and proportionality**: no change.
