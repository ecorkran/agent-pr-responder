---
docType: review
layer: project
reviewType: tasks
slice: one-shared-instance-as-a-github-app
targetKind: slice
rulesSource: project
projectRules: []
project: review-agent
verdict: FAIL
verdictSource: derived
sourceDocument: project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261230
dateUpdated: 20261230
reviewedSha: aa6a81033a8c393b60a57683d84a2896f19226d2
reviewedBlob: 5eacaed3894f469b9df23209ac8c3eaf86fd8ab7
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md"
    chars: 23666
    sha256: 91ffc69c8a7abdbcd19365efcf3facbe5216a1d98692143ca1bad808ae858b7c
    whole: true
  - key: against
    path: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
    chars: 51119
    sha256: 892b51a0ffe11fcf5daf75af20dcaf4049d8977ac388cf53352b8d8f54ff9c75
    whole: true
filesRead:
  - "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md"
  - "src/agent_pr_responder/config/config.py"
  - "src/agent_pr_responder/config/load.py"
  - "src/agent_pr_responder/config/repository_config.py"
  - "src/agent_pr_responder/errors.py"
  - "src/agent_pr_responder/config/watch_config.py"
  - "src/agent_pr_responder/config/worker_config.py"
  - "src/agent_pr_responder/cli.py"
  - "src/agent_pr_responder/host/port/host_port.py"
  - "src/agent_pr_responder/host/github.py"
  - "src/agent_pr_responder/host/gh_calls.py"
  - "src/agent_pr_responder/host/port/pull_request.py"
  - "src/agent_pr_responder/host/port/pull_request_comment.py"
  - "src/agent_pr_responder/host/port/review_thread.py"
  - "src/agent_pr_responder/host/port/submitted_review.py"
  - "src/agent_pr_responder/host/port/listed_pull_request.py"
  - "src/agent_pr_responder/host/port/thread_comment.py"
  - "src/agent_pr_responder/host/port/operator.py"
  - "src/agent_pr_responder/host/github_queries.py"
  - "src/agent_pr_responder/host/github_mapping.py"
  - "src/agent_pr_responder/host/github_responses/author.py"
  - "src/agent_pr_responder/round_context.py"
  - "src/agent_pr_responder/review_state.py"
  - "src/agent_pr_responder/round/check_round_can_start.py"
  - "src/agent_pr_responder/measure.py"
  - "src/agent_pr_responder/watch/watcher.py"
  - "src/agent_pr_responder/watch/decide_watch.py"
  - "src/agent_pr_responder/watch/line_labels.py"
  - "src/agent_pr_responder/watch/watch_loop.py"
  - "src/agent_pr_responder/round/run_round.py"
  - "src/agent_pr_responder/end/end_pull_request.py"
  - "src/agent_pr_responder/end/check_loop_ended.py"
  - "src/agent_pr_responder/round/prepare_round.py"
  - "src/agent_pr_responder/worker/worker.py"
  - "src/agent_pr_responder/worker/worker_request.py"
  - "src/agent_pr_responder/worker/child.py"
  - "src/agent_pr_responder/worker/process_worker.py"
  - "src/agent_pr_responder/worker/prompt.py"
  - "src/agent_pr_responder/workspace/workspace.py"
  - "src/agent_pr_responder/workspace/worktree.py"
  - "src/agent_pr_responder/workspace/build_isolated_env.py"
  - "src/agent_pr_responder/workspace/workspace_paths.py"
  - "src/agent_pr_responder/process/gh_environment.py"
  - "src/agent_pr_responder/process/__init__.py"
  - "src/agent_pr_responder/worker_user/check_isolation.py"
  - "pyproject.toml"
  - "tests/container/conftest.py"
  - "tests/container/support.py"
  - "tests/container/test_worker_leftovers.py"
  - "tests/container/test_run_as.py"
  - "tests/test_isolated_env.py"
  - "tests/test_workspace_worker_user.py"
  - "src/agent_pr_responder/workspace/refresh_clone.py"
  - "src/agent_pr_responder/workspace/build_git_args.py"
  - "src/agent_pr_responder/workspace/read_commit_identity.py"
  - "src/agent_pr_responder/workspace/end_run.py"
  - "src/agent_pr_responder/process/command_runner.py"
  - "src/agent_pr_responder/process/command_result.py"
  - "src/agent_pr_responder/process/subprocess_runner.py"
  - "src/agent_pr_responder/workspace/run_git.py"
  - "src/agent_pr_responder/worker_user/resolve.py"
  - "src/agent_pr_responder/measure_report.py"
  - "src/agent_pr_responder/host/github_authored_pull_requests.py"
  - "src/agent_pr_responder/config/__init__.py"
  - "src/agent_pr_responder/round/answer_in_worktree.py"
  - "src/agent_pr_responder/workspace/constants.py"
  - "src/agent_pr_responder/watch/end_line.py"
  - "src/agent_pr_responder/config/merge_method_hint.py"
  - "src/agent_pr_responder/round_record/find.py"
  - "project-documents/user/tasks/101-tasks.judge-and-fix-dry.md"
  - "tests/support/pages.py"
searches:
  - "list_files src/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep author in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep isolated_gh_dir|isolated_git_config|isolation|gh_config_directories|GH_CONFIG_DIR_VARIABLE|GH_ENV_OVERRIDES|gh_env\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep name = \"(pyjwt|cryptography)\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep isolation/|index|section 8|^## 8|^### 8|^## 8\\. in /Users/manta/source/repos/manta/agent-kit/docs"
  - "grep isolation|gitconfig|\\bindex\\b|\\.index\\b|isolated_gh|isolated_git|\"gh\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep repositories|Field required|extra_forbidden|must be a table in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep def |PULL_REQUEST_QUERY|author|viewerPermission|list_pull_requests in /Users/manta/source/repos/manta/agent-kit/tests/support/recording_host.py"
  - "grep author|__typename|login|fixture|recorded|\\.json in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \"login\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \"login\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep PullRequestComment\\(|SubmittedReview\\(|ThreadComment\\(|PullRequest\\(|ReviewThread\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep \"author\"|\"login\"|author= in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def run_round_command|def run_own_review|def run_checks|def run_setup|def prepare_round|prepare_round\\(|def answer_in_worktree|def record_hand_off|def hand_off_reason in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep \\.repositories\\b|REPOSITORIES_KEY|lookup_repository\\(|load_config\\( in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep gh_env|os\\.environ|CommandRunner in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host"
  - "list_files **/* in /Users/manta/source/repos/manta/agent-kit/docs"
  - "list_files project-documents/user/tasks/101-* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {CHANGELOG.md,DEVLOG.md,README.md,project-documents/user/reference/010-reference.agent-system.md,project-documents/user/architecture/100-arch.review-loop.md} in /Users/manta/source/repos/manta/agent-kit"
  - "grep ### Task 27|### Task 26|live|by hand in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/101-tasks.judge-and-fix-dry.md"
  - "grep Task 27|Task 27|task 27 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks"
  - "grep def test_|FORBIDDEN|ALLOWED|forbidden|allowed|\\\"os\\\"|urllib|squadron|cryptography|pyjwt|pin in /Users/manta/source/repos/manta/agent-kit/tests/test_imports.py"
  - "grep def test_|PINNED|pyproject|uv.lock|requirements|PACKAGES|expected in /Users/manta/source/repos/manta/agent-kit/tests/test_dockerfile_pins.py"
  - "grep def test_|import|squadron|SRC|src/ in /Users/manta/source/repos/manta/agent-kit/tests/test_worker_imports.py"
  - "grep name = \"(pyjwt|cryptography)\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "list_files src/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\.repositories\\b|lookup_repository|load_config\\(|require_watch\\( in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep Author\\( in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep class \\w+|def (list_pull_requests|identify_operator|read_comments)\\b in /Users/manta/source/repos/manta/agent-kit/tests/support/recording_host.py"
  - "grep class \\w+|def list_pull_requests|HostPort in /Users/manta/source/repos/manta/agent-kit/tests/support/pull_request_hosts.py"
  - "grep repositories|required|Field required in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep TMPDIR|HOME|CLAUDE_CODE_OAUTH_TOKEN|GH_TOKEN|environ in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/workspace/build_isolated_env.py"
  - "grep RecordingHost\\(|PullRequestHosts\\(|: HostPort\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def |class  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/worker/worker.py"
  - "grep viewer_permission|viewerPermission in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep squadron|pyproject|pyjwt|cryptography|def test_|target|stage in /Users/manta/source/repos/manta/agent-kit/tests/test_worker_imports.py"
  - "grep def test_|pyproject|Dockerfile|pins|== in /Users/manta/source/repos/manta/agent-kit/tests/test_dockerfile_pins.py"
  - "grep author in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/github_queries.py"
  - "grep ^(FROM|ARG|RUN|ENV|COPY|WORKDIR|CMD|ENTRYPOINT|USER) |AS \\w+ in /Users/manta/source/repos/manta/agent-kit/Dockerfile"
  - "list_files **/*.{json,toml,md} in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^def |^class |^    def run in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/round/check_round_can_start.py"
  - "grep class CommandRunner|def run\\(|Protocol in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/process/command_runner.py"
  - "grep @\\w+_app\\.command|@app\\.command|def \\w+\\(|GitHubHost\\(|Workspace\\(|load_config|identify in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/cli.py"
  - "list_files {docs/**/*.md,README.md,CHANGELOG.md,DEVLOG.md,project-documents/user/architecture/100-arch.review-loop.md,project-documents/user/reference/010-reference.agent-system.md,project-documents/user/slices/109*,project-documents/user/slices/101*,project-documents/user/tasks/101*} in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^def |^class |^[A-Z_]+ =  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/worker/prompt.py"
  - "grep ^def |^class |def call|read_answer|retry|RETRY|attempt in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/worker"
  - "grep def call\\(|class \\w*Worker\\w*|tools|allowed_tools|disallowed in /Users/manta/source/repos/manta/agent-kit"
  - "grep Task 27|live|worktree unchanged|kind in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks/101-tasks.judge-and-fix-dry.md"
  - "grep ^def |hidden|def check_isolation|paths|skip in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/worker_user/check_isolation.py"
  - "grep skip|IN_CONTAINER|def pytest_|marker in /Users/manta/source/repos/manta/agent-kit/tests/container/conftest.py"
  - "grep def __init__|^class |def open_worktree|def check_isolation|def end_run|self\\._\\w+ =  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/workspace/workspace.py"
  - "grep state|index|isolation|hidden|jobs|gh_config|git_config in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/worker_user/access_probe.py"
  - "grep =|class  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/watch/line_labels.py"
  - "grep HostPort|RecordingHost|PullRequestHosts in /Users/manta/source/repos/manta/agent-kit/tests/support"
  - "grep \"author\"\\s*:|author\\s*=|\\bauthor\\b.*login in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \"author\"|author in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\bAuthor\\b in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep ^#{1,3} |shared|Shared in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep shared|Shared|planned|plan in /Users/manta/source/repos/manta/agent-kit/README.md"
  - "grep dependencies|pyjwt|cryptography|squadron|^\\[ in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep stderr_tail|raise Command\\w+Error|stderr=|stderr_text|tail in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/process"
  - "grep class \\w+|def run|-> CommandResult|raise  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/process/subprocess_runner.py"
  - "grep TOOLS_BY_PROVIDER_TYPE|read_file|list_files|grep|\"Read\"|\"Grep\"|\"Bash\"|\"Glob\" in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/worker/child.py"
  - "list_files **/squadron/tools*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep urllib|jwt|subprocess|import_module|def test_|ALLOWED|allowed|only in /Users/manta/source/repos/manta/agent-kit/tests/test_imports.py"
  - "grep class RepositoryConfig|round_limit|checks|reviewers|merge_method|own_review|instructions|default in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/config/repository_config.py"
  - "grep WorkerRequest\\(|model_dump|stdin|\"profile\"|prompt in /Users/manta/source/repos/manta/agent-kit/tests"
turns: 160
promptTokens: 7509588
cachedTokens: 7033616
cacheWriteTokens: 475868
completionTokens: 307259
durationSeconds: 1224.2
costUsd: 1.305856
squadronVersion: 0.26.15
findings:
  - id: F001
    severity: concern
    category: code-fit
    summary: "Task 25 does not say how `Config.repositories` is typed for a shared file, and does not name its readers"
    location: "src/agent_pr_responder/config/config.py:31"
  - id: F002
    severity: concern
    category: gap
    summary: "The `watch` command has no path to the shared pass"
    location: "src/agent_pr_responder/watch/watch_loop.py:64"
  - id: F003
    severity: concern
    category: gap
    summary: "Shared Workspaces are not given the app's commit identity"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:199"
  - id: F004
    severity: concern
    category: sequencing
    summary: "The daily limit comes after a commit that runs other people's jobs"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:232"
  - id: F005
    severity: concern
    category: gap
    summary: "`respond` is never given the counting worker"
    location: "src/agent_pr_responder/cli.py:136"
  - id: F006
    severity: concern
    category: docs
    summary: "Task 28 asks for \"real values\" in a document that must name no real person"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:150"
  - id: F007
    severity: concern
    category: process
    summary: "Task 36 hands a live check to a person, and cites a module path that no longer exists"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:253"
  - id: F008
    severity: concern
    category: consistency
    summary: "The projectState says part 1 is done, but the repository does not have it"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:11"
  - id: F009
    severity: fail
    category: test-coverage
    summary: "Part 2's test rule forbids the set-up changes its tasks and the design require"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:26"
  - id: F010
    severity: concern
    category: gap
    summary: "Task 25 relies on a refusal that no task builds"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:114"
  - id: F011
    severity: concern
    category: consistency
    summary: "`findings` on a `list` or `off` pull request would be refused"
    location: "src/agent_pr_responder/review_state.py:24"
  - id: F012
    severity: concern
    category: gap
    summary: "Task 35 omits the atomic write that D9 requires"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:238"
  - id: F013
    severity: concern
    category: gap
    summary: "Task 29 does not say how instructions reach `prepare_round`"
    location: "src/agent_pr_responder/round/prepare_round.py:63"
  - id: F014
    severity: concern
    category: testing
    summary: "No test that one person's instructions or model stay with that person"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md"
  - id: F015
    severity: concern
    category: testing
    summary: "Task 32 does not list the `model_env` change test"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:202"
  - id: F016
    severity: concern
    category: testing
    summary: "The container test for the refusal without a worker user is moved outside the container"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:290"
  - id: F017
    severity: concern
    category: security
    summary: "A process-level enterprise token can take the app's place on a `ghe.com` host"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:57"
  - id: F018
    severity: concern
    category: sequencing
    summary: "Task 31 must keep the worker's processes ended before the job directory is removed"
    location: "src/agent_pr_responder/workspace/workspace.py:151"
  - id: F019
    severity: concern
    category: gap
    summary: "Task 39 does not say what the shared report does with merge hints"
    location: "src/agent_pr_responder/measure.py:163"
  - id: F020
    severity: concern
    category: test-coverage
    summary: "Task 23 breaks hand-built GraphQL author objects that it does not name"
    location: "tests/support/pages.py:20"
  - id: F021
    severity: concern
    category: test-coverage
    summary: "Task 30 adds a `HostPort` method without updating the doubles the design names"
    location: "tests/support/recording_host.py:116"
  - id: F022
    severity: concern
    category: test-coverage
    summary: "Task 36 changes `Worker.call` and `WorkerRequest` and breaks fakes and an exact-JSON test it does not name"
    location: "src/agent_pr_responder/worker/worker_request.py:8"
  - id: F023
    severity: concern
    category: task-scope
    summary: "Task 38 does not say a `list` run skips setup, own review and the checks"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:275"
  - id: F024
    severity: concern
    category: test-coverage
    summary: "No test checks that a credential stays off command lines"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:66"
  - id: F025
    severity: concern
    category: state-leftover
    summary: "The walkthrough leaves pull requests open, and no step closes them"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:319"
  - id: F026
    severity: concern
    category: state-leftover
    summary: "Task 30's recording merges a settings file that Task 41 adds again"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:173"
  - id: F027
    severity: concern
    category: commit-markers
    summary: "Commit markers sit after 21 of the 23 tasks"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:45"
  - id: F028
    severity: note
    category: scope
    summary: "`list_pull_requests` changes in Task 30 but only Task 39 needs them"
    location: "src/agent_pr_responder/host/port/host_port.py:29"
  - id: F029
    severity: note
    category: gap
    summary: "`SettingsError` and `WorkLimitError` have no task that defines them"
    location: "src/agent_pr_responder/errors.py:1"
  - id: F030
    severity: note
    category: clarity
    summary: "The app's writer login should be the slug, not the `[bot]` form"
    location: "src/agent_pr_responder/host/github.py:97"
  - id: F031
    severity: note
    category: testing
    summary: "A shared config that cannot be read is not tested"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:202"
  - id: F032
    severity: note
    category: clarity
    summary: "A top-level `merge_method` in a shared file is accepted and ignored"
    location: "src/agent_pr_responder/config/config.py:33"
  - id: F033
    severity: note
    category: sizing
    summary: "Task 33 is too large for one task"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:209"
  - id: F034
    severity: note
    category: sizing
    summary: "Task 38 is large but cohesive"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:271"
  - id: F035
    severity: note
    category: consistency
    summary: "Part 1 Task 6 says `GH_ENV_OVERRIDES` \"moves here,\" but it is in `process/`"
    location: "src/agent_pr_responder/process/gh_environment.py:8"
  - id: F036
    severity: pass
    category: code-fit
    summary: "The pins match the lock file, and the test tasks follow their implementation"
    location: "uv.lock:212"
  - id: F037
    severity: note
    category: clarity
    summary: "Task 22 has a garbled phrase, and \"very short\" is undefined"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:78"
  - id: F038
    severity: note
    category: clarity
    summary: "Task 27 does not state the `merge_method` rule that its test pins"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:137"
  - id: F039
    severity: note
    category: clarity
    summary: "Task 32 names an `open_instance` function that part 1 does not define"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:198"
  - id: F040
    severity: note
    category: clarity
    summary: "Task 31 hard-codes the model's variable and does not name the wiring"
    location: "src/agent_pr_responder/workspace/build_isolated_env.py:29"
  - id: F041
    severity: note
    category: task-scope
    summary: "`SettingsError` and `WorkLimitError` have no task that creates them"
    location: "src/agent_pr_responder/errors.py:82"
  - id: F042
    severity: note
    category: clarity
    summary: "The Context Summary's refusal wording disagrees with Tasks 25 and 33"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:27"
  - id: F043
    severity: pass
    category: dependencies
    summary: "Pinned versions match the lock file"
    location: "uv.lock:795"
  - id: F044
    severity: pass
    category: existing-code
    summary: "The tool names Task 36 uses exist"
    location: "src/agent_pr_responder/worker/child.py:39"
---

# Review: tasks — slice 110

**Verdict:** FAIL
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 28 findings | $0.7276 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 25 findings | $0.5751 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 36 → 27 findings | $0.0031 |

## Findings

### [CONCERN] Task 25 does not say how `Config.repositories` is typed for a shared file, and does not name its readers

`repositories` is a required `dict` today. If Task 25 makes it Optional, pyright strict (`pyproject.toml`, `include = ["src", "tests"]`, strict) fails at every reader: `config/load.py:57`, `watch/watcher.py:86` and `:203`, `measure.py:128` and `:163`, `watch/watch_loop.py:64`, and tests such as `tests/test_config.py:50-51`, `:166`, `:213`, `:226`. If it defaults to empty, `watch_loop._load_at_startup` (`watch_loop.py:64-67`) rejects a shared file as "names no repository". Either way the task must choose and list the readers it changes.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 25's claim that callers reach the configuration through one function is false" (src/agent_pr_responder/measure.py:128)

Task 25 (line 114) says `config.repositories` "is not read for a shared file" because callers use "one function." Five reads bypass `lookup_repository` (`config/load.py:57`): `measure.py:128` and `:163`, `watch/watch_loop.py:64`, and `watch/watcher.py:86` and `:203`. If `repositories` is None for a shared file, `report` raises `TypeError` at `measure.py:128`. `report_errors` (`cli.py:80-86`) catches only `AgentPrResponderError`, so the user gets a traceback. `watch` fails at `watch_loop.py:64-67` with "names no repository under repositories", which is the wrong message. If `repositories` is an empty table instead, `report` prints an empty measure. Task 25 should say what `repositories` holds for a shared file, and name these five sites. Task 32's criterion "Commands still refuse a shared file" (line 205) is not met as written.

### [CONCERN] The `watch` command has no path to the shared pass

`watch` runs `watch_loop.watch`, which calls `_load_at_startup` (refuses a shared file), then `Watcher.announce` and `Watcher.poll`, which read `config.repositories` (`watcher.py:64-67`, `:86`, `:200-206`). Task 33 (lines 215-218) says `watch` works on a shared file and adds the shared pass "beside watcher.py", but it never says how `watch_loop` chooses the shared pass or what `announce` prints for it. It also does not add the D11 lines to `LineLabel` (`watch/line_labels.py:8-16`, which has no `list` or `skipped` label; design lines 260-265).

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 33 is too large, and it does not say how the watcher reaches the shared pass" (src/agent_pr_responder/watch/watcher.py:69)

Task 33 (line 209, effort 4/5) has seven bullets. They cover a check change, a read-context refusal, a new `attend_shared` module (D13), the shared pass with its skip rules and D11 lines, wiring for four commands, removal of a refusal, and extraction of a shared printer. It has no test bullet. Nothing wires the shared pass into the watcher: `Watcher.poll` (`watcher.py:69-91`) has no shared branch, `announce` and `_repositories_by_host` read `config.repositories` (`watcher.py:200-206`), and `_load_at_startup` (`watch_loop.py:60-68`) requires it. `LineLabel` (`watch/line_labels.py:8-16`) has no `list` or `skipped` label for D11's lines (design lines 259-265). Split it into: (a) `attend_shared` for `fix`, with the read and check changes; (b) the shared pass, the watcher dispatch and the labels; (c) command wiring and the refusal removal.

### [CONCERN] Shared Workspaces are not given the app's commit identity

Task 32 (line 199) builds one `Workspace` per repository and purpose "with the same credentials." The part 1 Workspace takes a `commit_identity` argument that defaults to git's global configuration (`workspace/read_commit_identity.py:21-32`). Design D5 (line 207) says commits are the app's, read once at startup. Task 32 does not pass the identity or say that Task 24's id read happens in `open_instance`. A shared run would commit as whoever has `user.name` set on the host. Task 34's two-repository check (line 228) would catch it late.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 24's commit identity is never handed to the shared Workspace" (project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:199)

Task 24 (line 102) builds the `CommitIdentity` `{slug}[bot]`. Task 32 (line 199) gives each shared `Workspace` "the same credentials" and says nothing about the identity. Part 1's Task 10 (part 1 file line 159) adds a `commit_identity` argument, but no task passes the app's identity to it. Commits would then be made under the operator's git configuration. That breaks design line 401 ("commits ... carry the app's name") and walkthrough step 6. Add the wiring to Task 32.

### [CONCERN] The daily limit comes after a commit that runs other people's jobs

Task 33 (line 216) makes the shared pass run rounds on everyone's pull requests and cites Data Flow steps 1 to 5. Step 5 (design line 105) counts each job at its first model call, but the counting is Task 35 (lines 234-241), after the commit at Task 34 (line 232). A checkpoint at Task 34 is an instance that runs unlimited jobs for every author. Design lines 561 and 565 put the limit in step 7 with the shared pass. Move Task 35 before Task 33, or move the commit after Task 35.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The daily limit lands after rounds start on other people's pull requests" (project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:232)

Design step 7 bundles "the daily limit, rounds and merging on everyone's pull requests" and says "Only now does other people's code run" (design line 561). The task file runs rounds in Task 33, commits them at Task 34 (line 232), and adds the limit in Task 35 (line 245). Task 35 needs `attend_shared` from Task 33. The commit at line 232 therefore allows unbounded model spend, although `daily_jobs` is required in config (design line 238). Move Task 35 before that commit.

### [CONCERN] `respond` is never given the counting worker

Task 35 (lines 239-240) gives the counting worker to `attend_shared` and says "`respond` counts and is not refused," but nothing wires `respond`. `cli.py:136` passes `ProcessWorker()` directly into `run_round`. Design D9 (line 241) says a `respond`, a dry run included, is counted. Task 35 should say that `respond` and its dry run get the counting worker from the instance built in Task 32, or a person's `respond` bypasses the limit.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 35 does not say how `respond` gets the counting worker, or whether dry runs count" (project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:239)

Task 35 (line 239) gives the counting worker to `attend_shared` for each job, and its test (line 240) says `respond` counts. Task 33 (line 217) says only that `respond` "works on a shared file." Task 38 (line 277) says `respond` runs the list through `attend_shared`, which Task 33 never states. Design line 241 says a `respond` "a dry run included, is counted," and Task 35 does not say dry runs count. Name the route: `respond` calls `attend_shared` with the counting worker, dry runs included.

### [CONCERN] Task 28 asks for "real values" in a document that must name no real person

Task 28 (line 150) says the example is "with real values, so that it is valid." Context Summary line 29 and Task 40 (line 306) say nothing committed or documented names a real organization, host, app or person. The example needs valid but fictitious values, such as an example login and a placeholder model name.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 28's "real values" conflicts with the file's own rule" (project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:150)

Task 28 (line 150) asks for an example file "with real values." The Context Summary (line 29) says nothing committed names a real key, token, organization or person. The design uses the same phrase (design line 403). Say what the values are: valid values, with placeholder logins and commands the repository has.

### [CONCERN] Task 36 hands a live check to a person, and cites a module path that no longer exists

Task 36 (line 253) says "The live check of slice 101's Task 27 … once by hand." The agent can run it itself: model spend is pre-authorized (Context Summary line 29). Replace it with a command the agent runs and records, for example `python -I -m agent_pr_responder.worker.child` in a scratch worktree with a `list` request. Slice 101's Task 27 (`101-tasks.judge-and-fix-dry.md:355-361`) uses the old `review_agent.worker.child` path, so name the current one.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 36's live check is left to a person and cites a procedure that checks the opposite" (project-documents/user/tasks/101-tasks.judge-and-fix-dry.md:362)

Task 36 (line 253) says "once by hand." Live runs and model spend are pre-authorized (line 29), so the agent can run it. The procedure it cites, slice 101's Task 27, requires that "the scratch file was edited" (101 line 362). Task 36 requires the worktree to be unchanged. Write the check as the agent's own command: run the child with kind `list` on a scratch repository, check exit 0, check that `read_answer` accepts the message, and check that `git status` is clean.

### [CONCERN] The projectState says part 1 is done, but the repository does not have it

`projectState` (lines 11-13) says "Part 1 of this slice is done: participants, credentials, … exist." Part 1's file has every task unchecked and status `not_started`. `participants.py`, `settings_source.py`, `instance.py` and `host/credentials.py` are not in `src/agent_pr_responder`. The prerequisite (line 24) is correct, but the frontmatter states a fact that is not true. Write it as "not started; needs part 1 checked off."

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The file says part 1 is done, and it is not" (project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:11)

The projectState (lines 11-13) says participants, credentials, job directories, the settings source and the instance exist. In the tree, `src/agent_pr_responder/participants.py`, `settings_source.py`, `instance.py`, `host/credentials.py` and `host/gh_runner.py` do not exist, and part 1's boxes are unchecked. Context Summary line 24 requires them checked before part 2 starts. Mark part 2 as waiting on part 1.

### [FAIL] Part 2's test rule forbids the set-up changes its tasks and the design require

Line 26 says tests "stay as they are, except where a task names a design decision." The design's Migration Plan (`project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:373`) expects set-up changes "in every test that calls a function whose signature changes or builds what it takes." Task 23 makes `Author` require `__typename`, Task 30 adds a method to `HostPort`, and Task 36 adds `kind` to `Worker.call` and `WorkerRequest`. None of these names a decision that reverses an assertion, so the rule blocks the mechanical edits that make the checks pass. Part 1's rule (its line 40) allowed mechanical updates in the task that makes the change. Restore that rule in part 2's Context Summary.

Reviewer: haiku-xhigh, run 2

Also raised in run 1: "The test rule for part 2 contradicts the inherited rule, and several test files break unnamed" (tests/support/pages.py:20)

Context Summary line 26 says part 2's tests "stay as they are, except where a task names a design decision," while line 24 says the rules are part 1's, and part 1's rule (part 1 file, line 40) allows mechanical updates. Task 23 makes `__typename` required on `Author` (lines 89-91), which breaks inline GraphQL dicts in `tests/support/pages.py:20`, `tests/support/cli_records.py:46`, `tests/support/dry_round_setup.py:46`, `tests/test_cli.py:149` and `:227`, `tests/test_cli_respond.py:87`, `tests/test_cli_watch.py:75`, `tests/test_github_host.py:124` and `:197`, and `tests/test_answered_review.py:65`. Task 30 adds a `HostPort` method that `tests/support/recording_host.py` must implement (design line 92). Neither task names these files. Restate the rule in part 2's context and name them.

### [CONCERN] Task 25 relies on a refusal that no task builds

Line 114 says `config.repositories` is not read for a shared file because "the callers of today ask for one person's sections through one function, which refuses a shared file as the Context Summary says." Context Summary line 27 instead says each command refuses a shared configuration with a `ConfigError` that says it is not built yet. No task names the function or adds that message, and Task 32 (line 205) requires "Commands still refuse a shared file." Task 33 (line 217) then removes "the refusal of Task 25", which is never defined. Name the function (`lookup_repository`, `config/load.py:49`, is the likely one) and the message, and assign them to Task 25.

Reviewer: haiku-xhigh, run 1

### [CONCERN] `findings` on a `list` or `off` pull request would be refused

Task 33 (line 214) makes `read_round_context` refuse settings that are not `FixSettings`, as design D3 (line 163) says. `findings` reads through `read_review_state` → `read_round_context` (`review_state.py:61-68`). Design D11 (line 267) says `findings` works on the server as the app, and D7 has people's agents read `list` comments. So `findings` on a `list` or `off` pull request would be refused, while Task 33 (line 217) says `findings` works on a shared file. The plan needs a read for `findings` that accepts any kind, or the design needs to say `findings` is refused.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 35 omits the atomic write that D9 requires

Design D9 (line 240) says the starts file "is replaced by renaming a temporary one." Task 35 (line 238) says only that it reads and writes the file under the run lock. A kill during a plain write leaves a truncated file, which D9 (line 242) turns into an error that stops every job until a person deletes it. Name the temp-file-and-rename write and test a kill during it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 29 does not say how instructions reach `prepare_round`

Task 29 (line 161) says "`prepare_round` is given them from the settings." `prepare_round` takes a `RepositoryConfig` (`prepare_round.py:63-68`) and is called from `run_round.py:169` and `answer_in_worktree.py:59`. `RoundContext` keeps only a `RepositoryConfig` (design D3 line 163; `round_context.py:13-21`), and instructions exist only on `FixSettings`. The task must name the path, either a field on `RoundContext` or a parameter passed through `run_round` and `answer_in_worktree`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] No test that one person's instructions or model stay with that person

The success criterion "A person's instructions and model are used for their pull requests only" (design line 400) has no test. Task 29 tests each prompt with and without instructions, Task 27 tests a model that is not offered, and Task 34 (line 225) tests two authors by mode. Add a test that author A's instructions and model never reach author B's worker call.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 32 does not list the `model_env` change test

Design Test Case line 465 says "`[app]` or `model_env` changes while the watcher runs → the poll fails and says to restart." Task 32 keeps both (line 200), but its test list (line 202) names only "a changed `[app]`."

Reviewer: haiku-xhigh, run 1

### [CONCERN] The container test for the refusal without a worker user is moved outside the container

Design line 419 requires "the container tests cover … the refusal without a worker user." Task 39 (line 290) says that refusal is checked "outside a container" by walkthrough step 3. Task 32's container test (line 203) covers only the key file. Name a `tests/container/` test for the refusal. As root with `WORKER` unset, `resolve_worker_user` already refuses (`worker_user/resolve.py:29-34`), so the test is cheap.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A process-level enterprise token can take the app's place on a `ghe.com` host

Task 20 (line 57) says `environment()` drops the `model_env` names and sets `GH_TOKEN`. It says nothing about `GH_ENTERPRISE_TOKEN` or `GITHUB_ENTERPRISE_TOKEN`, which the existing code treats as host credentials (`tests/test_isolated_env.py:34` and `:111-112`). Design D5 (lines 201-202) and Special Considerations (line 569) assume `GH_TOKEN` alone decides the token for a `ghe.com` host. Check how `gh` ranks these names for a `ghe.com` host, then have Task 20 unset or override the enterprise names and Task 21 test it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 31 must keep the worker's processes ended before the job directory is removed

Task 31 puts the job's home inside the job directory, and Task 8 (part 1) removes that directory "before anything runs." Today `open_worktree` ends the worker's processes first and says why: "a process a killed run left must not write while the next run sets up" (`workspace.py:151-156`). `end_run` does the same (`end_run.py:43-48`). Task 31 (line 186) should say the home is removed after `end_worker_processes`, or a killed run can write into a home being removed.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 39 does not say what the shared report does with merge hints

`collect_measure` reads `config.repositories` at `measure.py:128` and builds `sections_without_merge` at `:163`. `measure_report.py:24-29` renders each one with `merge_method_hint`, which points at `[repositories.<key>]` in the service file (`config/merge_method_hint.py:11-24`). Task 39 (line 288) changes `measure` for a shared file but does not say what the "Not merging" line becomes, such as the team file's `merge_method`, or whether it is dropped.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 23 breaks hand-built GraphQL author objects that it does not name

`Author` will require `__typename` (Task 23, line 89). The response models that hold it (`host/github_responses/thread_comment_node.py:13`, `comment_node.py:14`, `pull_request_node.py:21`, `review_node.py:19`) validate hand-built responses such as `tests/support/pages.py:20` and `tests/test_cli.py:227`. Similar literals are in `tests/support/cli_records.py:46`, `tests/test_cli_respond.py:87` and `tests/test_cli_watch.py:75`. Task 23's criterion (line 94) names only query texts and recorded responses. Name these builders in Task 23 and add the field to each.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 30 adds a `HostPort` method without updating the doubles the design names

Task 30 (line 172) adds `read_repository_pull_requests` to `HostPort` (`host/port/host_port.py:18`). The design (line 92) says `tests/support/recording_host.py` and `tests/support/pull_request_hosts.py` gain the new reads. `RecordingHost` and `PullRequestHosts` (`pull_request_hosts.py:34`) are doubles of `HostPort`, as their docstrings say (`recording_host.py:1`, `pull_request_hosts.py:1`). Under strict pyright they fail without the new method. Name both doubles in Task 30.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 36 changes `Worker.call` and `WorkerRequest` and breaks fakes and an exact-JSON test it does not name

Task 36 (line 251) adds `kind` to `Worker.call` (`worker/worker.py:14`) and to `WorkerRequest` (`worker_request.py:8`, `extra="forbid"`). These break: `ScriptedWorker.call` (`tests/support/scripted_worker.py:32`), `RejectingWorker.call` (`tests/support/dry_round_setup.py:82`), `tests/test_process_worker.py:57` (an exact dict of the stdin JSON), and `tests/test_worker_child.py:42` (a `WorkerRequest` built without a kind). Name them, and say whether `kind` has a default.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 38 does not say a `list` run skips setup, own review and the checks

D7 says "Setup, own review and checks do not run" (design line 218). Task 38 (lines 275-278) does not name that skip, and its tests (line 278) do not check it. Add the skip to Task 38, with a test that a `list` run calls no setup, own-review or check command.

Reviewer: haiku-xhigh, run 2

### [CONCERN] No test checks that a credential stays off command lines

Design line 408 says "No key, token or model credential appears in a command line, a log line, an error or a comment. A test checks each." Task 21 (line 66) tests errors and logs. Task 22 (line 79) tests the report, the log and the record comment. No task asserts on the argument lists of `gh` or git calls. Add that assertion to Task 21.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The walkthrough leaves pull requests open, and no step closes them

Steps 5, 7 and 8 open pull requests on `{name}` (design lines 447, 451, 453). Task 41's criterion (line 319) requires that none be left open, but no step closes them. Part 1's Task 18 (part 1 file line 258) closes its pull request and deletes its branch. Add the same close step for each walkthrough pull request.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 30's recording merges a settings file that Task 41 adds again

Task 30 (line 173) puts the settings file on `{name}`'s default branch through a merged pull request. Recording "without the file" then needs it absent, and no task removes it. Task 41's step 4 (design line 445) adds the file again through a pull request. Record "without" first and remove the file through a pull request, or make step 4 an identical merge.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Commit markers sit after 21 of the 23 tasks

The markers are at lines 45, 71, 83, 96, 107, 119, 130, 143, 155, 166, 180, 192, 207, 232, 245, 257, 269, 282, 296, 310 and 323. Each is at a tested point, but together they are nearly the "after every task" pattern. Group them at milestones, for example Tasks 19–21, 22–24, 25–28, 29–32, 33–34, 35–36, 37–38 and 39–41.

Reviewer: haiku-xhigh, run 2

### [NOTE] `list_pull_requests` changes in Task 30 but only Task 39 needs them

Task 30 (line 172) says `list_pull_requests` "can leave out the author and take a first day." Its only caller is `measure` (`measure.py:133`), and the first-day bound is tested in Task 39 (line 289). Moving the change to Task 39 keeps the signature change with its test.

Reviewer: haiku-xhigh, run 1

### [NOTE] `SettingsError` and `WorkLimitError` have no task that defines them

Tasks 26 (line 125) and 35 (line 238) raise these errors. Design line 85 puts both in `errors.py` as `AgentPrResponderError` subclasses. Name the file.

Reviewer: haiku-xhigh, run 1

### [NOTE] The app's writer login should be the slug, not the `[bot]` form

`identify_operator` returns `viewer.login`, which is `{slug}[bot]` (`github.py:97`, design D4 line 185). Task 30 (line 174) says the writer is the app without a host call, and Task 27 has `read_writer` return an `Operator`. The login must be the slug, as Task 23 implies, or the writer never matches. Say so in Task 30.

Reviewer: haiku-xhigh, run 1

### [NOTE] A shared config that cannot be read is not tested

Design D10 (line 247) says a file that cannot be read counts as one person's and is reported as today. Task 32's test list does not include it.

Reviewer: haiku-xhigh, run 1

### [NOTE] A top-level `merge_method` in a shared file is accepted and ignored

`Config.merge_method` is a top-level field, so a shared file that sets it loads without error. Design D2 says `merge_method` is the team's. Task 25 should refuse it, or the shared model should not have the field.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 33 is too large for one task

Task 33 (effort 4/5) holds six changes: `check_pull_request`, `read_round_context`, a new `attend_shared` module, the shared pass with the D11 lines, the command changes, and the printing helpers. It has no tests of its own. Splitting it, with the `attend_shared` core first, would give each commit a test set.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 38 is large but cohesive

Task 38 (4/5) covers `decide_list`, `run_list`, `ListContext`, the put-back, the crashed-round close, the wiring, and all remaining List tests. Acceptable. If it runs long, move the put-back and the crash close into their own task.

Reviewer: haiku-xhigh, run 1

### [NOTE] Part 1 Task 6 says `GH_ENV_OVERRIDES` "moves here," but it is in `process/`

This is in part 1, outside this file. `GH_ENV_OVERRIDES` is defined in `process/gh_environment.py:8` and imported by `workspace/build_isolated_env.py:9`. Part 1 Task 6 (line 112) says it moves into `host/gh_runner.py`, which would make `workspace` import `host`. Part 1's review should settle where it stays.

Reviewer: haiku-xhigh, run 1

### [PASS] The pins match the lock file, and the test tasks follow their implementation

`cryptography` 50.0.2 (`uv.lock:212-213`) and `pyjwt` 2.15.1 (`uv.lock:795-796`) match Task 19's pins. Task 20 is followed by its tests in Task 21, and Task 33 by Task 34. Commit markers sit after tested tasks.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 22 has a garbled phrase, and "very short" is undefined

"and the instance the key's lines" reads as a typo for "and the key's lines." Line 77's "very short" has no threshold. Name a minimum length.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 27 does not state the `merge_method` rule that its test pins

D3 (design line 160) says `merge_method` is the team's when `merge` is true for the author, and off otherwise. Task 27's test (line 139) pins that a person's `merge = false` means no merge, but the resolve step (line 137) does not say so.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 32 names an `open_instance` function that part 1 does not define

Part 1's Task 16 (part 1 file line 229) creates an `Instance` class with `plain_workspace()` and `round_workspace()`. Part 2 names `open_instance` without saying whether it is new or replaces `Instance`.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 31 hard-codes the model's variable and does not name the wiring

`COPIED_NAMES` copies `CLAUDE_CODE_OAUTH_TOKEN` from the parent into every command today. Task 31 (line 186) says it "is not copied into it," which is unclear, and it names the variable rather than `[shared] model_env`. Say that the shared environment drops the model's names from the copied set, and that `with_model_env` (part 1 Task 12) supplies them to the worker and the own review only.

Reviewer: haiku-xhigh, run 2

### [NOTE] `SettingsError` and `WorkLimitError` have no task that creates them

Tasks 26 and 35 raise these errors. The design (line 85) puts them in `errors.py`, and no task names that file.

Reviewer: haiku-xhigh, run 2

### [NOTE] The Context Summary's refusal wording disagrees with Tasks 25 and 33

Line 27 says Task 33 removes the refusal. Task 33 (line 217) keeps it in `report` until Task 39. Say that `report` keeps it until Task 39.

Reviewer: haiku-xhigh, run 2

### [PASS] Pinned versions match the lock file

`pyjwt` 2.15.1 (`uv.lock:795`) and `cryptography` 50.0.2 (`uv.lock:212-213`) match Task 19 and the design's Dependencies section.

Reviewer: haiku-xhigh, run 2

### [PASS] The tool names Task 36 uses exist

`read_file`, `list_files` and `grep` are in the `sdk` tool table, so the `list` tool set names existing tools.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 27697 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 160
- Tokens — prompt / cached / cache write / completion / reasoning: 7509588 / 7033616 / 475868 / 307259 / not computed
- Duration: 1224.2 s
- Cost: $1.31
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

Task file revised on 20261230. It now has 24 tasks, 19 to 42.

- [fail] The rule on existing tests: corrected. Part 1's rule applies, mechanical updates included.
- [concern] The daily limit after other people's jobs: corrected. The limit is Task 33, before anything can start a job (34 to 36).
- [concern] `config.repositories`, its readers and the refusal: Task 25 now adds one method that every reader uses, with the refusal in it, and tests all five commands.
- [concern] How `watch` reaches the shared pass, and the labels: in Task 35.
- [concern] The app's commit identity and `model_env` for shared workspaces: in Task 32, with a test.
- [concern] How `respond` counts: through `attend_shared`, dry runs included (Tasks 34 and 35).
- [concern] `findings` for `list` and `off`: Task 34, and D11 of the design.
- [concern] The starts file's replacement by renaming: in Task 33, with a test.
- [concern] How instructions travel, and that they stay with their person: Tasks 29 and 36.
- [concern] Tokens under `gh`'s other names, and command lines: Tasks 20 and 21.
- [concern] The refusal without a worker user in the container, the `model_env` change, the home's removal order: Tasks 31 and 32.
- [concern] The report's hint on merging, hand-built responses, the host doubles, the worker's kind, the skipped steps of a list, closing the walkthrough's pull requests, the recording without a settings file: each is in its task.
- [concern] "Real values", "by hand" and the project state: reworded.
- [concern] Too many commit markers: not changed. Each is at a tested point, and a smaller commit is easier to undo.
- [note] The new errors, the slug, a top-level `merge_method`, the register's minimum, `open_instance`: each has its sentence. Task 33 of the reviewed file is now three tasks.
