---
docType: review
layer: project
reviewType: slice
slice: one-shared-instance-as-a-github-app
targetKind: slice
rulesSource: project
projectRules: []
project: review-agent
verdict: FAIL
verdictSource: derived
sourceDocument: project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261229
dateUpdated: 20261229
reviewedSha: 12be7b700d1d57469a74feca34c2ac9c2ccdf7f7
reviewedBlob: 7f3d4111d93ecdeb39e840dd27728c874a8e082d
reviewedBlobCurrent: true
injected:
  - key: input
    path: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
    chars: 42466
    sha256: 3022f5aedbdfa83aa8bbe115c3fc41135ea45939242925e6fe4fc669eec1e354
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 20169
    sha256: 85b9f800bf0e7693055784acff03c13248bfa0dcea8ce889f861a7a12b4fb6ea
    whole: true
filesRead:
  - "src/agent_pr_responder/round/check_round_can_start.py"
  - "src/agent_pr_responder/review_state.py"
  - "src/agent_pr_responder/config/load.py"
  - "src/agent_pr_responder/host/port/operator.py"
  - "src/agent_pr_responder/config/repository_config.py"
  - "src/agent_pr_responder/config/config.py"
  - "src/agent_pr_responder/config/worker_config.py"
  - "src/agent_pr_responder/config/watch_config.py"
  - "src/agent_pr_responder/host/gh_calls.py"
  - "src/agent_pr_responder/host/github.py"
  - "src/agent_pr_responder/host/github_open_pull_requests.py"
  - "src/agent_pr_responder/host/github_authored_pull_requests.py"
  - "src/agent_pr_responder/host/github_queries.py"
  - "src/agent_pr_responder/process/gh_environment.py"
  - "src/agent_pr_responder/workspace/workspace.py"
  - "src/agent_pr_responder/workspace/workspace_paths.py"
  - "src/agent_pr_responder/workspace/build_isolated_env.py"
  - "src/agent_pr_responder/workspace/worktree.py"
  - "src/agent_pr_responder/worker/process_worker.py"
  - "src/agent_pr_responder/worker/child.py"
  - "src/agent_pr_responder/round/run_command.py"
  - "src/agent_pr_responder/round/run_round.py"
  - "src/agent_pr_responder/round/real_run.py"
  - "src/agent_pr_responder/round/round_commands.py"
  - "src/agent_pr_responder/round/answer_in_worktree.py"
  - "src/agent_pr_responder/round/record_writer.py"
  - "src/agent_pr_responder/findings/select.py"
  - "src/agent_pr_responder/round/answered_review.py"
  - "src/agent_pr_responder/round_record/find.py"
  - "src/agent_pr_responder/round_context.py"
  - "src/agent_pr_responder/logins.py"
  - "src/agent_pr_responder/round_record/marker.py"
  - "src/agent_pr_responder/squadron_marker.py"
  - "src/agent_pr_responder/watch/watcher.py"
  - "src/agent_pr_responder/watch/watch_loop.py"
  - "src/agent_pr_responder/watch/decide_watch.py"
  - "src/agent_pr_responder/cli.py"
  - "src/agent_pr_responder/worker_user/resolve.py"
  - "src/agent_pr_responder/worker_user/check_isolation.py"
  - "src/agent_pr_responder/worker_user/end_processes.py"
  - "src/agent_pr_responder/config/path.py"
  - "src/agent_pr_responder/end/end_pull_request.py"
  - "src/agent_pr_responder/end/check_loop_ended.py"
  - "src/agent_pr_responder/round_record/writer.py"
  - "src/agent_pr_responder/measure.py"
  - "src/agent_pr_responder/measure_report.py"
  - "src/agent_pr_responder/worker/prompt.py"
  - "src/agent_pr_responder/worker/worker_request.py"
  - "src/agent_pr_responder/worker/worker.py"
  - "pyproject.toml"
  - "src/agent_pr_responder/workspace/build_git_args.py"
  - "src/agent_pr_responder/workspace/refresh_clone.py"
  - "src/agent_pr_responder/workspace/run_git.py"
  - "src/agent_pr_responder/watch/line_labels.py"
  - "src/agent_pr_responder/round/check_unattended_round.py"
  - "src/agent_pr_responder/round/review_request.py"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "tests/test_cli_worker_user.py"
  - "project-documents/user/reviews/110-review.slice.one-shared-instance-as-a-github-app.md"
  - "src/agent_pr_responder/errors.py"
  - "project-documents/user/slices/109-slice.start-squadron-reviews.md"
  - "src/agent_pr_responder/workspace/give_tree.py"
  - "src/agent_pr_responder/workspace/repository_env.py"
  - "src/agent_pr_responder/workspace/end_run.py"
  - "src/agent_pr_responder/workspace/read_commit_identity.py"
  - "docs/container.md"
searches:
  - "list_files src/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep Operator\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep viewerPermission|viewer_permission in /Users/manta/source/repos/manta/agent-kit"
  - "grep def lookup_repository|def identify_operator|def read_operator|def check_pull_request|def read_round_context in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep ^\\s*(def |class ) in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host"
  - "grep ^\\s*(def |class )|^[A-Z_]+ =  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/workspace"
  - "grep \\.run\\(|run_as=|worktree\\.env|\\.env\\b in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep GitHubHost\\(|Workspace\\(|ProcessWorker\\(|Watcher\\(|load_config\\(|resolve_worker_user|check_isolation|hidden|def |Operator|identify_operator|state_dir\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/cli.py"
  - "grep GitHubHost\\(|Workspace\\(|ProcessWorker\\(|Watcher\\(|read_round_context\\(|run_round\\(|end_pull_request\\(|collect_measure\\(|read_commit_identity|identify_operator in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep Operator\\(|Measure\\(|RepositoryConfig\\(|Config\\(|GitHubHost\\(|Workspace\\(|Worktree\\(|PullRequest\\(|ProcessWorker\\(|read_round_context\\(|identify_operator|lookup_repository in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep Operator\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep repositories is required|missing|requires? repositories|no repository|names no repository|\"repositories\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files **/* in /Users/manta/source/repos/manta/agent-kit/docs"
  - "grep ^#+ |CLAUDE_CODE_OAUTH_TOKEN|env-file|worker user|AGENT_PR_RESPONDER_WORKER_USER in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep ^#+ .*Model sign-in|Model sign-in in /Users/manta/source/repos/manta/agent-kit/project-documents/user/reference/010-reference.agent-system.md"
  - "grep name = \"(pyjwt|cryptography|squadron-ai)\"|^\\[project\\]|dependencies|pyjwt|cryptography|squadron in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^name = \"(pyjwt|cryptography|squadron-ai)\"$ in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep 110|111|112|one-shared|shared instance|daily|instructions|list mode|`list` in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep \\[app\\]|110|D8|daily|work-starts|local file|row|viewer|shared|identity|app's token|installation in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/109-slice.start-squadron-reviews.md"
  - "grep read_round_context\\(|run_round\\(|end_pull_request\\(|Watcher\\(|check_round_can_start\\(|RoundRecordWriter\\(|read_review_state\\(|read_findings\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep IsolationError|config|AGENT_PR_RESPONDER_WORKER_USER|def test_ in /Users/manta/source/repos/manta/agent-kit/tests/test_cli_worker_user.py"
  - "grep ^test:|AS test|FROM .* AS|--target in /Users/manta/source/repos/manta/agent-kit"
  - "grep is:pr|author:|repo:|search|assert .* in query|QUERY|== .*_QUERY in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep read_authored_pull_requests|list_pull_requests|collect_measure|AUTHORED_PULL_REQUESTS_QUERY|author_login in /Users/manta/source/repos/manta/agent-kit/tests/test_measure.py"
  - "grep review\\.yml|checks\\.yml in /Users/manta/source/repos/manta/agent-kit/project-documents/user"
  - "grep ^### \\[(FAIL|CONCERN|NOTE)\\] in /Users/manta/source/repos/manta/agent-kit/project-documents/user/reviews/110-review.slice.one-shared-instance-as-a-github-app.md"
  - "grep COMMANDS|COMMAND_IDS|\\[\"respond\"|\\[\"watch\"|\\[\"findings\"|\\[\"end\"|\\[\"report\" in /Users/manta/source/repos/manta/agent-kit/tests/test_cli_worker_user.py"
  - "list_files src/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files docs/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep 110|111|112|one-shared|shared instance|Shared|shared in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep Model sign-in|model sign-in|service account|Console in /Users/manta/source/repos/manta/agent-kit/project-documents/user/reference/010-reference.agent-system.md"
  - "grep _round_workspace|def |worker_user|check_isolation|identify_operator|Operator\\(|GitHubHost\\(|operator|config_path|hidden|lookup_repository|load_config in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/cli.py"
  - "grep class GitHubHost|def __init__|def gh_env|def read_call|def _mutate|def read_pages|def list_pull_requests|def list_open_pull_requests|def list_authored|def identify_operator|def request_review|def read_pull_request|def read_comments|def read_threads|def read_review|def read_branch|def read_rules|def \u2026 in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host"
  - "grep [Oo]perator in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep \\.operator\\b|operator=|Operator\\b|identify_operator|operator\\.login|operator\\) in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep [Oo]perator in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep \\.run\\(|read_commit_identity|run_git\\(|run_git_result\\(|subprocess|_runner\\.run in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep run \\(|no round|end:|watching|run:|no round: in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def |repositories|_printed|config in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/watch/watcher.py"
  - "grep providers|profile|env-file|CLAUDE_CODE_OAUTH_TOKEN|HOME|home|setup-token|docker run|^#+ |-e |--env in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep class |: |def  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/port/pull_request.py"
  - "grep class Author|login|__typename|type|class  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/github_responses/author.py"
  - "grep HOME|CLAUDE_CODE_OAUTH_TOKEN|isolation|index|def test_|== \\{|keys|set\\( in /Users/manta/source/repos/manta/agent-kit/tests/test_isolated_env.py"
  - "grep \"run: |no round: |run \\(|watching in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\bGitHubHost\\(|\\bOperator\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep isolation|\"index\"|/ \"index\"|state_dir / \"|index\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep check_pull_request|merge_by|def |\\.merge\\(|mark_ready|ready|waiting|round record|find_round_record in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/end"
  - "grep squadron|requires-python|version|pyjwt|cryptography|pyright|strict in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep def test_|end_worker_processes|leftover|kill in /Users/manta/source/repos/manta/agent-kit/tests/container/test_worker_leftovers.py"
  - "grep def test_|end_worker_processes|kill in /Users/manta/source/repos/manta/agent-kit/tests/test_end_worker_processes.py"
  - "grep MARKER|<!--|startswith|in body|first line|marker in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/round_record"
  - "grep @app\\.command|^    [a-z_]+: [A-Za-z\\[\\]| ]+( =|$) in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep ^name = \"(pyjwt|cryptography)\"$ in /Users/manta/source/repos/manta/agent-kit/uv.lock"
turns: 157
promptTokens: 12197124
cachedTokens: 11574013
cacheWriteTokens: 622979
completionTokens: 418351
durationSeconds: 1752.7
costUsd: 1.891679
squadronVersion: 0.26.12
findings:
  - id: F001
    severity: concern
    category: error-handling
    summary: "A reviewer or person written as `<name>[bot]` silently matches nothing"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:140-141"
  - id: F002
    severity: concern
    category: integration
    summary: "D13 says a job writes only under `jobs/`, but the worktree and clone stay where they are"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:269"
  - id: F003
    severity: concern
    category: integration
    summary: "The `report` window is not limited to a shared instance, and it departs from the architecture's complete count"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:254"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F004
    severity: concern
    category: security
    summary: "The own review also gets the model credential, and the stated open risk leaves it out"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:238-240"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F005
    severity: concern
    category: walkthrough
    summary: "The walkthrough and the success criteria use a file the design never creates"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:390"
  - id: F006
    severity: fail
    category: security
    summary: "Root reads a git configuration and index that the design moves into per-job directories without saying who owns them"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:117"
  - id: F007
    severity: concern
    category: state
    summary: "A start is counted before the model runs, so failures before the model consume the daily limit"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:102"
  - id: F008
    severity: concern
    category: integration
    summary: "The daily limit does not match slice 109's review limit, and the architecture puts the review count in the team's file"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:367"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F009
    severity: concern
    category: integration
    summary: "The team file's schema has no `review` table, although the integration section says the team's file carries one"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:135-143"
  - id: F010
    severity: concern
    category: integration
    summary: "The writer's login is stored in one form and compared in another"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:164"
  - id: F011
    severity: concern
    category: error-handling
    summary: "The new failures have no error class, so the CLI and the watcher may not catch them"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:104"
  - id: F012
    severity: concern
    category: error-handling
    summary: "The `urllib` token and installation calls have no timeout"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:195"
  - id: F013
    severity: concern
    category: under-specification
    summary: "The component table leaves out modules whose behaviour the decisions change"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:73-90"
  - id: F014
    severity: concern
    category: migration
    summary: "The refusal ordering breaks an existing test"
    location: "tests/test_cli_worker_user.py:68-85"
  - id: F015
    severity: concern
    category: migration
    summary: "The migration plan names only the `Operator` change; several signatures change too"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:360"
  - id: F016
    severity: concern
    category: state
    summary: "A started record under `off` is never closed"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:98"
  - id: F017
    severity: concern
    category: state
    summary: "An owner's record makes a pull request that a shared instance skips for good"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:178"
  - id: F018
    severity: concern
    category: state
    summary: "An unreadable starts file stops every job until a person edits it"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:230"
  - id: F019
    severity: concern
    category: proportionality
    summary: "Proportionality: prose repeats the test cases, and the Value and risk sections restate other material"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:25-31"
  - id: F020
    severity: fail
    category: regression
    summary: "The per-job empty home breaks existing one-person containers"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:237"
  - id: F021
    severity: concern
    category: sequencing
    summary: "Removing the kill-all cleanup leaves the next job exposed to a killed job's processes"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:272"
  - id: F022
    severity: concern
    category: verification
    summary: "The \"existing tests unchanged\" proof fails at the steps that move paths and `HOME`"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:360"
  - id: F023
    severity: concern
    category: state-sequence
    summary: "`end` can mark ready or merge an `off` pull request"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:253"
  - id: F024
    severity: concern
    category: state-sequence
    summary: "A pull request moving between instances can be run by both"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:178"
  - id: F025
    severity: concern
    category: under-specification
    summary: "The \"unchanged\" lines are shown in the shared format"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:246-251"
  - id: F026
    severity: concern
    category: under-specification
    summary: "The component table omits worker-user modules that D10 changes"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:73-88"
  - id: F027
    severity: concern
    category: under-specification
    summary: "\"Anything that would silently do nothing is an error\" does not say which keys"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:141"
  - id: F028
    severity: concern
    category: verification
    summary: "The Test Cases omit three normal-use behaviours the design decides"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:475-497"
  - id: F029
    severity: concern
    category: error-handling
    summary: "A failed job-home removal leaves the next job's home unclean, and no rule covers it"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:117"
  - id: F030
    severity: concern
    category: proportionality
    summary: "Proportionality: D13 and D12 restate later or reference material, and edge-case prose repeats Test Cases"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:262-280"
  - id: F031
    severity: concern
    category: integration
    summary: "The slice 109 contract this design relies on does not match slice 109's design"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:367"
  - id: F032
    severity: note
    category: cost-control
    summary: "Count the dry run as the design already does, and say so"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:229"
  - id: F033
    severity: note
    category: under-specification
    summary: "The day's limit is described as a service-wide setting, but the contract puts it per repository"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:127"
  - id: F034
    severity: note
    category: under-specification
    summary: "`own_review` has two types under one name, and the reviewers list may be empty"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:322"
  - id: F035
    severity: note
    category: under-specification
    summary: "The startup calls the design relies on are not named"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:195-197"
  - id: F036
    severity: note
    category: under-specification
    summary: "Skipped pull requests print nothing, against the stated purpose of the watcher's lines"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:253"
  - id: F037
    severity: note
    category: under-specification
    summary: "The watcher-line example reads as the one-person format"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:246-251"
  - id: F038
    severity: note
    category: security
    summary: "The prober does not yet hide the key file"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:236"
  - id: F039
    severity: note
    category: testability
    summary: "Credential handling has no test line, and renewal failure is not covered"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:395"
  - id: F040
    severity: note
    category: proportionality
    summary: "The `urllib` path may be heavier than it needs to be"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:195"
  - id: F041
    severity: note
    category: proportionality
    summary: "Git's credential helper has two mechanisms, and one already exists"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:193"
  - id: F042
    severity: note
    category: alignment
    summary: "Dated GitHub claims cannot be reproduced from this repository"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:190"
  - id: F043
    severity: note
    category: state
    summary: "A `list` comment is left behind when a pull request moves to `fix`"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:209"
  - id: F044
    severity: note
    category: walkthrough
    summary: "The walkthrough says the agent runs every step, then blocks steps 4 to 8, and it relies on an undefined workflow"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:410"
  - id: F045
    severity: pass
    category: alignment
    summary: "Several existing-code claims hold"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:61"
  - id: F046
    severity: note
    category: accuracy
    summary: "The rate estimate is per repository and leaves out writes"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:203"
  - id: F047
    severity: note
    category: verification
    summary: "Several GitHub results are dated and cannot be checked from here"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:190"
  - id: F048
    severity: note
    category: verification
    summary: "A settings change while the watcher runs is tested only for `[app]`"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:452"
  - id: F049
    severity: note
    category: under-specification
    summary: "A deleted account's pull request has no settings rule"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:147"
  - id: F050
    severity: note
    category: under-specification
    summary: "`own_review` means two different things in two files"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:322"
  - id: F051
    severity: note
    category: sequencing
    summary: "A failed first write of the list comment still uses a daily start"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:213"
  - id: F052
    severity: note
    category: sequencing
    summary: "Step 4 closes crashed rounds before the run lock is taken"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:99"
  - id: F053
    severity: note
    category: error-handling
    summary: "The commit identity's id read has no call, transport or failure rule"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:197"
  - id: F054
    severity: note
    category: accuracy
    summary: "The example team file sets a round limit and a Copilot request that D12 says do not work together"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:323"
  - id: F055
    severity: note
    category: verification
    summary: "The walkthrough's settings-file steps use keys in the wrong places, and step 3 gives no command"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:432"
  - id: F056
    severity: note
    category: integration
    summary: "The architecture's host-port read list does not name the new reads"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:82"
  - id: F057
    severity: pass
    category: uncategorized
    summary: "The named interfaces exist, and `cli.py` builds the host in five places"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:66"
  - id: F058
    severity: pass
    category: uncategorized
    summary: "ListSettings avoids the required fields of RepositoryConfig"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:147-153"
  - id: F059
    severity: pass
    category: uncategorized
    summary: "The prerequisites, the plan status and the lock file hold"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:60"
  - id: F060
    severity: pass
    category: uncategorized
    summary: "The request-review refusal exists as D13 says"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:260"
  - id: F061
    severity: pass
    category: uncategorized
    summary: "Commands in the worktree go through one path"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:271"
  - id: F062
    severity: pass
    category: uncategorized
    summary: "The build order runs the worker boundary before the shared pass"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:528-529"
---

# Review: slice — slice 110

**Verdict:** FAIL
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 33 findings | $1.0380 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 34 findings | $0.8484 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 36 → 31 findings | $0.0053 |

## Findings

### [CONCERN] A reviewer or person written as `<name>[bot]` silently matches nothing

GraphQL authors are logins without `[bot]` (line 177). `select_findings` and `answered_review` compare reviewer logins with `login_in` (`src/agent_pr_responder/findings/select.py:40-45`, `round/answered_review.py:46`). So `reviewers = ["github-actions[bot]"]` matches no review and no thread, and nothing fails. Line 141 says anything that would silently do nothing is an error. Only `[people]` keys are normalised (line 330). Normalise `reviewers` and `[people]` keys the same way, and make `[people."github-actions[bot]"]` together with `[people.github-actions]` an error. Test line 458 covers only case differences.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "A bot named in `[people]` in the form the design shows never matches" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:330)

L330 says a bot is written `"<NAME>[bot]"` or `"<NAME>"`. L177 says all authors are read through GraphQL, "so the slug is the form compared". A bot's GraphQL login has no `[bot]` suffix; the design's own example is `github-actions`, and `github-actions[bot]` appears only as the viewer. So `[people."dependabot[bot]"]` never matches an author whose login is `dependabot`, and nothing says the suffix is removed. Dependency bots are the reason L159 gives for `off`. No test covers the bracketed key; L470 tests only "the same bot named in `[people]`".

Fix: state that a trailing `[bot]` is removed from a key before comparison, and add a test line with a `[bot]` key matching its bare author.

### [CONCERN] D13 says a job writes only under `jobs/`, but the worktree and clone stay where they are

Line 269 says "Everything a job writes is under its own `jobs/` directory". Line 119 says "The clones and worktrees stay where they are". The code keeps them elsewhere: the worktree is `state/worktrees/host/owner/repo/number` and the clone is `state/clones/host/owner/repo.git`, shared by every pull request in that repository (`workspace/workspace_paths.py:20-78`). The shared clone is what slice 111 must make per repository (line 278). Correct line 269 to name the real paths, and say that slice 110 keeps the shared clone.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: ""Everything a job writes is under its own `jobs/` directory" is false" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:269-270)

L269 says everything a job writes is under `jobs/`, and L270 says a call shares nothing with another but the starts file. The code disagrees. Worktrees are at `state_dir/worktrees/host/owner/repo/number` (`workspace/workspace_paths.py:67-78`), clones at `state_dir/clones/...` (lines 47-55), the index at `state_dir/index` (lines 37-40), and the run lock at `state_dir/lock` (lines 15-17, `workspace/workspace.py:111-122`). The design's own state table (L114-119) says clones and worktrees stay where they are, and L278 says the run lock must become per repository.

Fix: list the per-job paths that do move (index, gh config, git config, home, temporary directory) and say the clone and worktree stay per repository and per pull request. Drop "shares nothing" or limit it to the starts file and the run lock.

### [CONCERN] The `report` window is not limited to a shared instance, and it departs from the architecture's complete count

Line 254 sits under "What people see" without limiting the 90-day, any-author window to a shared instance. Today `collect_measure` counts every pull request the operator opened, with no date (`measure.py:116-133`, `host/github_authored_pull_requests.py:39`). If the window applies to one person, that instance's `report` output changes, against line 21 and criterion line 380. The window also departs from the architecture's measure, which must be complete: "so the count is complete and does not depend on any machine's files" (`project-documents/user/architecture/100-arch.review-loop.md:84`). Keep the window for a shared instance only and split the search by date to get past the 1,000-result bound (`host/gh_calls.py:26`, `host/github_authored_pull_requests.py:58-63`), or justify the cut. Also say where `Measure.sections_without_merge` (`measure.py:162-164`) reads `merge_method` from in a shared instance, since that setting moves into the team's file.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The 90-day `report` window departs from the architecture's complete count" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:254)

L254 says `report` covers pull requests "of the last 90 days by any author". The architecture reads the share from round records and says "the count is complete" (arch L84). A 90-day window makes the share a share of recent pull requests. The reason given is that a search "can be more than a search returns". The existing read already refuses that case: `host/github_authored_pull_requests.py:59-63` raises when a search matches more than it reads. The one-person report has no window (`measure.py:133` lists by author, and `github_authored_pull_requests.py:39` has no date filter). The sentence does not say whether the window applies to one person. Counting listed pull requests (L254, last sentence) also needs the list comment of every pull request in the window, and no read names that.

Fix: keep the whole history with a stated paging bound, or amend the architecture's measure definition. State whether the window applies to one person, and name the read that finds list comments.

### [CONCERN] The own review also gets the model credential, and the stated open risk leaves it out

Line 238 gives `model_env` to "the worker's call and the own review". The stated open risk (line 240) names only the worker. The architecture's exception names only "the worker's environment" (`project-documents/user/architecture/100-arch.review-loop.md:49`). The own review runs in the same worktree over the pull request's files (`round/round_commands.py:45-71`), so it is exposed to the same content. Either the own review loses the credential, or the risk line and the architecture's exception both name it.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The own review also receives the model credential, which the architecture's exception does not cover" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:238-240)

L238 gives `model_env` to "the worker's call and the own review". The own review runs in the worktree on the pull request's checkout (L239). Commands in the worktree go through `Worktree.run` (`round/run_command.py:42`), so code from the pull request can read the credential there as well. L240 names only the worker as the open exposure, and L503 says the reach is the checkout and the credential in `fix`. The architecture's exception (arch L49) says the credential is in "the worker's environment" and that "setup and check commands do not get it". It names no other process.

Fix: either drop the credential from the own review, or name the own review in the exception, the open-exposure paragraph and the risk section, and amend the architecture to match. The condition the PM accepted (one team whose members trust each other) would then cover it.

### [CONCERN] The walkthrough and the success criteria use a file the design never creates

Criterion line 390 and walkthrough step 2 (lines 420-424) use `docs/team-settings.example.toml`. The repository has no such file (`docs/` holds `container.md`, `first-day-ghe.md` and `work-config.example.toml`). Neither Technical Scope nor the deliverable lists say the design creates it, so step 2 cannot run from a clean start. Line 390 asks for "a file with real values", while the API contract (lines 315-337) uses `<PLACEHOLDER>` values. Step 2 also uses `{scratch}` (line 421), which is not defined. Add the file to the scope, say which values it holds, and define `{scratch}`.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Walkthrough step 2 cannot run as written" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:421-422)

Step 2 writes `{scratch}/wrong.toml` (L421-422), but `{scratch}` is defined nowhere. Only `{name}` and `{login}` are defined (L410). The step runs `docs/team-settings.example.toml` (L420), which is not a deliverable. The documentation criterion (L398) lists `shared-instance.md`, `team-settings.md` and `list-with-your-agent.md`, and `docs/` has no such file now. L390 needs the example to hold real values. Step 1's "prints what it printed before the slice" (L416) has no baseline capture.

Fix: add the example to the L398 deliverables, define `{scratch}` (for example, a temporary directory the step creates), and say to record the one-person output before any change.

### [FAIL] Root reads a git configuration and index that the design moves into per-job directories without saying who owns them

Root's git reads two files that D10 and D13 move into `jobs/`. The isolated git configuration is `GIT_CONFIG_GLOBAL` (`src/agent_pr_responder/workspace/build_isolated_env.py:61,81`). The index is `GIT_INDEX_FILE` (`workspace/worktree.py:177-179`). `Worktree._git` runs without `run_as`, so it runs as root (`workspace/worktree.py:168-181`, `workspace/run_git.py:35`). Today both sit under `state/isolation/` and `state/index`, which the isolation probe requires the worker not to write (`workspace/workspace.py:89-108`, `cli.py:243-244`). The design names worker ownership only for the home and temporary directory (line 237). It says the job directory holds the "isolated gh and git configuration" (line 117) and that everything a job writes is under `jobs/` (line 269). If the job directory or its gitconfig is made the same way as the home, the worker can write a `filter.<name>.clean` entry. `Worktree.tree_id` runs `git add --all` (`workspace/worktree.py:97`), so that command runs as root, with the app key and the token in root's reach. The plan already records a clean filter that runs on the next `git add` (`project-documents/user/architecture/100-slices.review-loop.md:38`). Specify that the job directory, gitconfig and index are root-owned, that only the home and temporary directory belong to the worker, and extend `check_isolation`'s shared list to the new files. Add a container test that the worker cannot write them.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A start is counted before the model runs, so failures before the model consume the daily limit

Data Flow step 5 counts the start "before the worktree" (line 102). D9 counts "a job … that calls the model" (line 227). A start is therefore counted when the token is fetched, and then the worktree, the fetch or the first comment write can fail without any model call. The fetch runs inside `open_worktree` (`workspace/workspace.py:149-168`, `workspace/refresh_clone.py:39-57`). The first `list` write is retried on every poll (line 478). At `poll_seconds = 60`, twenty failed polls of one repository use `daily_jobs = 20`. Every real job for that repository is then refused for the day, and the line says "at the limit" instead of showing the fetch failure. Count the start at the model call, or refund a start that never reached the model, and say which. This is the earlier review's start-count concern, still open.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The daily limit does not match slice 109's review limit, and the architecture puts the review count in the team's file

Line 367 says the service's file holds "the daily limit" for slice 109's reviews. The architecture puts "how many a day" in the team's `review` table (`project-documents/user/architecture/100-arch.review-loop.md:34`) and says the daily count of review starts is in slice 109's local file (`:41`). Slice 109 defines a `review.daily_limit` in the repository section (`project-documents/user/slices/109-slice.start-squadron-reviews.md:128`) and a service-file `daily_limit` (`:21`, `:152`). Slice 110 names the service key `daily_jobs` (lines 127, 227, 312), counts only rounds and lists (line 227), and keeps a different file, `work-starts.json` (line 228). The plan asks for "how much work a day" (`100-slices.review-loop.md:25`), and a review is work. State one counter or two, with the key names and the team or service placement agreed with slice 109.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The team file's schema has no `review` table, although the integration section says the team's file carries one

Line 367 says that in a shared instance the team's file "says whose pull requests are reviewed". Slice 109 puts its `review` table and an `authors` list in that file (`project-documents/user/slices/109-slice.start-squadron-reviews.md:21`, `:71`). The team schema in D2 (lines 135-143) and the API contract (lines 315-337) have neither. Unknown keys are an error (line 141), so a team file written to slice 109's contract is refused by this parser. Add the keys to the schema, or state that slice 109 adds them and that this parser accepts them now.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The writer's login is stored in one form and compared in another

`viewer` returns `{slug}[bot]` (line 196), and `identify_operator` maps it as is (`src/agent_pr_responder/host/github.py:91-97`). GraphQL returns the app's author login as `{slug}` (line 177). `login_in` compares exact text, ignoring case (`src/agent_pr_responder/logins.py:11-16`), and `find_round_record` matches the writer against comment authors (`round_record/find.py:19-21`). If `Participants.writer` holds `slug[bot]`, the instance never finds its own round record. Every round then starts as round 1, and `round_limit` never ends the loop. D4 says "the slug is the form compared" (line 177), but it does not say which form `Participants` stores or where the conversion happens. State it: store the slug for comparison, and keep `{slug}[bot]` for the startup check and the commit identity.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The new failures have no error class, so the CLI and the watcher may not catch them

The CLI reports only `AgentPrResponderError` (`src/agent_pr_responder/cli.py:80-94`). The watcher catches that per pull request (`watch/watcher.py:118-122`) and `ConfigError` per poll (`watch/watcher.py:75-82`). The design assigns no class to the team-file errors, unknown models, the instruction length, the starts file (line 230), the app and token calls (line 195), or the `pyjwt` and `cryptography` key errors. An uncaught one ends the unattended watcher and so every other repository, which lines 104 and 462 say must go on. Name each class (`ConfigError` for files, `HostError` for app and token calls, a new error for the starts file) and say that `urllib`, `pydantic` and `cryptography` exceptions are converted at the boundary.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The `urllib` token and installation calls have no timeout

Line 195 gives handling for an error answer and a dropped connection, but no timeout. The watcher polls each repository in turn inside one loop (`watch/watch_loop.py:41-52`), so one token request that never answers stops every repository. The `gh` calls use a 60-second timeout (`host/gh_calls.py:27`). Give the `urllib` calls a timeout, and add a test line for a call that never answers. Line 491 covers only error answers.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The component table leaves out modules whose behaviour the decisions change

Four groups are missing from the table:
- `host/github_open_pull_requests.py` and `host/github_authored_pull_requests.py` run `gh` through `read_call`, which uses `gh_env()` (`host/gh_calls.py:55`). `GitHubHost` reaches them through `list_open_pull_requests` and `list_pull_requests` (`host/github.py:99-109`). Under the design as written they get no token. A read that falls back to root's own `gh` configuration acts as whoever signed in there, against lines 194 and 388. The open-PR read is also the viewer's pull requests (`host/github_open_pull_requests.py:36-38`), not the repository read that D6 needs.
- `round/round_commands.py` and `round/run_command.py`. D10 gives `model_env` to the own review (line 238). `run_own_review` is at `round/round_commands.py:45-71`.
- `worker_user/end_processes.py`. D13 says this slice ends the rule that a job end kills every process of the worker user (line 272). `workspace/workspace.py:154` calls that function.
- `worker_user/resolve.py`. A worker user that is unset and not root returns `None` (`resolve.py:27-35`). That is the case in which a shared instance must refuse to start (line 235).

Also `pyproject.toml` is not in the table, though D5's prerequisites make `pyjwt` and `cryptography` direct dependencies (line 61).

Reviewer: haiku-xhigh, run 1

### [CONCERN] The refusal ordering breaks an existing test

Line 235 says a command reads the configuration first. `test_root_without_the_variable_is_refused_before_the_configuration` runs `respond` and `watch --once` with no configuration file. It expects the worker-user refusal, no `config.toml` in the message, and no host call. The current order in `cli.py:232-245` produces that. Under this design the configuration is read first, so the test fails, although line 360 says no existing expected output changes. Only the not-root, unset case returns `None` (`worker_user/resolve.py:27-35`) and needs the configuration. Keep the root refusal first and read the configuration only in that case.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The migration plan names only the `Operator` change; several signatures change too

Line 360 names the `Operator` set-up as the only test change. The design also changes `read_round_context`, which takes a source instead of a path (line 156; `review_state.py:24`). It changes `run_round` (`round/run_round.py:45-55`), the `Watcher` constructor (`watch/watcher.py:43-53`), `check_round_can_start`, which takes participants instead of an operator (`round/check_round_can_start.py:31-37`), and `RoundRecordWriter` (`round_record/writer.py:23-30`). Twelve test files and the stage helpers call these, for example `tests/test_review_state.py`, `tests/test_run_round.py`, `tests/test_watcher_end.py`, `tests/support/run_stage.py` and `tests/support/watch_stage.py`. Say which callers keep their old signature through a default, and which move.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A started record under `off` is never closed

An `off` pull request is skipped "with no further read" (line 98). A setting changed from `fix` to `off` during a started round "leaves the record as it is until the setting changes again" (line 484). The rule for a killed run is that a later run closes it (`round/check_round_can_start.py:47-55`). Under `off` no later run reads the record, so the pull request stays started until a person changes the setting back, which only a person can do. Closing a crashed started round needs no model call, so close it in any mode.

Reviewer: haiku-xhigh, run 1

### [CONCERN] An owner's record makes a pull request that a shared instance skips for good

Line 178 skips a pull request when "the owner has written a round record on it", and says that is how a person moves over, with what was started "finished by hand". Nothing ends the skip. A finished record from before the move blocks every later review, and only a person can clear it. The lookup is also not in the design: `find_round_record` matches only the writer (`round_record/find.py:19-21`), so an owner-login lookup must be new. Make the skip end once the owner's last record is finished, or add a command that hands the pull request over, and name the lookup.

Reviewer: haiku-xhigh, run 1

### [CONCERN] An unreadable starts file stops every job until a person edits it

Line 230 stops all jobs until the file is "fixed or deleted". The end rule keeps running (line 494). A state that only a person can end is the pattern the rule forbids. The writes are atomic renames (line 228), so corruption is unlikely. The design should still say what the instance does: keep stopping with the person's action named in the log, or treat an unreadable file as a full day and log it. Pick one, and name it in the test line.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Proportionality: prose repeats the test cases, and the Value and risk sections restate other material

Several edge cases appear once as prose and again as a Test Cases line: the 65,536-character handling (line 214 and line 485), the start written before the model (line 213 and line 478), the unreadable starts file (line 230 and line 494), and the instruction length (line 220 and line 464). The Value section (lines 27-31) restates PM dates and quotes that the plan already holds. The Risk Assessment (lines 501-506) repeats D10, and the Special Considerations GH_TOKEN bullet (line 537) repeats D5 (lines 192-193). Cut each prose case to its rule and keep the test line. Cut Value and the risk section to what is new. Line 195's Authorization-header argument can be one sentence. D13 is required by the plan's "checked against what slice 111 needs", so compress it rather than cut it.

Reviewer: haiku-xhigh, run 1

### [FAIL] The per-job empty home breaks existing one-person containers

D10 (L237) gives each job an empty home for the worker user. Nothing limits it to a shared instance, and D10 is headed "In the container". A one-person container is also a worker-user run, so the empty home applies to it. Today that home is the worker's volume. `docs/container.md:103` says the model sign-in lives at `/home/worker/.claude/.credentials.json`, and line 131 says it is used when `CLAUDE_CODE_OAUTH_TOKEN` is unset. Line 133 says a Squadron profile other than the built-in `sdk` must be at `/home/worker/.config/squadron/providers.toml`. The worker reads both through `HOME`: `build_isolated_env.py:61-62` sets `HOME` to the worker's home, and `worker/child.py:54-62` resolves the profile by name. An empty per-job `HOME` hides both, so an existing one-person container stops working whenever its sign-in is in the volume.

This contradicts L21 ("keeps working exactly as it does") and the success criterion at L380. The migration section (L358) says no existing state needs a change, and it never mentions the volume. Development step 2 (L521) adds the per-job directory before any shared code exists, so the break lands at step 2.

Fix: say the per-job home applies only to a shared instance, or move the one-person sign-in into a path the job keeps. For shared profiles, name the built-in profile as the only option, or say where a custom profile comes from if it is outside the job home. Add the volume sign-in to the migration section.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Removing the kill-all cleanup leaves the next job exposed to a killed job's processes

L272 says this slice ends the rule that ending a job ends every process of the worker user, because it "would stop a neighbour's job". Under L102 jobs run one at a time, so in 110 there is no neighbour. The code runs `end_worker_processes` first when a worktree opens (`workspace/workspace.py:151-154`) and first in `end_run` (`workspace/end_run.py:43-48`). Its comment says a process a killed run left must not write while the next run sets up. Once that rule is gone, a worker process left by a killed job keeps writing into the worktree and home the next job reuses. L117 removes files only. The rule is pinned by `tests/test_end_worker_processes.py:156-193` and `tests/container/test_worker_leftovers.py:53`.

Fix: keep the per-job process end in 110, and move its removal to 111.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The "existing tests unchanged" proof fails at the steps that move paths and `HOME`

L360 says no expected output, decision or host call in existing tests changes. L511 and L518 say the existing tests must expect the same results after each step. Several expectations do change. `tests/test_isolated_env.py:86-89` asserts the worker environment's `HOME` is `/home/worker`, which the per-job home replaces. `tests/support/round_setup.py:22` and `:30` build the `isolation-gh` and `index` paths that L117 and L269 move. The kill tests in the finding above change under D13. L360 also says the isolated-environment tests "name the paths that move", which contradicts its first sentence.

Fix: list the test expectations that change at steps 2 and 6, and state that the one-person proof is the unchanged tests other than those.

Reviewer: haiku-xhigh, run 2

### [CONCERN] `end` can mark ready or merge an `off` pull request

L253 says `end` works on the server as the app and gives `respond`'s refusal for `off`, but says nothing about `end` on `off`. Criterion L383 says `off` does nothing. `end` has no mode check. `check_loop_ended` needs only a round record (`end/check_loop_ended.py:39-42`), and `_pass` records ready, or merges where a method is set (`end/end_pull_request.py:137-141`). So a pull request that finished rounds and was later set to `off` is marked ready, or merged where a method is set. The list refusal is tested (L483); the `off` refusal is not. The crashed-round close the architecture requires (arch L58) also does not run under `off` (L484). That is a departure, and it should be named.

Fix: `end` refuses `off` as `respond` does, with a test line. Name the `off` departure from the architecture's crash rule.

Reviewer: haiku-xhigh, run 2

### [CONCERN] A pull request moving between instances can be run by both

L178 skips a pull request only once the owner has written a round record on it. The one-person instance counts only its operator's records (L168; `round_record/find.py:20` matches by login). A started record the app writes is invisible to it, so its "refuse when a round is marked started" (`round/check_round_can_start.py:57-62`) does not stop it. The move (L361) makes stopping the old instance a manual step. The architecture relies on a started record to stop a second run (arch L113). Either instance can run a round the other is running, so both reply and may push.

Fix: the one-person instance refuses a pull request with any started round record, whatever its writer. For one person that is unchanged, because the writer is the operator. Make the stop a checked precondition, or name the collision as unhandled.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The "unchanged" lines are shown in the shared format

L246 says the lines of an instance for one person do not change. The block after it shows `run (fix, for {login}): ...`, `list (for {login}): ...` and `no round (for {login}): {reason}`. Today's one-person labels are `run:`, `no round:` and `end:` (`watch/line_labels.py:8-16`; `tests/test_watcher.py:81` asserts `no round: no review is due`, and `:94` asserts `run: round 1 will be closed as crashed`). The block is the shared form, but the sentence presents it as the unchanged form, so a reader cannot tell what one person's output is. L252's repository line also needs a memory key, since `watch/watcher.py:62` keys `_printed` by pull request URL.

Fix: show both forms literally, and name the key for the repository line.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The component table omits worker-user modules that D10 changes

The component table never names modules D10 changes. `worker_user/resolve.py:29-35` returns `None` for a non-root user with the variable unset, so a shared instance started that way gets no refusal, although L235 requires one. The key file must join the hidden list built in `cli.py:232-244` and checked by `worker_user/check_isolation.py:33-55`. `worker_user/end_processes.py` is the module D13 changes. Also missing: `host/port/operator.py` (Operator goes away, L359), and the new reads' methods on `GitHubHost` (`host/github.py`), which L82 does not name.

Fix: add these rows, and say where the refusal lives (`instance.py` or the caller of `resolve_worker_user`).

Reviewer: haiku-xhigh, run 2

### [CONCERN] "Anything that would silently do nothing is an error" does not say which keys

L141 is the only rule for settings that do nothing, and the one tested case is L457 (`merge = true` without `merge_method`). By L141's wording, several other cases look silent. `checks` and `round_limit` are present where no `respond` is `fix`, though L140 requires them only when one is. `merge_method` is set but no `merge = true` exists, so with L139 nothing merges. `instructions` sit under a person whose `respond` is `off`. The API example (L315-337) is valid only because one person sets `fix`. A team running `check-settings` gets no defined answer for these.

Fix: list which keys are errors when unused, with a test line for each.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The Test Cases omit three normal-use behaviours the design decides

(a) A new review on a pull request in `list` edits the one comment and adds no second. L209 and L213 decide this, but the list tests (L476-485) do not cover it. Walkthrough step 5 (L434) checks it live, and that step is blocked on credentials. (b) Switching from `list` to `fix` makes every unanswered review on every open pull request due, capped by the daily limit (L204). Fix-to-list and fix-to-off are tested (L482-484), but list-to-fix is not. (c) A start more than 24 hours old stops counting (L228). The limit tests (L493-497) have no rollover case and no restart case, though L389 requires the limit to hold "after a restart".

Fix: add one line for each, with its expected result.

Reviewer: haiku-xhigh, run 2

### [CONCERN] A failed job-home removal leaves the next job's home unclean, and no rule covers it

L117 says the job directory is removed before and after each job. L104 gives the rule for failed reads and writes, and L230 and L236 cover the starts file and the key. Removal is not covered. D10 (L237) promises that one pull request's files cannot change the next job. The existing end steps keep the marker and report the failure (`workspace/end_run.py:45-60`). The design has nothing equivalent: if removal fails before a job, the next job can start in a home the previous job wrote.

Fix: say that a failed removal stops the job before it starts, is logged, and is retried on the next poll.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Proportionality: D13 and D12 restate later or reference material, and edge-case prose repeats Test Cases

The D13 table (L267-276) describes slice 111's needs in six rows. Four of them are intentions for later work: another organization, different rules per team, tokens apart, and the model credential. It restates the plan's wording for 111, and two of its claims are false (see the `jobs/` finding). Keep the per-job layout, the two-repository test (L280) and what 111 must change (L278). D12's first bullet (L259) restates the reference's recommendation; cut it to the decision and a pointer. Edge-case prose duplicates Test Cases: L97 (missing and invalid files; L462), L212-214 (due, first write, length; L476-485), L220 (4,000 characters; L464), L228-230 (unreadable starts file; L494), and L141 (L456-457). Cut each to its decision. L203 can be one sentence.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The slice 109 contract this design relies on does not match slice 109's design

L367 says slice 109's design "was edited with this one", and that in a shared instance the service's file holds the daily limit. Slice 109's overview says that (109 L21), but its API block (109 L278-285) and its D4 (109 L167, "`review.daily_limit` is required") still put `authors` and `daily_limit` in a `[repositories]` table. A shared instance has no such table (110 D1, L125). Two more mismatches. Slice 109 L78 says 109 adds the read `list_open_in_repository`, while L82 and L367 say 110 provides the listing without naming it, so the read has two owners. And 109 D8 adds `issues: read` (109 L232), which the permission table (L185-188) has no column for.

Fix: align 109's API block and D4 with 110 D1 and the plan (`100-slices.review-loop.md:25`), give the read one owner and name it, and add the column.

Reviewer: haiku-xhigh, run 2

### [NOTE] Count the dry run as the design already does, and say so

`respond --dry-run` runs the worker (`round/run_round.py:122-123`, `156-171`), and `cli.py:113-124` accepts the flag. Line 229 says a typed `respond` is counted and not refused, which covers a dry run. State that explicitly, including for a dry run of a `list` pull request.

Reviewer: haiku-xhigh, run 1

### [NOTE] The day's limit is described as a service-wide setting, but the contract puts it per repository

Line 127 says `[shared]` holds "the day's limit". D9 and the contract put `daily_jobs` per repository under `[shared.repositories]` (lines 227, 312). Say the key is per repository.

Reviewer: haiku-xhigh, run 1

### [NOTE] `own_review` has two types under one name, and the reviewers list may be empty

`RepositoryConfig.own_review` is a command (`config/repository_config.py:36`). The team's file sets `own_review = true` (line 322), and the service's `[shared] own_review` is a command (line 304). The mapping from the boolean to the service command is not stated. Line 140 says `reviewers` is "always required", and the architecture says the list may be empty (`project-documents/user/architecture/100-arch.review-loop.md:34`). Say whether `reviewers = []` is valid.

Reviewer: haiku-xhigh, run 1

### [NOTE] The startup calls the design relies on are not named

The installation lookup and the token request are not named as endpoints. Nor is the call that reads the app's `{id}` for the commit address (line 197), or whether the JWT's `iss` is the client id or the app id (line 126). Name them, since the recorded responses need them.

Reviewer: haiku-xhigh, run 1

### [NOTE] Skipped pull requests print nothing, against the stated purpose of the watcher's lines

Off, fork and unnamed-bot pull requests are skipped with no line (lines 98 and 471). `end` and `findings` on an `off` pull request are not addressed. Line 253 says the lines let an administrator "tell why a pull request was or was not handled". Print one line per skip, as line 252 does for a missing file, or narrow the promise.

Reviewer: haiku-xhigh, run 1

### [NOTE] The watcher-line example reads as the one-person format

The block follows "The lines of an instance for one person do not change", but it shows `(fix, for {login})`, which is the shared format. Label the block as shared.

Reviewer: haiku-xhigh, run 1

### [NOTE] The prober does not yet hide the key file

Line 236 says the startup check "also covers the key file". `cli.py:243` hides only the configuration file, the home and the `gh` directories. Name the private key path in the hidden list.

Reviewer: haiku-xhigh, run 1

### [NOTE] Credential handling has no test line, and renewal failure is not covered

Technical Requirement line 395 says "A test checks each" (no key, token or credential in a command line, log, error or comment). No Test Cases line covers it. Line 489 covers a successful renewal before a push but not a renewal that fails mid-round.

Reviewer: haiku-xhigh, run 1

### [NOTE] The `urllib` path may be heavier than it needs to be

The design rejects `gh` because it takes headers only as arguments. It does not consider passing the JWT in `GH_TOKEN` for `gh api`, which would keep it off argv. If that works, the hand-written `urllib` path, its error mapping and the timeout gap above could go. State why it does not work, or use it.

Reviewer: haiku-xhigh, run 1

### [NOTE] Git's credential helper has two mechanisms, and one already exists

Line 193 sets `gh` as the credential helper through `GIT_CONFIG_COUNT`. `workspace/build_git_args.py:25-31` already sets `gh` as the only helper for `clone`, `fetch` and `push` on the command line. Say which mechanism remains, and that `push` must also turn off the global configuration (`workspace/worktree.py:144`).

Reviewer: haiku-xhigh, run 1

### [NOTE] Dated GitHub claims cannot be reproduced from this repository

Lines 177, 190, 191, 196, 200-203 and 202 rest on checks "on 20261229": the app's author type, the `HEAD:` expression with an installation token, `viewerPermission` being null, the permission table, and the rate-point cost. None is in the repository, and this review cannot reproduce them. Keep the check commands in the walkthrough or in a fixture, so they can be rerun.

Reviewer: haiku-xhigh, run 1

### [NOTE] A `list` comment is left behind when a pull request moves to `fix`

Nothing says what happens to the list comment when `list` changes to `fix`. It keeps listing the findings of its review, and nothing updates it while the round fixes them. Say whether the round record replaces it or it stays, and say so in the record.

Reviewer: haiku-xhigh, run 1

### [NOTE] The walkthrough says the agent runs every step, then blocks steps 4 to 8, and it relies on an undefined workflow

Line 410 says "The agent runs every step", then says steps 4 to 8 are blocked on credentials, which the rules allow. Line 432 relies on the scratch repository's `review.yml`, which the design does not define. Name the slice that defines it.

Reviewer: haiku-xhigh, run 1

### [PASS] Several existing-code claims hold

Checked and as stated: `pyjwt` and `cryptography` are in `uv.lock` (line 61). `Operator` is built in 13 test files (line 360). `end_worker_processes` ends every process of the worker user (line 272; `worker_user/end_processes.py:24-52`). `request_review` already treats an unrecorded request as a failure (line 260; `host/github.py:226-246`). `docs/container.md` has section 4 covering `--env-file` and section 8 "Adding a toolchain" (line 241-242). The Dockerfile has the `test` target the walkthrough builds (line 428).

Reviewer: haiku-xhigh, run 1

### [NOTE] The rate estimate is per repository and leaves out writes

"Ten open pull requests at 60 seconds cost about 1,900 an hour" is one repository's figure. With several repositories the listing and reads multiply (L94), and comment writes are not counted. Say the figure is per repository, and that `poll_seconds` is the control.

Reviewer: haiku-xhigh, run 2

### [NOTE] Several GitHub results are dated and cannot be checked from here

L177, L186, L190-191, L195-196 and L202-203 rest on results "checked on 20261229" against GitHub. I could not reproduce them here. Walkthrough step 9 (L442) covers only some. The design should not rely on them until they are rechecked.

Reviewer: haiku-xhigh, run 2

### [NOTE] A settings change while the watcher runs is tested only for `[app]`

L130 says `[shared.models]` is also read at startup, and a change fails the poll. The test (L452) covers only `[app]`. `model_env` is an error at startup (L450), but `[shared]` is re-read every poll (L130), so a change to `model_env` while running has no stated effect. Add a test line for `[shared.models]`, and say what a `model_env` change does.

Reviewer: haiku-xhigh, run 2

### [NOTE] A deleted account's pull request has no settings rule

`PullRequest.author_login` is `None` for a deleted account (`host/port/pull_request.py:20`), and the existing code handles that case (`round/check_round_can_start.py:86`). `resolve_settings` takes "the author" (L147) and the design does not say what a missing author gets. Say whether it is `off`.

Reviewer: haiku-xhigh, run 2

### [NOTE] `own_review` means two different things in two files

The team file's `own_review = true` (L322) is a boolean. `RepositoryConfig.own_review` is a command list (`config/repository_config.py:36`), and the service's `[shared] own_review` is a command (L304). Say how `FixSettings` builds the command, and what a list in the team file does, with a test line.

Reviewer: haiku-xhigh, run 2

### [NOTE] A failed first write of the list comment still uses a daily start

The start is counted before the worktree (L102), and the first write of the comment comes after that. A first write that fails (L478) makes no model call, but the start is already counted. During a GitHub write outage each poll can use one of the day's `daily_jobs`. Either count after the first write, or say that a failed write uses a start.

Reviewer: haiku-xhigh, run 2

### [NOTE] Step 4 closes crashed rounds before the run lock is taken

Step 4 reads a pull request and closes a crashed round. The lock comes at step 5 (L102). `run_round` takes the lock before its first read and does the close inside it (`round/run_round.py:74-95`). A hand-run `respond` on the same pull request while the watcher reads could write the same record. The architecture accepts that race for reads (arch L113); this design adds a write outside the lock.

Reviewer: haiku-xhigh, run 2

### [NOTE] The commit identity's id read has no call, transport or failure rule

"the id read once at startup" names no call, transport or failure outcome. The architecture says host calls go through `gh`, except the app's token (arch L35, L89). Say which call and transport it uses, and that a failure refuses to start.

Reviewer: haiku-xhigh, run 2

### [NOTE] The example team file sets a round limit and a Copilot request that D12 says do not work together

The example sets `round_limit = 2` and `request_review_from = "@copilot"` (L318-323). D12 (L260) says a second round gets no review unless the repository's Copilot rule is on. Say so in the example, or set `round_limit = 1`.

Reviewer: haiku-xhigh, run 2

### [NOTE] The walkthrough's settings-file steps use keys in the wrong places, and step 3 gives no command

Step 4 writes `respond = "list"` among the team file's top-level keys. D2 (L136-137) puts `respond` only in `[defaults]` and in a person's table, and an unknown key is an error (L141). Step 3 (L426-430) says a shared configuration with an empty worker user is refused, but gives no command; `docs/container.md:216` has the one-person form.

Reviewer: haiku-xhigh, run 2

### [NOTE] The architecture's host-port read list does not name the new reads

The architecture's host-port read list (arch L36) does not name the three new reads or the author's type. L402 requires an architecture edit, so name them there too.

Reviewer: haiku-xhigh, run 2

### [PASS] The named interfaces exist, and `cli.py` builds the host in five places

`HostPort`, `GitHubHost` (`host/github.py:83`), `Workspace` (`workspace/workspace.py:50`), `Worktree` (`workspace/worktree.py:35`), `ProcessWorker` (`worker/process_worker.py:27`), `Watcher`, `run_round` (`round/run_round.py:45`), `end_pull_request` (`end/end_pull_request.py:62`), `collect_measure` (`measure.py:116`) and `RepositoryConfig` all exist. `cli.py` constructs `GitHubHost` at lines 105, 130, 169, 183 and 210, as L78 says.

Reviewer: haiku-xhigh, run 2

### [PASS] ListSettings avoids the required fields of RepositoryConfig

`RepositoryConfig` requires `round_limit`, `checks`, `command_timeout_seconds`, `crashed_round_age_seconds` and `worker` (`config/repository_config.py:30-34`), so a list-only team file cannot build one. D3's three types avoid that, and the one-person source matches `lookup_repository` (`config/load.py:49-62`).

Reviewer: haiku-xhigh, run 2

### [PASS] The prerequisites, the plan status and the lock file hold

Slices 103, 104, 105 and 108 are complete in the plan (`100-slices.review-loop.md:21-24`). `pyjwt` and `cryptography` are in `uv.lock` (lines 795 and 212) and are not yet direct dependencies in `pyproject.toml`. Slice 112 is in the plan's future work (line 51), so L51 is accurate.

Reviewer: haiku-xhigh, run 2

### [PASS] The request-review refusal exists as D13 says

`GitHubHost.request_review` raises `HostWriteError` when GitHub records no new review request after `gh` exits 0 (`host/github.py:237-245`).

Reviewer: haiku-xhigh, run 2

### [PASS] Commands in the worktree go through one path

Commands in the worktree and the worker call `Worktree.run` (`round/run_command.py:42`, `worker/process_worker.py:40`), as L271 says.

Reviewer: haiku-xhigh, run 2

### [PASS] The build order runs the worker boundary before the shared pass

Step 6 (container refusal, job home, `model_env`) comes before step 7 (the shared pass), which fixes the ordering problem the earlier review found. The FAIL above concerns step 2 of the same plan, not this order.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 44785 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 157
- Tokens — prompt / cached / cache write / completion / reasoning: 12197124 / 11574013 / 622979 / 418351 / not computed
- Duration: 1752.7 s
- Cost: $1.89
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
