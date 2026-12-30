---
docType: review
layer: project
reviewType: tasks
slice: one-shared-instance-as-a-github-app
targetKind: slice
rulesSource: project
projectRules: []
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261230
dateUpdated: 20261230
reviewedSha: aa6a81033a8c393b60a57683d84a2896f19226d2
reviewedBlob: f9d5da3ecfdf9c0b3da13391f6ce148e09e2794c
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md"
    chars: 22126
    sha256: 392470500e5889f31face5daec6dd89b7b284cd30d1b6b1c9f47b7e73bde9cc7
    whole: true
  - key: against
    path: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
    chars: 51119
    sha256: 892b51a0ffe11fcf5daf75af20dcaf4049d8977ac388cf53352b8d8f54ff9c75
    whole: true
filesRead:
  - "src/agent_pr_responder/review_state.py"
  - "src/agent_pr_responder/process/gh_environment.py"
  - "src/agent_pr_responder/host/gh_calls.py"
  - "src/agent_pr_responder/host/port/operator.py"
  - "src/agent_pr_responder/logins.py"
  - "src/agent_pr_responder/cli.py"
  - "src/agent_pr_responder/workspace/workspace.py"
  - "src/agent_pr_responder/workspace/workspace_paths.py"
  - "src/agent_pr_responder/workspace/worktree.py"
  - "src/agent_pr_responder/workspace/end_run.py"
  - "src/agent_pr_responder/workspace/refresh_clone.py"
  - "src/agent_pr_responder/workspace/build_isolated_env.py"
  - "src/agent_pr_responder/worker_user/check_isolation.py"
  - "src/agent_pr_responder/workspace/read_commit_identity.py"
  - "src/agent_pr_responder/workspace/safe_directory.py"
  - "src/agent_pr_responder/workspace/commit_identity.py"
  - "src/agent_pr_responder/process/command_runner.py"
  - "src/agent_pr_responder/round/run_command.py"
  - "src/agent_pr_responder/round/round_commands.py"
  - "tests/test_imports.py"
  - "tests/test_round_refusals.py"
  - "tests/test_workspace_lock.py"
  - "tests/test_end_worker_processes.py"
  - "tests/container/conftest.py"
  - "pyproject.toml"
  - "Dockerfile"
  - "tests/test_workspace_worktree.py"
  - "tests/test_check_worker_isolation.py"
  - "tests/test_process_worker.py"
  - "src/agent_pr_responder/worker/process_worker.py"
  - "tests/test_workspace_clone.py"
  - "tests/test_commit_push.py"
  - "tests/test_worktree.py"
  - "tests/test_round_commands.py"
  - "src/agent_pr_responder/round_context.py"
  - "src/agent_pr_responder/round_record/find.py"
  - "src/agent_pr_responder/findings/select.py"
  - "src/agent_pr_responder/round/answered_review.py"
  - "tests/test_workspace_read_only.py"
  - "src/agent_pr_responder/round_record/lookup.py"
  - "project-documents/user/slices/107-slice.configuration-from-the-command-line.md"
  - "src/agent_pr_responder/config/path.py"
  - "src/agent_pr_responder/watch/watch_loop.py"
  - "src/agent_pr_responder/watch/watcher.py"
  - "/Users/manta/.claude/projects/-Users-manta-source-repos-manta-agent-kit/dcc505c0-f6c7-41a4-b80c-4eecf01966b8/tool-results/toolu_01CRep8mGJPkZ6LhaiQY9Ni6.txt"
  - "tests/test_workspace_worker_user.py"
  - "tests/support/workspace_setup.py"
  - "src/agent_pr_responder/host/port/__init__.py"
  - "src/agent_pr_responder/round/check_round_can_start.py"
  - "src/agent_pr_responder/end/check_loop_ended.py"
  - "src/agent_pr_responder/round_record/writer.py"
  - "src/agent_pr_responder/round/record_writer.py"
  - "src/agent_pr_responder/measure.py"
  - "src/agent_pr_responder/round/run_round.py"
  - "src/agent_pr_responder/round/write_round.py"
  - "src/agent_pr_responder/end/end_pull_request.py"
  - "src/agent_pr_responder/findings/finding_comment.py"
  - "src/agent_pr_responder/worker/prompt.py"
  - "tests/test_worker_imports.py"
  - "src/agent_pr_responder/host/github.py"
  - "project-documents/ai-project-guide/project-guides/rules/python.md"
  - ".github/workflows/ci.yml"
  - "tests/test_run_round.py"
  - "tests/test_cli_respond.py"
searches:
  - "list_files src/agent_pr_responder/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\boperator\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep login_in\\(|identify_operator|RoundContext\\(|RoundContext\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep gh_env|GH_ENV_OVERRIDES|GH_TIMEOUT_SECONDS|CommandRunner|os\\.environ in /Users/manta/source/repos/manta/agent-kit"
  - "grep isolation|isolated_gh_dir|isolated_git_config|\\bindex\\b in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep login_in\\(|identify_operator|RoundContext\\(|gh_env|GH_ENV_OVERRIDES|GH_TIMEOUT_SECONDS|os\\.environ|CommandRunner\\b in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep login_in\\(|identify_operator|RoundContext\\(|gh_env|GH_ENV_OVERRIDES|GH_TIMEOUT_SECONDS|CommandRunner\\b|Operator\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep author_login|class |author: in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/port"
  - "grep \\.run\\(|read_call\\(|_runner|runner\\b.*=|def __init__|GitHubHost\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host"
  - "grep GitHubHost\\(|Workspace\\(|refresh_clone\\(|read_commit_identity\\(|run_round_command|check_isolation\\(|write_safe_directory|end_run\\(|open_worktree|jobs|\\.env\\b in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep isolation|gitconfig|\"index\"|\\.index\\b|gh_config_dir|isolated_gh|isolated_git|\\.env\\b|parent_env|worktree\\.env|jobs in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep monkeypatch\\.setattr\\(|mock\\.patch|patch\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\[tool\\.pytest|addopts|testpaths|norecursedirs|ignore|markers|skip|AGENT_PR_RESPONDER|container in /Users/manta/source/repos/manta/agent-kit"
  - "grep def assert_cleaned_up|def locked_worktree|def local_workspace|gh_config_dir in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep integration_branch|cf config get|To run it again in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {CHANGELOG.md,DEVLOG.md,docs/container.md,docs/*.md,project-documents/user/slices/102*.md,project-documents/user/slices/*102*} in /Users/manta/source/repos/manta/agent-kit"
  - "grep isolation|\\bindex\\b|jobs in /Users/manta/source/repos/manta/agent-kit/docs"
  - "grep To run it again|^## |^### Changed in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep ^## |^###  in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep integration_branch in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides/rules/git.md"
  - "grep \\.run\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep \"gh\"|'gh'|refresh_clone\\(|Worktree\\(|Workspace\\(|write_safe_directory\\(|end_run\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \"gh\"|'gh' in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep rglob|iterdir|listdir|os\\.walk|\\.glob\\(|state_dir\\.exists|state_dir\\) in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep load_config|lookup_repository|config_path\\(\\)|from agent_pr_responder\\.cli import|cli\\.clone_url|clone_url in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/tool-guides/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/slices/107*.md in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/tool-guides in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/**/*tool* in /Users/manta/source/repos/manta/agent-kit"
  - "grep 107.*defer|defer.*107 in /Users/manta/source/repos/manta/agent-kit/project-documents/user"
  - "list_files project-documents/ai-project-guide/*/ in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep delenv\\(|HOME|\"findings\"|\\\"report\\\"|'findings'|'report' in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files src/agent_pr_responder/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\bOperator\\b|identify_operator|for_one_person|operator in /Users/manta/source/repos/manta/agent-kit"
  - "grep CommandRunner|gh_env|GH_ENV_OVERRIDES|GH_TIMEOUT_SECONDS|os\\.environ in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\.run\\(|read_call\\(|read_response\\(|gh_calls|_runner\\b in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep \\.push\\(|isolated_gh_dir|isolated_git_config|gh_config_dir|paths\\.index|WorkspacePaths\\(|\\.index\\b|lookup_repository|read_round_context|RoundContext\\(|Watcher\\(|run_round_command|ProcessWorker\\(|worktree\\.run\\(|Worktree\\(|GitHubHost\\(|Workspace\\(|read_review_state\\(|read_commit_identity\\(|refresh_cl\u2026 in /Users/manta/source/repos/manta/agent-kit"
  - "grep author_login|class |^    [a-z_]+: |def __init__|property in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/port"
  - "grep trusted in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep monkeypatch\\.setattr|patch\\(|agent_pr_responder\\.cli|from agent_pr_responder import cli|cli\\.(_|clone_url|config_path|state_dir|resolve) in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep trusted|untrusted|not the operator|third in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep PARENT_ENV_SUBCOMMANDS|NO_REPOSITORY_SUBCOMMANDS|def round_workspace|PushTimesOut in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep integration_branch|To run it again|AS test|^## \\[|^## Unreleased|isolation/|isolation\\b in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {CHANGELOG.md,DEVLOG.md,Dockerfile,docs/container.md,project-documents/user/slices/102*.md,project-documents/user/slices/110*.md,project-documents/user/tasks/110*.md} in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^FROM |AS test|isolation/|\\bindex\\b|To run it again|cf config|### Changed|^##  in /Users/manta/source/repos/manta/agent-kit"
  - "grep cf config|integration_branch in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide"
  - "grep \"gh\"|'gh'|isolation\"|clone_url|isolated_gh_dir|isolated_git_config|gh_config_directories in /Users/manta/source/repos/manta/agent-kit"
  - "grep 300|50 lines|docstring|near in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides/rules/python.md"
  - "list_files project-documents/ai-project-guide/tool-guides/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/project-guides/rules/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep docstring|300 lines|50 lines|lines long|function length in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide"
  - "grep docstring|300|50 |lines in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides/rules/general.md"
  - "grep tests/load|load in /Users/manta/source/repos/manta/agent-kit"
  - "grep load in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
  - "list_files .github/workflows/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep def state_dir|HOME|def _home in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/workspace/state_dir.py"
  - "grep iterdir\\(\\)|listdir|os\\.walk|rglob|glob\\( in /Users/manta/source/repos/manta/agent-kit/tests"
turns: 164
promptTokens: 12865647
cachedTokens: 12241984
cacheWriteTokens: 623531
completionTokens: 345775
durationSeconds: 1380.5
costUsd: 1.819109
squadronVersion: 0.26.15
findings:
  - id: F001
    severity: concern
    category: callers
    summary: "Task 6 moves `GH_ENV_OVERRIDES` away from a source module it does not name"
    location: "src/agent_pr_responder/workspace/build_isolated_env.py:9"
  - id: F002
    severity: concern
    category: sequencing
    summary: "Task 8 says the job directory is removed \"before anything runs\", which reverses the existing teardown order"
    location: "src/agent_pr_responder/workspace/workspace.py:152"
  - id: F003
    severity: concern
    category: verification
    summary: "Task 9 commits container tests that no success criterion runs"
    location: "tests/container/conftest.py:31"
  - id: F004
    severity: concern
    category: manual-step
    summary: "Task 17 hands a verification step to \"by hand\""
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:248"
  - id: F005
    severity: concern
    category: callers
    summary: "Task 4's caller list omits `review_state.py`, so its own grep criterion cannot pass"
    location: "src/agent_pr_responder/review_state.py:38"
  - id: F006
    severity: concern
    category: scope
    summary: "Task 4 bundles too much for one task"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:78"
  - id: F007
    severity: concern
    category: test-coverage
    summary: "Task 16's \"needs no `HOME`\" property has no test"
    location: "src/agent_pr_responder/workspace/workspace.py:68"
  - id: F008
    severity: concern
    category: sequencing
    summary: "Task 10 changes `Worktree.push` without naming its production caller or where the credentials come from"
    location: "src/agent_pr_responder/round/write_round.py:132"
  - id: F009
    severity: concern
    category: test-coverage
    summary: "Task 8 changes an asserted path list that no task names"
    location: "tests/test_check_worker_isolation.py:282-302"
  - id: F010
    severity: concern
    category: test-coverage
    summary: "Task 17's token check can pass without any `gh` call happening"
    location: "tests/support/recording_runner.py:24"
  - id: F011
    severity: concern
    category: verification
    summary: "Task 4's `operator` grep criterion cannot pass with the allowed list as written"
    location: "src/agent_pr_responder/watch/watcher.py:1"
  - id: F012
    severity: concern
    category: correctness
    summary: "Task 4's message rule would print the writer's login where the owner's belongs"
    location: "src/agent_pr_responder/round/check_round_can_start.py:85-89"
  - id: F013
    severity: note
    category: existing-tests
    summary: "Task 8's changed probe assertion is covered but not noted"
    location: "tests/test_check_worker_isolation.py:302"
  - id: F014
    severity: note
    category: error-handling
    summary: "The refusal text for a shared path describes the state directory"
    location: "src/agent_pr_responder/worker_user/check_isolation.py:109"
  - id: F015
    severity: note
    category: clarity
    summary: "Task 4's message rule is self-contradictory"
    location: "src/agent_pr_responder/round/check_round_can_start.py:88"
  - id: F016
    severity: note
    category: clarity
    summary: "Task 3's \"four host values\" and Task 2's `host` field are undefined"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:72"
  - id: F017
    severity: note
    category: references
    summary: "The tool-guides path does not exist"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:29"
  - id: F018
    severity: note
    category: size
    summary: "`workspace.py` is near the file-size guideline and three tasks add to it"
    location: "src/agent_pr_responder/workspace/workspace.py"
  - id: F019
    severity: note
    category: verification
    summary: "Task 1 allows an open pull request, which can change before Task 18's comparison"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:51"
  - id: F020
    severity: note
    category: coverage
    summary: "Part 1 covers only the Test Cases that need no app"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:457"
  - id: F021
    severity: note
    category: scope
    summary: "The base lets setup and checks see the model sign-in, and nothing builds `model_env`'s values"
    location: "src/agent_pr_responder/workspace/build_isolated_env.py:26-29"
  - id: F022
    severity: note
    category: docs-accuracy
    summary: "Task 8 lists a changed assertion that no existing test pins"
    location: "tests/test_workspace_lock.py:131-138"
  - id: F023
    severity: note
    category: test-coverage
    summary: "Task 16 states invariants that no task tests"
    location: "src/agent_pr_responder/cli.py:227-229"
  - id: F024
    severity: note
    category: docs-accuracy
    summary: "Task 2's `Participants.host` has no stated type or use in the listed methods"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:61"
  - id: F025
    severity: note
    category: docs-accuracy
    summary: "The preamble cites the wrong file for the size rule and says no tool guide covers the slice's tools"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:37"
  - id: F026
    severity: note
    category: docs-accuracy
    summary: "Task 18's fallback refers to \"the workflow\", which nothing defines"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:265"
  - id: F027
    severity: note
    category: test-coverage
    summary: "Part 1 covers only some of the design's Test Cases lines; part 2 holds the rest"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:457-529"
  - id: F028
    severity: note
    category: test-coverage
    summary: "No base test checks that a token stays out of a failed command's error or log"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:408"
  - id: F029
    severity: note
    category: verification
    summary: "Task 1's saved baseline needs the scratch repository in this machine's configuration, and the task has no fallback"
    location: "src/agent_pr_responder/config/load.py:49"
  - id: F030
    severity: pass
    category: coverage
    summary: "Every `gh` call site in `host/` is covered by Task 6"
    location: "src/agent_pr_responder/host/github.py:237"
  - id: F031
    severity: pass
    category: sequencing
    summary: "Sequencing, the test-with pattern and the read order hold"
    location: "src/agent_pr_responder/review_state.py:32-44"
---

# Review: tasks — slice 110

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 15 findings | $0.8856 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 22 findings | $0.9321 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 18 → 12 findings | $0.0014 |

## Findings

### [CONCERN] Task 6 moves `GH_ENV_OVERRIDES` away from a source module it does not name

`build_isolated_env.py:9` imports `GH_ENV_OVERRIDES` from `agent_pr_responder.process`, and `:79` spreads it into the isolated environment that the worker and root's git use. The export is at `process/__init__.py:7,20`, and the definition at `process/gh_environment.py:8`. Task 6 (task file line 112) says the constant "move[s] here" to `host/gh_runner.py` and names none of these. Once Task 6 lands, that import fails, and `workspace` would depend on a host module for a constant it uses outside `gh` calls. Keep the constant in `process`, have `GhRunner` import it, and name `build_isolated_env.py` if you move it. The tests that import it from `process` (`tests/test_isolated_env.py:5,47,105`) fall under the mechanical-update rule, so they are not a separate finding.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 6 moves `GH_ENV_OVERRIDES` into `GhRunner`, but it lives in `process/` and the isolated environment imports it" (src/agent_pr_responder/process/gh_environment.py:8)

Line 112 says `GH_ENV_OVERRIDES` and `GH_TIMEOUT_SECONDS` "move here". `GH_TIMEOUT_SECONDS` is in `host/gh_calls.py:27`, so that part is right. `GH_ENV_OVERRIDES` is defined in `process/gh_environment.py:8` and exported by `process/__init__.py:7,20`. It is used by `workspace/build_isolated_env.py:9,79` and imported by `tests/test_isolated_env.py:5`, and that test uses it at lines 47 and 105. Moving it into `host/` makes the workspace import from `host`, and breaks those imports, and no task line names them. Keep it in `process/` and have `GhRunner` import it, or name every caller that changes.

### [CONCERN] Task 8 says the job directory is removed "before anything runs", which reverses the existing teardown order

`open_worktree` ends the leftover worker's processes first and says why: "First, before anything is made or removed" (workspace.py:152-154), before `remove_tree(paths.gh_config_dir)` at :155. `end_run` repeats the rule (end_run.py:44). Task 8 (task file line 135) says `open_worktree` "removes the job directory and makes it again before anything runs". Read literally, removal moves ahead of `end_worker_processes`. Write the order into Task 8: end the worker's processes using the job-path environment, then remove and remake the job directory, then continue as today.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 8 lets the job directory be removed before the worker's processes are ended" (src/agent_pr_responder/workspace/workspace.py:151-156)

Line 135 says `open_worktree` "removes the job directory and makes it again before anything runs". Today `open_worktree` ends the worker's processes first and says why: "a process a killed run left must not write while the next run sets up (design D6)" (`workspace.py:152-154`). Only then does it remove `gh_config_dir` (line 155). If the job directory goes first, a surviving worker process can write into it, and in part 2 that directory holds the worker's home. Say that the removal comes after `end_worker_processes`, as it does now.

### [CONCERN] Task 9 commits container tests that no success criterion runs

The autouse fixture skips every container test unless the process is root and `AGENT_PR_RESPONDER_WORKER_USER` names a user (conftest.py:31-36). A plain `uv run pytest` reports them skipped, so Task 9's only criterion, the four checks (task file lines 150-151), cannot fail on them. Task 9 still commits at line 153. The first real run is Task 18's Docker `test` stage (Dockerfile:68-78) or the workflow fallback at task file line 265. Give Task 9 its own run before its commit, for example `docker build --target test -t agent-pr-responder-test . && docker run --rm agent-pr-responder-test`, and name it in its criteria. Otherwise move the commit to after Task 18's run.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 9's container tests are skipped by the four checks and get committed before anything runs them" (tests/container/conftest.py:31-36)

Every test in `tests/container/` is skipped unless the process is root and `WORKER_USER` names a user. The four checks (line 39) run as an ordinary user, so the tests Task 9 adds (line 149) are skipped, and "the four checks pass" (line 151) says nothing about them. The commit at line 153 goes in before the first real run, which is Task 18's container stage (line 259). Say that Task 9 is checked off only after the `test` stage runs, or after the fallback at line 265 does.

### [CONCERN] Task 17 hands a verification step to "by hand"

"check this once by hand and note it here" leaves a check to a person. The agent can run it: temporarily give both workspaces the same credential set in `tests/test_two_repositories.py`, run `uv run pytest tests/test_two_repositories.py`, confirm the cross-repository assertion fails, restore the code, and record the result under the task. Write that sequence into the task.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 17 hands its mutation check to a person, "by hand"" (project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:248)

Line 248 says "check this once by hand and note it here". The agent can do this itself: give both workspaces one credentials object, run `tests/test_two_repositories.py`, expect a failure, revert, and record the result in the task. Replace the sentence with those steps.

### [CONCERN] Task 4's caller list omits `review_state.py`, so its own grep criterion cannot pass

`read_round_context` builds `RoundContext(operator=operator, …)` at review_state.py:38-44, and `read_findings` passes `context.operator` at :56. Task 4 names `read_round_context` (task file line 82), but its "callers and reports" list (line 87) leaves out `review_state.py`. The grep criterion at line 91 allows `operator` only for `identify_operator`, `for_one_person`, commit identity, home directory and printed text, so `context.operator` at :56 would fail it. Add `review_state.py` to the list.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 4's callers list leaves out `review_state.py`" (src/agent_pr_responder/review_state.py:53-58)

Line 87 lists the callers and reports. `review_state.py` is not among them, yet it builds the operator in `read_round_context` (`review_state.py:35-41`) and `read_findings` passes `context.operator` to `select_findings` (`review_state.py:53-58`). Pyright would catch it, but the file list should name it.

### [CONCERN] Task 4 bundles too much for one task

Task 4 changes about sixteen modules and their tests across six bullets: findings/select.py, round/answered_review.py, round_record/find.py, round_record/writer.py, round/record_writer.py, round/check_round_can_start.py, end/check_loop_ended.py, round/run_round.py, end/end_pull_request.py, watch/decide_watch.py, watch/watcher.py, findings_report.py, respond_report.py, measure.py, round_context.py and review_state.py. Its first green check is at the end. Split it: (a) the decision functions take `Participants`, with call sites building `Participants.for_one_person(context.operator)` until (b), then the four checks and a commit marker; (b) `RoundContext.operator` becomes `participants`, with `read_round_context`, the reports, `measure.py` and the docstrings. That keeps the `RoundContext` rename out of the first step.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 4 is too large to be one task" (src/agent_pr_responder/round_context.py:19)

Task 4 (lines 78-92) names 17 modules, from `round_context.py` through `measure.py`, plus the docstrings. Its only commit is at line 105, and the four checks are the only gate between them. The change is one mechanical swap, but it touches every caller of the operator at once. Split it by group: the `RoundContext` field and its builder with its callers (lines 82, 87); then selection and reviews (83-84); then the record (85); then the start check and the reports (86-88). Each step keeps the four checks green. Task 14 has the same shape and should be watched the same way.

### [CONCERN] Task 16's "needs no `HOME`" property has no test

Task 16 (task file line 230) says building an `Instance` "needs no `HOME`", so `findings` and `report` fail where they fail today. `Workspace.__init__` raises when `HOME` is unset (workspace.py:68-70). Today `findings` and `report` never build a `Workspace`, and `config_path()` uses `Path.home()` (config/path.py:10), which does not raise without `HOME`. Every CLI test sets `HOME` (tests/test_cli.py:52, tests/test_cli_report.py:42), so an `Instance` that builds `plain_workspace()` eagerly would pass all four checks and still change one-person behavior. Before Task 16, record `findings` and `report` output with `HOME` unset, and assert it afterwards. Also assert that an `Instance` built with `HOME` unset constructs without error.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 10 changes `Worktree.push` without naming its production caller or where the credentials come from

Line 160 says `Worktree.push` "takes the credentials", and line 161 says `Worktree` no longer holds the parent's environment. The only production caller is `writing.worktree.push(commit, branch)` in `round/write_round.py:132`. The `_Writing` object there holds the worktree and the host, not credentials, and no task line says how it gets them. The cleaner design is for `Workspace` to pass the credentials into `Worktree` when it builds one in `_prepare` (`workspace/workspace.py:238-248`), as line 180 already does for `model_env`, so `push` reads them from the object. Choose one, and if it is the argument, name `write_round.py` as a change.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 8 changes an asserted path list that no task names

Line 141 names the index and configuration paths and the gh directory as changed assertions, but not the isolation check's asked paths. The Migration Plan (design line 373) says `jobs` joins what the check asks about. `test_workspace_makes_the_state_directory_before_the_probe` pins `ProbeRequest(paths=[HOME, state])` (line 302) and answers with only those two paths. Once `Workspace.check_isolation` adds `jobs/`, the request changes and the answer no longer matches, so `check_worker_isolation` raises `IsolationError` (`worker_user/check_isolation.py:92-96`). Line 40 requires such a test to be named under the task with its decision. Name it.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 17's token check can pass without any `gh` call happening

Line 242 makes the host "a `GitHubHost`-shaped stand-in". A stand-in makes no `gh` call, so `GhRunner` and the per-repository credentials of Tasks 6 and 7 are never exercised. Check 2 (line 245), that each token appears "in the environment of its own clone, fetch and push, and nowhere else", covers git only. `RecordingRunner` defaults its inner runner to `SubprocessCommandRunner` (`recording_runner.py:24`), so a real `GitHubHost` placed on it would run the real `gh`. Say how `gh` is answered, for example with a replaying runner under a real `GitHubHost`, so that design line 293 (no token of one repository in the other) covers the `gh` environment too.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 4's `operator` grep criterion cannot pass with the allowed list as written

Line 91 allows `operator` only for `identify_operator` and its queries, `for_one_person`, commit identity, the home directory and printed text. After Task 4 the source still says "operator" outside that list: `watch/watcher.py:1` and `:94` ("the operator's open pull requests", which is a listing), and `host/port/repository_permission.py:1` ("The permission the operator has on a repository", which under D4 is the writer's). Name these docstrings in Task 4's update list, or widen the allowed list.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 4's message rule would print the writer's login where the owner's belongs

Line 86 says messages "name the writer where they name the operator". In `check_pull_request`, the operator's login appears in "was opened by {author}, not by the operator {login}" (`check_round_can_start.py:88`). That check compares the pull request's author with the owner, which line 86 itself says. The writer and the owner differ in a shared instance, so part 2 would inherit a wrong name. For one person the text does not change. Name the owner in that message, and keep the writer for the permission message at line 98.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 8's changed probe assertion is covered but not noted

`test_workspace_makes_the_state_directory_before_the_probe` pins the probe's request as `[HOME, state_dir]`. Task 8 adds `jobs/` to what `check_isolation` asks about, which the Migration Plan names (design line 373), so the change is covered. The Context Summary rule asks for such tests to be noted under the task (task file line 40). Task 8's "Changed on purpose" list (line 141) does not name it.

Reviewer: haiku-xhigh, run 1

### [NOTE] The refusal text for a shared path describes the state directory

`_check_shared` writes "which holds the clones" (lines 117-118, 122-123) and "keep the state directory outside /root" (lines 112-114) for every shared path. Task 9 (line 148) makes `jobs/` refusable, so the operator would be told that the job directory holds the clones. Have the message take a description of each path, or word it for what that path holds.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 4's message rule is self-contradictory

Task 4 (line 86) says the messages "stay word for word, and name the writer where they name the operator". The message is "not by the operator {login}" (line 88). Say which: keep the word "operator" and print the writer's login. For one person the output is the same either way, and `tests/test_round_refusals.py` matches only the author's login.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 3's "four host values" and Task 2's `host` field are undefined

"Each of the four host values is passed once" does not name the four values. They are `PullRequest`, `PullRequestComment`, `SubmittedReview` and `ThreadComment`. Line 61 also gives `Participants` a `host` field without saying what it holds or where `for_one_person` gets it.

Reviewer: haiku-xhigh, run 1

### [NOTE] The tool-guides path does not exist

"No tool guide in `ai-project-guide/tool-guides/`" points at a directory that is not in the repository. Correct the path, or drop the sentence.

Reviewer: haiku-xhigh, run 1

### [NOTE] `workspace.py` is near the file-size guideline and three tasks add to it

The file is about 273 lines. Tasks 8, 10 and 12 each add to `Workspace`: job paths, two keyword arguments, `model_env`, and the credentials passed to `refresh_clone` and `push`. The file rule (task file line 37) says near 300 lines. Say whether the credential and identity handling moves to a helper, or accept the growth.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 1 allows an open pull request, which can change before Task 18's comparison

Task 1 accepts "one open or closed pull request". Task 18 compares its output about seventeen tasks later. An open pull request on the scratch repository can get new reviews from its workflow in that time, which would fail the comparison for reasons unrelated to the code. Choose a closed one.

Reviewer: haiku-xhigh, run 1

### [NOTE] Part 1 covers only the Test Cases that need no app

Part 1 covers the Roles and Container lines that need no app: the owner's and third person's replies and the writer's record (Task 5), and the job-directory write refusal (Task 9). The Configuration, settings file, List, App and Limit cases (design lines 459, 467, 492, 508, 524), and the shared-instance success criteria, belong to part 2, which I did not review.

Reviewer: haiku-xhigh, run 1

### [NOTE] The base lets setup and checks see the model sign-in, and nothing builds `model_env`'s values

`CLAUDE_CODE_OAUTH_TOKEN` is in `COPIED_NAMES` (lines 26-29), so every command's environment gets it. The design keeps that for one person (design line 251). Task 13's test (line 190) can therefore show the flag only for names outside `COPIED_NAMES`. Separately, no task fills `Workspace`'s `model_env` mapping from the process environment; it is empty on every base path (line 180). That is correct for the base. Part 2 must remove the sign-in from `COPIED_NAMES` for a shared instance and supply the mapping.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 8 lists a changed assertion that no existing test pins

Line 141 says the gh directory "is gone after a run" is a changed assertion. No existing test asserts that it survives a run. `test_isolation_gh_is_emptied` checks that a leftover is removed when a worktree opens, and it is not affected by the end of a run. The Migration Plan (design line 373) names three kinds of change, and this is not one of them. Remove the item from line 141 or note it as new behavior.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 16 states invariants that no task tests

Line 230 requires that building an `Instance` reads no file, starts no command and needs no `HOME`, so that `findings` and `report` fail where they fail today. The existing command tests cover the failures but not that construction is lazy. `config_path()` only calls `Path.home()`, so it does not fail without `HOME`, but nothing asserts this. Add one test that builds an `Instance` with `HOME` unset and no configuration file, and asserts that nothing runs.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 2's `Participants.host` has no stated type or use in the listed methods

Line 61 gives `Participants` a `host` field and says nothing about its type or use. `is_writer`, `is_owner` and `takes_part` do not use it. Task 4 needs it for the printed Operator line (line 87). Say that it is the host name, taken from the operator.

Reviewer: haiku-xhigh, run 2

### [NOTE] The preamble cites the wrong file for the size rule and says no tool guide covers the slice's tools

Line 37 cites `rules/python.md` for "source files near 300 lines, functions near 50". That rule is in `project-guides/rules/general.md:45`, and `python.md` does not state it. Line 29 says no tool guide covers this slice's tools, yet `tool-guides/docker/` exists (`project-documents/ai-project-guide/tool-guides/docker/00-introduction.md`), and Tasks 9 and 18 use Docker. Point line 37 at `general.md` and line 29 at the Docker guide.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 18's fallback refers to "the workflow", which nothing defines

Line 265 says to push "a scratch branch ... that holds this branch's tree and the workflow". No workflow file is named or described. The repository's only workflow, `.github/workflows/ci.yml`, runs the four checks, not the container stage. Name the file to write and the one step it runs, `docker build --target test ...`.

Reviewer: haiku-xhigh, run 2

### [NOTE] Part 1 covers only some of the design's Test Cases lines; part 2 holds the rest

Part 1 covers the Roles lines for the owner, a third person and the writer (Task 5), the one-person refusal (existing `test_round_refusals.py`), and the container refusal (Task 9). The configuration, settings-file, app, list, limit and most container and roles lines belong to part 2, which is not in this review. Confirm that part 2 carries each of them.

Reviewer: haiku-xhigh, run 2

### [NOTE] No base test checks that a token stays out of a failed command's error or log

Design line 408 requires that no key, token or model credential appear in a command line, a log, an error or a comment, and that a test check each. Task 13 (line 191) checks the model credential only, and Tasks 7 and 11 check environments only. Task 17 checks a marker across repositories, not in a log or error. Part 2 may carry the app-token case. Confirm it does.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 1's saved baseline needs the scratch repository in this machine's configuration, and the task has no fallback

`findings` refuses a repository that has no section (`lookup_repository`, `config/load.py:49`). Task 1 saves nothing unless this machine's configuration lists `{login}/review-agent-scratch`. The task stops only when the login is empty (line 51). Add a line that says what to do when the repository is not configured.

Reviewer: haiku-xhigh, run 2

### [PASS] Every `gh` call site in `host/` is covered by Task 6

The `gh` argv builders and runs are at `host/gh_calls.py:34,55`, `host/github.py:233,237,271,289,307`, `host/github_merge.py:47,74,77` and `host/github_rules.py:33`. Lines 111-114 name each module that takes a `CommandRunner`: `gh_calls`, `github.py`, `github_merge.py`, `github_open_pull_requests.py` and `github_authored_pull_requests.py`. Nothing else in `host/` calls `gh`, and the `"isolation"` string appears only in `workspace_paths.py`, which Task 8 covers.

Reviewer: haiku-xhigh, run 2

### [PASS] Sequencing, the test-with pattern and the read order hold

Each implementation task is followed by its test task (2→3, 4→5, 6→7, 8→9, 10→11, 12→13, 14→15). Task 16 is a refactor checked by the existing command tests. Dependencies run forward: Task 14 uses `Participants` (Task 4), and Task 17 uses credentials, commit identity and `model_env` (Tasks 6, 10, 12). Commit markers sit at tested points (lines 76, 105, 128, 153, 174, 195, 223, 236, 252, 267). Task 14's order (refuse before any host call, then the writer, then the pull request, then the comments) matches `review_state.py:32-44`. All four `author_login` types that Task 2 relies on exist with `str | None`.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 22132 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 164
- Tokens — prompt / cached / cache write / completion / reasoning: 12865647 / 12241984 / 623531 / 345775 / not computed
- Duration: 1380.5 s
- Cost: $1.82
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

Task file revised on 20261230. Part 1 was being built while this review ran, so each finding was also checked against that code.

- [concern] `GH_ENV_OVERRIDES`: corrected. It stays in `process`.
- [concern] The order of removing the job directory: corrected. It comes after the worker user's processes are ended, as in the code.
- [concern] Container tests nothing runs: they were run in the image's `test` stage before the slice's base was called done (Task 18), 23 passed.
- [concern] "By hand" in Task 17: replaced by a test that shows the first one can fail.
- [concern] Task 4's list, its `grep` line and its message rule: corrected. The message about whose pull request it is names the owner, and the code was changed to match.
- [concern] Task 4 is too large: not split. It was already done, as one mechanical change.
- [concern] `HOME` in Task 16: a test was added.
- [concern] `Worktree.push`'s credentials: the text now says `Workspace` hands them over.
- [concern] The probe's asked paths: named under Task 8.
- [concern] No `gh` call in Task 17: Task 7 covers it with two hosts, and Task 36 of part 2 repeats the test with real hosts.
- [note] Taken where they made the text clearer. The rest need no change.
