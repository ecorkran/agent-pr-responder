---
docType: review
layer: project
reviewType: tasks
slice: one-shared-instance-as-a-github-app
targetKind: slice
rulesSource: project
conventionsSource: none
projectRules: []
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261230
dateUpdated: 20261230
reviewedSha: 945340044da3c92c6a138845e3a79ebd53204e49
reviewedBlob: b50e78e72eb050721c5b848e620413eeeee73e43
reviewedBlobCurrent: true
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 88
injected:
  - key: input
    path: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md"
    chars: 23571
    sha256: 176ef20949b6d1033e7e0f4f35ccd569a8dac934918add9a4c2098721dcb444d
    whole: true
  - key: against
    path: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
    chars: 51293
    sha256: ac327daaf3ab042091764ce07eb25827f733b414e0fe5def7e3fc31e5de6fc42
    whole: true
filesRead:
  - "src/agent_pr_responder/workspace/workspace_paths.py"
  - "src/agent_pr_responder/workspace/workspace.py"
  - "src/agent_pr_responder/workspace/worktree.py"
  - "src/agent_pr_responder/workspace/build_isolated_env.py"
  - "src/agent_pr_responder/workspace/refresh_clone.py"
  - "src/agent_pr_responder/workspace/build_git_args.py"
  - "src/agent_pr_responder/workspace/end_run.py"
  - "src/agent_pr_responder/workspace/run_git.py"
  - "src/agent_pr_responder/host/credentials.py"
  - "src/agent_pr_responder/host/gh_runner.py"
  - "src/agent_pr_responder/process/gh_environment.py"
  - "src/agent_pr_responder/participants.py"
  - "src/agent_pr_responder/logins.py"
  - "tests/test_workspace_clone.py"
  - "tests/test_commit_push.py"
  - "tests/support/workspace_setup.py"
  - "src/agent_pr_responder/round/round_commands.py"
  - "src/agent_pr_responder/instance.py"
  - "src/agent_pr_responder/settings_source.py"
  - "src/agent_pr_responder/config/path.py"
  - "src/agent_pr_responder/cli.py"
  - "src/agent_pr_responder/findings/select.py"
  - "src/agent_pr_responder/round/answered_review.py"
  - "src/agent_pr_responder/round_record/find.py"
  - "src/agent_pr_responder/round_context.py"
  - "tests/test_workspace_lock.py"
  - "src/agent_pr_responder/review_state.py"
  - "src/agent_pr_responder/round/check_round_can_start.py"
  - "src/agent_pr_responder/worker_user/check_isolation.py"
  - "tests/test_check_worker_isolation.py"
  - "tests/test_participants.py"
  - "project-documents/ai-project-guide/project-guides/rules/python.md"
  - "src/agent_pr_responder/workspace/git_version.py"
  - "tests/test_findings.py"
  - "tests/test_host_credentials.py"
  - "tests/test_workspace_paths.py"
  - "tests/test_round_record.py"
  - "tests/test_round_record_writer.py"
  - "tests/test_isolated_env.py"
searches:
  - "list_files src/agent_pr_responder/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/tasks/110-* in /Users/manta/source/repos/manta/agent-kit"
  - "grep gh_env|GH_TIMEOUT_SECONDS|GH_ENV_OVERRIDES|isolated_gh_dir|isolated_git_config|isolation\\\" in /Users/manta/source/repos/manta/agent-kit"
  - "grep gh_env\\b|GH_TIMEOUT_SECONDS|GH_ENV_OVERRIDES|isolated_gh_dir|isolated_git_config|isolation/|\\\"isolation\\\"|\\\"index\\\" in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep os\\.environ in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep lookup_repository in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep operator in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep GIT_TERMINAL_PROMPT|GIT_CONFIG_GLOBAL|GIT_CONFIG_NOSYSTEM|GH_PROMPT_DISABLED in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^(NETWORK|PARENT_ENV_SUBCOMMANDS|NO_REPOSITORY_SUBCOMMANDS|HOOK_SETTINGS)\\b|^def run_once|^def local_workspace|credentials=|def git_subcommand in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep CommandRunner|GhRunner|\\\"gh\\\"|'gh'|\\\"gh\\\", in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep with_model_env|run_round_command|model_env in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep _gh\\b|self\\._gh\\.|self\\._runner|github_rules|\\.run\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host"
  - "grep GitHubHost|Workspace\\(|_workspace|_round_workspace|clone_url|config_path|load_config|lookup_repository|read_round_context|read_review_state|run_round\\(|end_pull_request\\(|Watcher\\(|collect_measure|identify_operator|Instance\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/cli.py"
  - "grep RepositoryNotConfiguredError|class ConfigError|class WorkspaceError in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep participants|is_writer|is_owner|takes_part|login_in|Participants in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep for_repository|SettingsSource|read_writer|for_pull_request in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/container/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep isolation|\\\"index\\\"|/ \\\"index\\\"|gh_config_dir|isolated_gh|\\\"gh\\\"\\)|jobs</jobs|jobs_dir|job\\. in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep jobs|gitconfig|index|gh_config|refused|write in /Users/manta/source/repos/manta/agent-kit/tests/container"
  - "grep makes_the_shared_directories|def test_workspace_makes|def test_.*jobs|jobs/ in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def read_round_context|def read_review_state|login_in\\(|\\.author_login\\s*==|\\.lower\\(\\)\\s*== in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep isolation/|index|jobs/|^### |^##  in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep ^## |^### |Changed|jobs in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep ^# |^## |110|slice 110|shared instance in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "grep ^### Task|^\\*\\*Commit\\*\\* in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md"
  - "grep integration_branch in /Users/manta/source/repos/manta/agent-kit"
  - "grep test_two_repositories|two repositories|GH_TOKEN|model_env|container test|tests/container in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md"
  - "grep ^def test_|^async def test_ in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep Participants|for_one_person|owner|writer in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep author_login in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/port"
  - "grep 300|50 lines|docstring in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides/rules/python.md"
  - "grep with_model_env|MODEL_ENV|model_env|CLAUDE_CODE in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep 300 lines|near 300|50 lines|functions near|under 300|300-line|300 line in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/ai-project-guide/tool-guides/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep 300|50 lines|docstring in /Users/manta/source/repos/manta/agent-kit/project-documents/ai-project-guide/project-guides/rules/general.md"
  - "list_files project-documents/ai-project-guide/tool-guides/**/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep iterdir\\(|listdir\\(|rglob\\(|glob\\(|sorted\\(.*state|\\.name for|== \\[\\\"clones\\\"|\\\"worktrees\\\"\\]|\\\"lock\\\"\\] in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep sleep\\(|urlopen|socket\\.|requests\\.get in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep load_config\\(|config_path\\b|read_text|tomllib in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep ^ in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep ^class  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep commit_identity=|read_commit_identity|user\\.name|user\\.email|CommitIdentity\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep Tests|tests/|test_|container/ in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md"
  - "grep ^FROM .* AS |^FROM .* as |^FROM in /Users/manta/source/repos/manta/agent-kit"
  - "grep volume|works as before|one person.*(container|worker)|worker's volume in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md"
  - "grep trusted in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep no permission|viewer_permission=None|PullRequestState.OPEN.*None|permission is None in /Users/manta/source/repos/manta/agent-kit/tests"
sectionsInDocument: 20
sectionsCovered: 20
effort: xhigh
turns: 89
promptTokens: 6886868
cachedTokens: 6608859
cacheWriteTokens: 277927
completionTokens: 176385
durationSeconds: 709.1
costUsd: 0.894917
costBasis: provider
squadronVersion: 0.26.15
findings:
  - id: F001
    severity: concern
    category: task-size
    summary: "Task 4 bundles sixteen modules into one task"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:79"
  - id: F002
    severity: concern
    category: coverage
    summary: "The one-person container case in the design has no task"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:149"
  - id: F003
    severity: note
    category: accuracy
    summary: "Task 8 says the job directory is removed before git runs, but git runs first"
    location: "src/agent_pr_responder/workspace/workspace.py:177-184"
  - id: F004
    severity: note
    category: accuracy
    summary: "Task 1 cites `python.md` for limits that are in `general.md`"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:37"
  - id: F005
    severity: note
    category: accuracy
    summary: "Task 1 says no tool guide covers this slice's tools, but the Docker guide does"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:29"
  - id: F006
    severity: note
    category: conventions
    summary: "`settings_source.py` holds six types, and Task 14 prescribes five of them"
    location: "src/agent_pr_responder/settings_source.py:1"
  - id: F007
    severity: note
    category: verification
    summary: "Task 4's grep criterion cannot be checked as written"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:92"
  - id: F008
    severity: note
    category: proportionality
    summary: "Task 17's control test goes beyond the design's test cases"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:246"
  - id: F009
    severity: note
    category: task-size
    summary: "Task 18 bundles a live GitHub round with the container run and three documents"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:253"
  - id: F010
    severity: note
    category: state
    summary: "Old state directories are left, by design, with nothing to remove them"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:139"
  - id: F011
    severity: pass
    category: verification
    summary: "The base code matches the claims in the tasks I checked"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md"
  - id: F012
    severity: pass
    category: sequencing
    summary: "Test-with pairs and commit markers are placed correctly"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md:77"
---

# Review: tasks — slice 110

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] Task 4 bundles sixteen modules into one task

Task 4 (lines 79-93) has nine bullets and one grep criterion, and changes sixteen source modules: `findings/select.py`, `round/answered_review.py`, `round_record/find.py`, `round_record/writer.py`, `round/record_writer.py`, `round/check_round_can_start.py`, `end/check_loop_ended.py`, `review_state.py`, `round/run_round.py`, `end/end_pull_request.py`, `watch/decide_watch.py`, `watch/watcher.py`, `findings_report.py`, `respond_report.py`, `measure.py` and `round_context.py`. It is the one task that changes who may start, whose record counts and which comments are trusted, and every caller of a changed function moves with it. Split it along its own bullets, and have each part update its own callers so the four checks pass after each: (a) `RoundContext`, findings and reviews, with `review_state.py`, `run_round.py`, `decide_watch.py` and `watcher.py`; (b) the record, the refusals and the end rule; (c) the reports and `measure.py`. Task 5's tests can follow each part.

### [CONCERN] The one-person container case in the design has no task

The design's Test Cases under "The container" (design line 522) require "An instance for one person with its model sign-in in the worker's volume → works as before." No task names a test for it. Task 9's container bullet (line 150) covers only the refused writes. Task 18's container run (lines 260-261) runs the existing suite, and no container test names a model sign-in (grep of `tests/container` finds none). `tests/test_isolated_env.py:130-133` covers the worker's environment at unit level only. Part 2's container bullets (its Task 31) cover only the shared cases. Add to Task 9's container bullet a test where a one-person instance keeps a model sign-in in the worker's home, a worker call and a setup command run, and the worker still gets its sign-in. This is the one-person behavior the base must keep, so the test belongs here.

### [NOTE] Task 8 says the job directory is removed before git runs, but git runs first

Task 8 (line 136) places the removal "after the worker user's leftover processes are ended and before git runs." In `open_worktree`, `check_git_version` (line 178) runs `git --version` before `_start_marker` and before `remove_tree(paths.job.directory)` (line 184). The code's order is what keeps `tests/test_workspace_lock.py:153-160` true: no job directory exists after a failed version check. The file should say "after the version check, where the gh directory was made before", so an implementer does not move it.

### [NOTE] Task 1 cites `python.md` for limits that are in `general.md`

The "near 300 lines, functions near 50" limit is in `project-guides/rules/general.md:45` ("~300 lines, functions ~50 lines"). `python.md` says only "Docstrings for public APIs" (line 70), not that every public module, class and function has one. Cite each file for what it says.

### [NOTE] Task 1 says no tool guide covers this slice's tools, but the Docker guide does

`ai-project-guide/tool-guides/docker/` has `01-image-and-build.md` and an entrypoint guide, and Task 18 runs `docker build --target test`. Name that guide as the one to read for Task 18, or narrow the claim to gh, git and the worker user.

### [NOTE] `settings_source.py` holds six types, and Task 14 prescribes five of them

Task 14 (lines 200-205) places `FixSettings`, `PullRequestSettings`, `SettingsSource`, `RepositorySettings` and `ConfigSettingsSource` in one module; the code also has `_SectionSettings`, six types in all. The rules the file cites say "One class per file for models/services" (`python.md:34`), and line 40 says those rules apply to every task. Either name the exception in Task 14, or put the models and protocols in their own modules.

### [NOTE] Task 4's grep criterion cannot be checked as written

The criterion allows `operator` only for `identify_operator` and its queries, `for_one_person`, the listing, the permission, commit identity, the home directory and printed text. Current hits include docstrings (`watch/watcher.py:1`, `host/port/host_port.py:26`, `host/port/repository_permission.py:1`, `findings_report.py:39`), a local named `operator` at `findings_report.py:103`, and the `Operator` type that Task 14's `read_writer` returns (`settings_source.py:37`). Say which docstrings are allowed, or make the grep target code lines.

### [NOTE] Task 17's control test goes beyond the design's test cases

The control test (one shared token is found by the search) is sound, and `tests/test_two_repositories.py:293` has it. The design's Test Cases (line 293) ask only for the two-repository test. Keep the control if you want it; it is the only test in Task 17 the design does not require.

### [NOTE] Task 18 bundles a live GitHub round with the container run and three documents

Task 18 (lines 253-270) pushes, replies on and closes a live scratch pull request, runs the container suite through a throwaway branch on GitHub, and updates CHANGELOG, DEVLOG and the container docs. Only the first two bullets change GitHub state. Moving the live round to part 2's walkthrough (its Task 42) would leave Task 18 as checks and records.

### [NOTE] Old state directories are left, by design, with nothing to remove them

The old `index` and `isolation/` in an existing state directory are neither read nor removed (line 139; design line 371). Only a person can delete them. Nothing reads them after this change, and CHANGELOG line 38 says they can be deleted, so this is acceptable. Note it in the CHANGELOG line if a manual cleanup is expected.

### [PASS] The base code matches the claims in the tasks I checked

Checked in the code: `participants.py` (`Authored`, `Participants`, `for_one_person`); `author_login` on all four host values; `host/credentials.py` and `host/gh_runner.py`; `gh_env` absent, and `os.environ` only in `host/credentials.py`; every `gh` call through `_gh`; the job layout in `workspace_paths.py`, with `isolated_*` and `"isolation"` absent; `end_run` and `check_isolation` as described; `with_model_env` only in the worker call and the own review; the order of host calls in `review_state.read_round_context`; `lookup_repository` only in config and `settings_source.py`; `login_in` only for reviewers and participants; `cli.py` builds `Instance` in five commands and calls `round_workspace()` before any read. The named test files and cases exist.

### [PASS] Test-with pairs and commit markers are placed correctly

Each implementation task is followed by its tests (2→3, 4→5, 6→7, 8→9, 10→11, 12→13, 14→15). The markers at lines 77, 106, 129, 154, 194, 234, 251 and 270 are plain lines after tested points, with no checkboxes and none after each task. Dependencies hold: 2 before 4 and 14; 6 before 10; 10 and 12 before 13; 14 and 15 before 16 and 17.

### Run Digest

- Response length: 21671 chars
- Response is newline-free: no
- Tool calls made: 88
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 89
- Tokens — prompt / cached / cache write / completion / reasoning: 6886868 / 6608859 / 277927 / 176385 / not computed
- Duration: 709.1 s
- Cost: $0.89 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 12
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 12
- Finding-shaped matches — surviving validation: 12

## Resolution

Revised on 20261230. The one-person container case is now a container test of the base. Task 4 stays as it was built, as one mechanical change. The notes need no change.
