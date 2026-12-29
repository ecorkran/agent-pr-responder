---
docType: review
layer: project
reviewType: slice
slice: start-squadron-reviews
targetKind: slice
rulesSource: project
projectRules: []
project: review-agent
verdict: FAIL
verdictSource: derived
sourceDocument: project-documents/user/slices/109-slice.start-squadron-reviews.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261229
dateUpdated: 20261229
reviewedSha: 42602753dde4d0d0bab2a5d2b647416e6e904bba
reviewedBlob: 17485bbe6ee591ab8454d472330e57c7b6ac196d
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/slices/109-slice.start-squadron-reviews.md"
    chars: 27113
    sha256: 844b3ae6473189be19f9a42daf57e68baaa1cfa56d76c4037665cfe16b2f7ca0
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 17127
    sha256: c8bc238123ad475318d2bcf27643e7c2b06e0595730b8a750bd2a3492f52c82c
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "src/agent_review/config/config.py"
  - "src/agent_review/config/repository_config.py"
  - "src/agent_review/config/load.py"
  - "src/agent_review/config/watch_config.py"
  - "src/agent_review/config/worker_config.py"
  - "src/agent_review/watch/watcher.py"
  - "src/agent_review/watch/decide_watch.py"
  - "src/agent_review/watch/line_labels.py"
  - "src/agent_review/watch/watch_loop.py"
  - "src/agent_review/watch/poll_result.py"
  - "src/agent_review/review_state.py"
  - "src/agent_review/round_context.py"
  - "src/agent_review/squadron_marker.py"
  - "src/agent_review/round/answered_review.py"
  - "src/agent_review/round/check_unattended_round.py"
  - "src/agent_review/end/decide_end.py"
  - "src/agent_review/findings/select.py"
  - "src/agent_review/round/run_round.py"
  - "src/agent_review/round/check_round_can_start.py"
  - "src/agent_review/end/end_pull_request.py"
  - "src/agent_review/host/port/host_port.py"
  - "src/agent_review/host/github.py"
  - "src/agent_review/host/gh_calls.py"
  - "src/agent_review/host/github_queries.py"
  - "src/agent_review/host/github_open_pull_requests.py"
  - "src/agent_review/host/github_authored_pull_requests.py"
  - "src/agent_review/host/github_mapping.py"
  - "src/agent_review/host/port/pull_request_comment.py"
  - "src/agent_review/host/port/submitted_review.py"
  - "src/agent_review/host/port/review_thread.py"
  - "src/agent_review/workspace/workspace.py"
  - "src/agent_review/workspace/refresh_clone.py"
  - "src/agent_review/workspace/give_tree.py"
  - "src/agent_review/workspace/run_lock.py"
  - "src/agent_review/workspace/state_dir.py"
  - "src/agent_review/workspace/build_isolated_env.py"
  - "src/agent_review/workspace/repository_env.py"
  - "src/agent_review/workspace/workspace_paths.py"
  - "src/agent_review/workspace/end_run.py"
  - "src/agent_review/process/gh_environment.py"
  - "src/agent_review/worker_user/resolve.py"
  - "src/agent_review/worker_user/check_isolation.py"
  - "src/agent_review/worker_user/constants.py"
  - "src/agent_review/worker_user/end_processes.py"
  - "src/agent_review/process/os_user.py"
  - "src/agent_review/cli.py"
  - "tests/test_worker_imports.py"
  - ".venv/lib/python3.12/site-packages/squadron_ai-0.26.10.dist-info/entry_points.txt"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_markers.py"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_post.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_comment.py"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_inline.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_unthreaded.py"
  - ".venv/lib/python3.12/site-packages/squadron/codehost/github_config.py"
  - ".venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py"
  - ".venv/lib/python3.12/site-packages/squadron/core/process_runner.py"
  - "src/agent_review/measure.py"
  - "src/agent_review/round_record/round.py"
  - "src/agent_review/round_record/outcome.py"
  - "src/agent_review/logins.py"
  - "src/agent_review/end/check_loop_ended.py"
  - "src/agent_review/round/review_request.py"
  - "tests/test_isolated_env.py"
  - "tests/test_dockerfile_pins.py"
  - "Dockerfile"
  - "project-documents/user/slices/108-slice.answer-squadron-reviews.md"
  - "project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "src/agent_review/round/short_runs.py"
  - "src/agent_review/round/record_writer.py"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_judge.py"
  - "src/agent_review/host/github_responses/author.py"
  - "src/agent_review/host/github_responses/comment_node.py"
  - "src/agent_review/host/port/listed_pull_request.py"
  - ".venv/lib/python3.12/site-packages/squadron/data/templates/code.yaml"
  - "src/agent_review/workspace/build_git_args.py"
  - "uv.lock"
  - "pyproject.toml"
  - "src/agent_review/host/port/operator.py"
  - "src/agent_review/host/github_responses/review_node.py"
  - "src/agent_review/process/command_runner.py"
  - "src/agent_review/process/subprocess_runner.py"
  - "src/agent_review/process/__init__.py"
  - "src/agent_review/process/runner_errors.py"
  - "src/agent_review/workspace/run_git.py"
  - "src/agent_review/workspace/constants.py"
  - "src/agent_review/errors.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_threads.py"
  - "src/agent_review/round/hand_off.py"
  - "src/agent_review/worker/process_worker.py"
  - "tests/container/test_run_as.py"
  - "src/agent_review/worker/prompt.py"
  - "src/agent_review/host/__init__.py"
  - "src/agent_review/config/__init__.py"
  - "src/agent_review/host/port/__init__.py"
searches:
  - "list_files **/review-agent/**/pyproject.toml in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/slices/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/architecture/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/pyproject.toml in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/{squadron_marker,answered_review,decide_end,watcher,github_queries,review_state}.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review-agent/** in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/agent_review/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {pyproject.toml,uv.lock,docs/**/*.md,tests/**/*.py} in /Users/manta/source/repos/manta/agent-kit/src/agent_review/.."
  - "grep check_isolation|hidden|worker_user|respond|def |add_parser|add_argument\\(\\s*\"--dry-run\" in /Users/manta/source/repos/manta/agent-kit/src/agent_review/cli.py"
  - "list_files **/{container.md,first-day-ghe.md,work-config.example.toml,Dockerfile,PR-MARKERS.md,010-reference.agent-system.md} in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep squadron|import in /Users/manta/source/repos/manta/agent-kit/tests/test_imports.py"
  - "grep squadron-ai|pyjwt|cryptography in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/squadron_ai-*.dist-info/METADATA in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages"
  - "list_files **/PR-MARKERS.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep no-save|--cwd|judge-model|--inline|--post|squadron-finding|squadron-summary|squadron-reviewed|reviewed|/user|viewer|GH_TOKEN|ghe\\.com|hosts\\.yml in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep squadron-ai|pyjwt in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep squadron-finding|judge-model|no-save|--cwd in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost"
  - "grep squadron-|judge|verdict|reviewed in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep --post|--inline|review_pr|review pr|def review in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "list_files * in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep squadron in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron_ai-0.26.10.dist-info/RECORD"
  - "list_files **/cli/*.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep no-save in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli"
  - "grep squadron-finding|squadron-summary|reviewed in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost"
  - "grep review|--post|--inline|--judge|--cwd|--dry-run in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/app.py"
  - "grep add_typer|typer.Typer\\(|name=\\\"review\\\"|review in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli"
  - "list_files **/review_pr.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands"
  - "list_files **/{pr_markers,review_pr_post,postable_review}.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep class Verdict|PASS|UNKNOWN|FAIL|NEEDS|blocks in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/models.py"
  - "grep unthreaded|blocks=|blocks\\b.*false|Could not place|could not place in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep base|fetch|refs/heads|remote in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/refs.py"
  - "grep RepositoryConfig|extra|unknown|fix|merge_method|repositories in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep CLAUDE_CODE_OAUTH_TOKEN|setup-token|worker|/root|HOME|first-day|ghe in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep watch|respond|authors|review|\\[apps|private_key|GH_TOKEN in /Users/manta/source/repos/manta/agent-kit/docs/work-config.example.toml"
  - "grep ^#{2,3} (D\\d+|Decisions|Technical Decisions)|^### D\\d+|^- \\*\\*D\\d|^## Technical Decisions in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices"
  - "list_files **/*{template,templates,tools}*.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review"
  - "list_files **/*.md in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/templates"
  - "list_files **/*code*.{md,toml,yaml,yml,txt} in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep credential|GIT_CONFIG_COUNT|auth git-credential in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep build_git_args|GH_CREDENTIAL_HELPER|def run_git in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "list_files **/*.py in ."
  - "list_files **/*.md in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "list_files **/*.toml in ."
  - "list_files src/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files docs/**/* in ."
  - "grep GIT_CONFIG_COUNT|GIT_CONFIG_KEY|credential in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep ^name = \"(pyjwt|cryptography)\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "list_files .venv/bin/sq* in /Users/manta/source/repos/manta/agent-kit"
  - "grep --judge-model|--no-save|--inline|--cwd|--post\\b|--judge\\b|squadron-summary|squadron-finding in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep squadron in /Users/manta/source/repos/manta/agent-kit/tests/test_imports.py"
  - "grep judge in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep squadron in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep name = \"squadron-ai\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "list_files * in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep name = \"mcp\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep \"pyjwt\"|\"cryptography\"|\\{ name = \"pyjwt\"|\\{ name = \"cryptography\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "list_files **/*review*.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "list_files **/cli*.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep judge_model in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/benchmark/diff_judge.py"
  - "grep /user|\\\"/user\\\"|get_login|login in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/github_reviews.py"
  - "list_files **/PR-MARKERS.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep /user\\b|\\\"user\\\"|viewer|ghe\\.com|hosts\\.yml|GH_TOKEN in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost"
  - "list_files **/review_pr_post.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands"
  - "grep gh api|api/user|get_user|\\bblocks\\b|unthreaded in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review"
  - "grep MARKER_PREFIX|api/user|\\\"/user\\\"|'/user'|gh api user in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "list_files **/pr_comment*.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep MARKER_PREFIX in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_markers.py"
  - "grep def identify_operator|api.*user|ghe\\.com|hosts\\.yml|GH_TOKEN|OperatorUnidentified in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost"
  - "grep blocks|class Verdict|UNKNOWN in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/models.py"
  - "grep def key|return f\"\\{self\\.host\\}|#\\{self\\.number\\}|class PullRequestRecord in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/models.py"
  - "grep answered_review\\(|decide_end\\(|select_findings\\(|check_loop_ended\\(|decide_watch\\(|end_pull_request\\(|RepositoryConfig\\(|lookup_repository\\(|LineLabel|_printed|\\.repositories\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\.repositories\\b|lookup_repository|RepositoryConfig|repository_key\\(|require_watch|context\\.repository\\b|\\.repository\\.(reviewers|round_limit|checks|worker|merge_by|merge_method|setup|own_review|request_review|command_timeout_seconds|crashed_round_age_seconds) in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep CLAUDE_CODE_OAUTH_TOKEN|setup-token|worker user|second user|first-day|apps|private_key|GitHub App|app in /Users/manta/source/repos/manta/agent-kit/docs"
  - "list_files Dockerfile* in /Users/manta/source/repos/manta/agent-kit"
  - "grep sys\\.executable|VIRTUAL_ENV|UV_PROJECT_ENVIRONMENT|/opt/|venv in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep ^FROM|AS |^ENTRYPOINT|^CMD|^USER|useradd|worker|squadron|pyjwt|test in /Users/manta/source/repos/manta/agent-kit/Dockerfile"
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost"
  - "grep identify_operator|/user|viewer|ghe|hosts|GH_TOKEN|api in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py"
  - "grep trusted|from_squadron|\\.trusted in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep 109|start-squadron|squadron reviews|App|app|container|Relative|effort in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep repositories\\.\\\"|repositories\\[|RepositoryConfig|\\.checks|unknown|extra|must be|one of in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep repositories\\.|RepositoryConfig|lookup_repository|\\.repository\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/fixtures/github/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep createdAt in /Users/manta/source/repos/manta/agent-kit/tests"
turns: 243
promptTokens: 15658808
cachedTokens: 14892261
cacheWriteTokens: 766369
completionTokens: 433414
durationSeconds: 1811.9
costUsd: 2.312393
squadronVersion: 0.26.11
findings:
  - id: F001
    severity: fail
    category: correctness
    summary: "Review-only sections crash the watcher's round and end passes"
    location: "src/agent_review/watch/watcher.py:79-86"
  - id: F002
    severity: concern
    category: correctness
    summary: "The container environment for `sq` conflicts with the slice 105 invariants, and D6 misdescribes the existing credential helper"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:166"
  - id: F003
    severity: concern
    category: architecture
    summary: "The app-token design departs from the architecture's worker rules"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:187-210"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F004
    severity: concern
    category: correctness
    summary: "The attempts file's loss is said to cost \"at most a repeated review\""
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:97"
  - id: F005
    severity: concern
    category: correctness
    summary: "The throwaway clone and the per-run home have no path, cleanup or kill handling"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:163"
  - id: F006
    severity: concern
    category: correctness
    summary: "The base branch is never refreshed, and Squadron reads the project rules from the checkout's working tree"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:163"
  - id: F007
    severity: concern
    category: correctness
    summary: "An app-only instance cannot run without a signed-in person"
    location: "src/agent_review/watch/watcher.py:79"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F008
    severity: concern
    category: type-contract-debt
    summary: "The summary cannot be the answered review as designed: no type, no read path, and no precedence"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:152"
  - id: F009
    severity: concern
    category: security
    summary: "The summary is identified by \"contains\", where Squadron writes its marker as the first line"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:149"
  - id: F010
    severity: concern
    category: correctness
    summary: "The hand-off rule and the end rule disagree on `blocks: false`"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:151"
  - id: F011
    severity: concern
    category: type-contract-debt
    summary: "The fixing-key set is undefined, and `RoundContext` and `reviewers` are not addressed"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:105"
  - id: F012
    severity: concern
    category: correctness
    summary: "The app's login form is unspecified, and a mismatch makes every app review invisible"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:174"
  - id: F013
    severity: concern
    category: correctness
    summary: "The key file's path is needed before the configuration is loaded"
    location: "src/agent_review/cli.py:232-245"
  - id: F014
    severity: concern
    category: error-handling
    summary: "The `urllib` calls have no timeout and no error mapping"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:193"
  - id: F015
    severity: concern
    category: documentation
    summary: "The effort claim misquotes the plan"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:411"
  - id: F016
    severity: fail
    category: correctness
    summary: "A review-only section does not load when the file sets a top-level `merge_method`"
    location: "src/agent_review/config/config.py:35-50"
  - id: F017
    severity: concern
    category: correctness
    summary: "The `sq` environment on a plain machine is unspecified, and the existing builder would cut off the sign-in"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:208"
  - id: F018
    severity: concern
    category: correctness
    summary: "The attempt is written before the run lock is taken, so a refused lock counts as a failure"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:87"
  - id: F019
    severity: concern
    category: error-handling
    summary: "A torn write of the attempts file blocks every review until a person repairs it"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:144"
  - id: F020
    severity: concern
    category: correctness
    summary: "Squadron's unthreaded block also lists findings that already have a thread"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:151-155"
  - id: F021
    severity: concern
    category: correctness
    summary: "The end rule does not guard the head that is merged after the round limit"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:156"
  - id: F022
    severity: concern
    category: correctness
    summary: "`report` reads `merge_method` on every configured section, which a review-only section lacks"
    location: "src/agent_review/measure.py:128-164"
  - id: F023
    severity: concern
    category: security
    summary: "The app's permission set may not cover Squadron's summary edits"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:190"
  - id: F024
    severity: concern
    category: performance
    summary: "The \"5,000 calls an hour\" claim does not hold for a busy repository under `everyone`"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:136"
  - id: F025
    severity: concern
    category: process
    summary: "Walkthrough steps that a person is asked to do by hand, which the agent can run"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:322"
  - id: F026
    severity: concern
    category: dependency
    summary: "The clone approach was checked on Squadron 0.26.11, which the slice does not pin"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:168"
  - id: F027
    severity: concern
    category: correctness
    summary: "Squadron's profile and templates are read from the worker's home, which the empty home hides"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:206"
  - id: F028
    severity: concern
    category: scope
    summary: "Proportionality: cuts that keep every PM ask"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:141"
  - id: F029
    severity: fail
    category: consistency
    summary: "Data Flow lets rounds fix other people's pull requests"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:89"
  - id: F030
    severity: concern
    category: integration
    summary: "The Component table omits the modules, port types and existing tests that the type and signature changes reach"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:68-77"
  - id: F031
    severity: concern
    category: accuracy
    summary: "The app-token code makes three key-signed calls, not two, and `GET /app` breaks the architecture's one exception"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:193"
  - id: F032
    severity: concern
    category: error-handling
    summary: "An unthreaded block that says `omitted=N` hides findings the reader can't see"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:156"
  - id: F033
    severity: concern
    category: integration
    summary: "The end rule's new row needs a summary the design doesn't pass in, and doesn't say which head's"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:156"
  - id: F034
    severity: concern
    category: architecture-alignment
    summary: "The summary hand-off departs from the architecture's Data Flow, step 4"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:153-155"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F035
    severity: concern
    category: integration
    summary: "With `post_as = \"app\"`, the worker never sees the app's findings"
    location: "src/agent_review/findings/select.py:70"
  - id: F036
    severity: concern
    category: architecture-alignment
    summary: "The review pass has no command, against the architecture's rule that every loop action is a command"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:83"
  - id: F037
    severity: concern
    category: proportionality
    summary: "Proportionality: several parts can be cut or made lighter"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:76"
  - id: F038
    severity: concern
    category: consistency
    summary: "The slice's dependency list differs from its plan entry"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:6"
  - id: F039
    severity: note
    category: documentation
    summary: "Dependencies differ from the plan"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:6"
  - id: F040
    severity: note
    category: documentation
    summary: "Slice 108's settle time is not addressed"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:152"
  - id: F041
    severity: note
    category: correctness
    summary: "The watcher's printed-line memory is keyed by URL"
    location: "src/agent_review/watch/watcher.py:58"
  - id: F042
    severity: note
    category: correctness
    summary: "Dry run and the attempts file"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:140"
  - id: F043
    severity: note
    category: documentation
    summary: "Squadron's marker contract is not in the repo or the installed package"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:149-155"
  - id: F044
    severity: note
    category: documentation
    summary: "The listing: an existing port method, a bound, and deleted accounts"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:75"
  - id: F045
    severity: note
    category: error-handling
    summary: "Failure modes not stated for the re-read and for a moved head"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:87"
  - id: F046
    severity: note
    category: process
    summary: "Filing the Squadron issue is an outward action with no named owner"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:201"
  - id: F047
    severity: note
    category: documentation
    summary: "The architecture does not describe the review checkout"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:73"
  - id: F048
    severity: note
    category: documentation
    summary: "D11's \"last\" does not match the Development Approach"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:215"
  - id: F049
    severity: note
    category: error-handling
    summary: "Where the container refusal of `post_as = \"me\"` is raised"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:208"
  - id: F050
    severity: pass
    category: dependency
    summary: "Squadron 0.26.10 has every flag in the D6 command"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:161"
  - id: F051
    severity: pass
    category: dependency
    summary: "Squadron's operator lookup and host list match D9"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:198-200"
  - id: F052
    severity: pass
    category: security
    summary: "`GH_TOKEN` reaches Squadron's `gh` calls"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:192"
  - id: F053
    severity: pass
    category: correctness
    summary: "The clean path matches the loop-over rule"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:154"
  - id: F054
    severity: pass
    category: security
    summary: "The reviewer can only read, for the review template"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:391"
  - id: F055
    severity: pass
    category: dependency
    summary: "pyjwt and cryptography are already in the lock, through Squadron"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:56"
  - id: F056
    severity: note
    category: accuracy
    summary: "The D6 check was run on Squadron 0.26.11, but the pin is 0.26.10"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:168"
  - id: F057
    severity: note
    category: accuracy
    summary: "The app token's permissions may not cover the summary write"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:190"
  - id: F058
    severity: note
    category: sequencing
    summary: "A killed `--inline` run leaves threads without a summary; the retry does not duplicate them"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:140"
  - id: F059
    severity: note
    category: proportionality
    summary: "The unthreaded-reviewer count in D3 is not quantified"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:136"
  - id: F060
    severity: note
    category: operator-walkthrough
    summary: "The example configuration can't load as written"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:238"
  - id: F061
    severity: note
    category: scope
    summary: "Who files the Squadron issue is not stated"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:201"
  - id: F062
    severity: pass
    category: accuracy
    summary: "The Squadron, lock-file and container claims that hold"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:198"
---

# Review: slice — slice 109

**Verdict:** FAIL
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 45 findings | $1.2121 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 32 findings | $1.0932 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 53 → 38 findings | $0.0071 |

## Findings

### [FAIL] Review-only sections crash the watcher's round and end passes

The watcher lists the operator's open pull requests on every configured host (line 79) and attends each one whose repository is in `config.repositories` (line 82). Under D1 (design line 108), a review-only section is a `RepositorySection` with no `reviewers`. `_examine` reads `context.repository.reviewers` (watcher.py:174), which raises an AttributeError. `_attend` catches only `AgentReviewError` (line 114), so `watch` stops. If the implementer refuses in `read_round_context` instead, the refusal is logged at line 114 and every poll is marked failed. Either way walkthrough step 5 (design line 335) fails, and so does "With `fix = false`, no round runs in that repository" (line 285). The end pass has the same problem: `_end_or_idle` passes `context.repository` to `check_loop_ended` (watcher.py:147), which reads `round_limit` (end/check_loop_ended.py:24, 56). Development Approach step 1 (line 403) introduces `fix = false` before the review pass exists in step 4, so the crash is already present in step 1. Required: the round and end passes skip sections without `fix`, plus a test: a review-only repository's own pull request gets a review, no round, no end line, and no exception.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "With `fix = false`, the watcher still runs the round and end paths on operator pull requests" (src/agent_review/watch/watcher.py:82-84)

The design says rounds run only where fixing is on (line 89). The code runs `_attend` for every listed pull request in every configured repository (`watcher.py:82-84`, `109-113`). `_examine` reads the round record and calls `check_unattended_round` (`watch/decide_watch.py:43`). When no round is due, `_end_or_idle` calls `check_loop_ended(context.repository, …)` (`watcher.py:147-152`), which reads `round_limit` (`src/agent_review/end/check_loop_ended.py:56`). Step 5 of the walkthrough (line 335) expects the second `watch --once` to run no round. But the review posted by the first run is an unnamed review on an operator pull request, which `check_unattended_round` treats as due (`round/check_unattended_round.py:34-35`). Unless the watcher skips these paths, step 5 starts a round and then fails on the missing fixing config. Name where the skip happens and what the end rule does for such pull requests.

### [CONCERN] The container environment for `sq` conflicts with the slice 105 invariants, and D6 misdescribes the existing credential helper

D6 says git gets `gh` as its helper "through its environment (`GIT_CONFIG_COUNT` and its keys), as agent-review's own fetches do." They do not. `build_git_args` puts `credential.helper=!gh auth git-credential` on the command line for clone, fetch and push (src/agent_review/workspace/build_git_args.py:25–31). The worker environment blanks the helper (build_isolated_env.py:56) and pins the key set. `tests/test_isolated_env.py` asserts `GIT_CONFIG_COUNT == "3"` and the exact key set (lines 92–109), and that `GH_TOKEN` is absent (lines 111–112). D8 (line 192) and D10 (line 205) need `GH_TOKEN` and a working helper in `sq`'s environment, so those assertions change. The design should name the review environment, its keys and the test changes. It also needs `give_tree` for the throwaway clone and the new home, as the worktree gets (workspace.py:261), and a `safe.directory` entry for the clone, as the worktree gets (workspace.py:254–260). None of this is in the design.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The credential-helper claim is wrong, and "built from nothing" would drop what git and `gh` need" (src/agent_review/workspace/build_git_args.py:25-31)

Line 166 says git gets `gh` as its credential helper through `GIT_CONFIG_COUNT`, "as agent-review's own fetches do." They don't. `build_git_args` puts the helper on the command line (`-c credential.helper=!gh auth git-credential`), and the worker's environment blanks it (`src/agent_review/workspace/build_isolated_env.py:56`, which sets `credential.helper` to an empty value). Squadron's fetch of a private pull request's head needs the helper, so `sq`'s environment must set it, and it can't reuse the worker's environment. Line 205 says "an environment built from nothing." State which parent variables survive. `build_isolated_env.py:11-30` lists the candidates (PATH, HOME, proxies, `SSL_CERT_FILE`, LANG, TMPDIR). `gh` needs PATH, and corporate GHE hosts need the proxy and CA variables.

### [CONCERN] The app-token design departs from the architecture's worker rules

Arch line 24 says "the model runs in a process that holds no credential for the host" and "review-agent's own code performs every write to the code host." Arch line 37 says the Squadron worker has "no token variables ... no git credential helper." D8 and D10 (lines 192, 205–206) give `sq`, which runs the model and posts to the host with `--post`, a `GH_TOKEN` and a git helper. Arch line 50 accepts a comment-only app token for reviews but leaves lines 24 and 37 as they are. Line 303 says the architecture is edited with this design, but the design does not name the sentences that change. Bringing the design back in line would remove the review post, which is a scope change. Name lines 24 and 37 as amended, and say that the post is Squadron's.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The model process writes to the host, against Rule 1 and the "only part that uses Squadron" rule" (project-documents/user/slices/109-slice.start-squadron-reviews.md:390)

Rule 1 (`100-arch.review-loop.md:24`): "review-agent's own code performs every write to the code host. The model runs in a process that holds no credential for the host." Authority (line 47): the worker "cannot write to the host, because its process has no credential for it." Subsystem 5 (line 37): Squadron is "the only part that uses Squadron." In D6 and D10, the process that runs Squadron's reviewer also posts (`--post --inline`, line 161). It holds the app's token (line 192), or, on a plain machine, the person's full `gh` sign-in (line 208). The parent's slice-109 text (lines 40, 50, 103) and the slice plan (`100-slices.review-loop.md:41`: "The whole command runs as the worker's user with an app's token that can only comment") accept this for the container. The plain-machine case is not covered by that decision. The design doesn't say it departs from Rule 1, and its risk line 390 ("The reviewer can only read, and the result is a comment") describes the opposite. Line 221 is true of imports but not of "the only part that uses Squadron." Bringing the design back in line means Squadron splits review from post, which D10 rejects (line 210) and which the slice plan says Squadron can't do yet (`100-slices.review-loop.md:40`). State the departure, limit it to the review pass, and amend Rule 1, Authority and Subsystem 5.

### [CONCERN] The attempts file's loss is said to cost "at most a repeated review"

The same file holds the daily limit (line 141), and line 144 says treating an unreadable file as empty "would drop the spending limit." A deleted file is "missing", not "unreadable", and the design never says how a missing file is treated. If missing means empty, which is the natural reading, deleting the file resets the 24-hour limit. State the missing-file rule, and correct line 97.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Losing the attempts file resets the spending limit, which line 97 says it doesn't" (project-documents/user/slices/109-slice.start-squadron-reviews.md:97)

Line 97 says "Losing the file costs at most a repeated review." D4 reads the daily limit from the file (line 141), and makes an unreadable file stop reviews because "Treating it as empty would drop the spending limit" (line 144). Deleting the file does the same: the daily count and the failed-head memory (row 4) reset, so up to `daily_limit` more reviews start in one day. The Cost risk (line 392) doesn't mention it. Correct line 97, and say what happens when the file is missing; no recovery is named.

### [CONCERN] The throwaway clone and the per-run home have no path, cleanup or kill handling

D6 removes the clone "afterwards" (line 163), and D10 makes "a new empty home directory ... for that run" (line 206). Neither has a path, a naming rule or a State Management entry (line 97 lists one file). A killed run leaves both behind. If the clone's path is fixed per repository or per pull request, the next `git clone --shared` fails on the directory that is there, and nothing in the design removes it. The workspace already handles this for the bare clone with a marker (workspace.py:192–199). Give the clone a unique name and sweep old ones, or remove the path at the start of the next run, and do the same for the home.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "A killed run leaves a throwaway clone that nothing removes" (project-documents/user/slices/109-slice.start-squadron-reviews.md:163)

The design says the clone "is removed afterwards" and nothing else. The existing workspace handles a killed run with a marker and removal at the start of the next run (`src/agent_review/workspace/workspace.py:192-199`). The slice plan (line 37) records how a leftover tree blocks every later run until a person deletes it. The new path has neither. If the path is fixed per pull request, `git clone --shared` fails on the existing directory, which counts as a failed review (D4). Two of those stop that head for good (row 4, line 130) with nothing on the pull request. If the path is unique per run, leftovers accumulate. Name the path and add a start-of-run removal.

### [CONCERN] The base branch is never refreshed, and Squadron reads the project rules from the checkout's working tree

Line 163 says the clone is "at the base branch" and that Squadron reads the rules and `CLAUDE.md` "from there." `refresh_clone` fetches only the pull request's head (refresh_clone.py:44–51). The bare clone is made once, when it does not exist (refresh_clone.py:39–40, 81–88), so its branches are as of that first clone, and a base branch created later is absent. Squadron fetches the base into its own refs (squadron/codehost/refs.py, `fetch_and_range`), but it reads rules from the checkout's working tree (squadron/cli/commands/review_pr.py:147–154, 452–454). A rules change on the base would not reach reviews. Fetch the base in the bare clone before cloning, and check out that commit in the throwaway clone.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The throwaway clone is cut from a base branch that never updates" (src/agent_review/workspace/refresh_clone.py:44-51)

`refresh_clone` creates the bare clone once with `git clone --bare` (`refresh_clone.py:81-88`) and afterwards fetches only `refs/pull/N/head` into `refs/agent-review/pull/N` (`:44-51`). No branch is updated after the first clone. So `git clone --shared` from it checks out the base as it was when the clone was made, and Squadron reads the rules and `CLAUDE.md` from that checkout (design line 163). A change to `main`'s rules is never seen, and a pull request whose base is not the default branch gets the wrong base. Say how the base is fetched (the pull request's base ref, read at refresh, from `origin`) and which SHA is checked out.

### [CONCERN] An app-only instance cannot run without a signed-in person

Line 185 says "An instance that only reviews as an app needs no person signed in." But the watcher lists the operator's open pull requests on every configured host (watcher.py:79), through the viewer query (github_open_pull_requests.py:23–46; github.py:99–101). Without a person that call fails, the host is recorded as failed (watcher.py:99–100), and every poll is marked failed. Arch line 94 says an instance "holds one person's sign-ins." Skip the operator listing on hosts that have no fixing section, or drop the claim.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: ""An instance that only reviews as an app needs no person signed in" is false in the design's own flow" (src/agent_review/watch/watcher.py:79)

Line 185 of the design makes this claim. The code lists every configured host with the signed-in person's `viewer { pullRequests }` (`watcher.py:79`; `host/github_open_pull_requests.py:23-46`; `host/github_queries.py:80-88`), and a failed listing marks the poll failed (`watcher.py:94-100`). `read_round_context` calls `identify_operator` (`src/agent_review/review_state.py:35`; `host/github.py:91-97`). D3 row 3 and D5 need the operator's round record (design lines 134 and 146). A host with no sign-in therefore fails every poll. Either the listing and the operator lookup stop needing the person for review-only repositories, or line 185 goes.

### [CONCERN] The summary cannot be the answered review as designed: no type, no read path, and no precedence

D5 makes the summary the review a round answers, with an id and a time. Every round-path consumer takes a `SubmittedReview`: `answered_review` (round/answered_review.py:28–33), `record_nothing_to_answer` (round/short_runs.py:37–41) and `_started_round` (round/run_round.py:142–153). The summary is an issue comment (`CommentNode`), not a review, and the design does not say what type carries it. Precedence is also unstated. Once threads are posted, Squadron rewrites the summary (review_pr_post.py:173), so a maximum over times would pick the summary over the threaded review unless line 152's rule is applied first. The end-rule row (line 156) needs the summary's body, but `end_pull_request` reads only threads and readiness (end/end_pull_request.py:119–123). The component table (lines 68–77) omits `end/end_pull_request.py` and `measure.py`.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The summary becomes a review without its inputs being named" (project-documents/user/slices/109-slice.start-squadron-reviews.md:152)

`answered_review` takes `SubmittedReview`s (`src/agent_review/round/answered_review.py:28-49`), which come from reviews only (`host/github_mapping.py:87-98`). The design turns a comment into a review with id `squadron-summary:{sha}` and time `updatedAt`, but `CommentNode` has no `updatedAt` (`comment_node.py:10-17`), nor does the port's `PullRequestComment`. `answered_review` has two callers: the watcher (`watcher.py:172-175`) and `run_round` (`src/agent_review/round/run_round.py:98`). Both read reviews only, and each must now also read comments and parse the summary. Name both. `updatedAt` also moves on later edits to the same head's summary. That is harmless, because the id is per head and `_is_due` (`round/check_unattended_round.py:42-48`) compares times only with earlier rounds, but say so.

### [CONCERN] The summary is identified by "contains", where Squadron writes its marker as the first line

Squadron writes the marker as the first line of the body (squadron/review/pr_comment.py:83–84), and agent-review reads thread markers from the first line only (src/agent_review/squadron_marker.py:21–24; slice 108 D1). Under `post_as = "me"` the poster is the operator, whose top-level comments are candidates for a substring match. A comment that quotes the summary marker mid-body, with a `<!-- squadron-reviewed: … verdict=PASS -->` last line, would be read as a clean review and would feed the end rule. This is a path rather than a demonstrated exploit. Fix: require the first line, as for threads, and say so in D5.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The summary reader is specified by name only, not by the markers Squadron writes" (project-documents/user/slices/109-slice.start-squadron-reviews.md:149)

D5 names a "summary marker," a reviewed marker and an "unthreaded list" but gives no text. Squadron writes (in `.venv/lib/python3.12/site-packages/squadron/`):
- the summary opens with `<!-- squadron-review: {host/owner/repo#number} -->`, which Squadron finds by substring (`review/pr_comment.py:22`, `:54`; `review/pr_markers.py:29-36`);
- the reviewed marker is the last line: `<!-- squadron-reviewed: {key} sha={sha} verdict={VERDICT} -->` (`review/pr_markers.py:19`, `:77`);
- the unthreaded list is a block in between: `<!-- squadron-unthreaded: {key} sha={sha}[ omitted=N]`, one JSON array line, then `-->` (`review/pr_unthreaded.py:25`, `:76-81`). Each entry has `severity` and `reason`, and `blocks` only when there is a judge (`:66-67`).
The reader must parse the block and its JSON, not look for the word "unthreaded." Give these as the contract, and have the test at line 276 build all three with Squadron's functions.

### [CONCERN] The hand-off rule and the end rule disagree on `blocks: false`

"Clean" means "no unthreaded list" (line 151), and any unthreaded list hands the pull request to a person (line 155), whatever `blocks` says. The end-rule row (line 156) and its test (line 379) let a `blocks: false` finding pass. One summary cannot both hand off in the round pass and pass in the end rule. Squadron lists Worth-fixing findings for a tool that answers reviews (pr_unthreaded.py:7–9). Decide whether a `blocks: false` entry is answered in a round or is a pass, and make lines 151, 155, 156 and 379 agree.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: ""Clean" hands a pull request to a person for a `blocks: false` finding that the end rule lets pass" (project-documents/user/slices/109-slice.start-squadron-reviews.md:156)

Line 151 defines clean as `verdict=PASS` with no unthreaded list. Line 155 hands every other summary to a person, and test line 376 says "`PASS` with an unthreaded list → handed to a person." Line 156 then hands off only when an unthreaded finding has `blocks` not false, and test line 379 says `blocks` false "may pass." With `--judge` always on (line 161), a "worth fixing, does not block" finding with no line gets `blocks: false` (`squadron/review/pr_unthreaded.py:109` lists FIX answers). So a normal review with that finding goes to a person in the round pass, but the end rule would pass it. Choose one meaning for `blocks: false` entries, and make lines 151, 155, 156, 376 and 379 agree.

### [CONCERN] The fixing-key set is undefined, and `RoundContext` and `reviewers` are not addressed

Line 105 names "checks, worker, round_limit and so on." `reviewers`, `command_timeout_seconds`, `crashed_round_age_seconds`, `setup`, `own_review`, `request_review`, `request_review_from` and `merge_method` are not classified. `reviewers` is required in `RepositoryConfig` (repository_config.py:29) and read by `_examine` (watcher.py:174). Line 108 keeps `RepositoryConfig`'s required keys, so the rule that lets a `fix = false` section omit them must live in `RepositorySection`, and `RoundContext.repository` (round_context.py:18) must take a type that may lack them. State the set and the validation rule (a fixing key present under `fix = false` is validated; one that is absent is not required), and add a test line.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "`fix = false` is a boolean in the TOML but a sub-model in the code, and the omittable keys are never listed" (project-documents/user/slices/109-slice.start-squadron-reviews.md:108)

D1 types `fix` as `RepositoryConfig | None`, but the TOML (lines 236 and 240–241) and operator step 5 (line 335) write `fix = false` as a boolean beside the fixing keys in the same table. One table can't be both, and the design doesn't say how it is split. The rejected alternative (line 108) is what the chosen one also needs: a `None` check at every use of `.fix` is the same cost as optional keys. Line 105 allows omitting "the fixing keys (`checks`, `worker`, `round_limit` and so on)", but "and so on" is open. `reviewers`, `command_timeout_seconds`, `crashed_round_age_seconds`, `merge_method`, `setup`, `own_review` and `request_review` are all `RepositoryConfig` keys today (`src/agent_review/config/repository_config.py:29-42`), and step 5 removes only three. Name the exact set. A lighter option: keep `RepositoryConfig` and its required keys, have `lookup_repository` (`src/agent_review/config/load.py:49-62`) raise the fix-off error line 107 already needs, and give review settings their own lookup. Round code then needs no change.

### [CONCERN] The app's login form is unspecified, and a mismatch makes every app review invisible

D7 takes the poster for an app as "the app's name ... read once per process from `GET /app`." The app record has a slug and a display name. A comment's author is the slug in GraphQL and `slug[bot]` in REST (table, lines 178–183). agent-review compares logins with `login_in` (logins.py:11–16), which is case-insensitive equality only. If the poster is the display name, or the wrong form, no app review is recognized. The summary is never found, D3 row 2 never holds, and each poll reviews again until the daily limit (lines 131, 141). Name the field (slug), the stored form and the comparison. Also, line 193 says "the two calls that use the key," but D7's `GET /app` is a third JWT call.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The poster's login is taken from the wrong field, and the matching rule is missing" (project-documents/user/slices/109-slice.start-squadron-reviews.md:174)

"For 'app' it is the app's name, read once per process from `GET /app`." `GET /app` returns a `slug` and a `name`. The bot's login is built from the slug (line 180 `github-actions`, line 182 `github-actions[bot]`). A display `name` matches no login, so no review is ever recognised as the poster's. The design also doesn't say how the poster is matched. The table (lines 178–183) has three forms: GraphQL `slug` (Bot), REST `slug[bot]` (Bot), and `viewer` `slug[bot]` (User). `login_in` (`src/agent_review/logins.py:11-16`) compares names only. State the field (`slug`) and the rule (login is `slug` or `slug[bot]`, author type `Bot`).

### [CONCERN] The key file's path is needed before the configuration is loaded

D10 (line 209) adds the app's key file to the paths the startup check proves the worker cannot read. That check runs in `_round_workspace`, which is documented as running "before the configuration is loaded" (cli.py:233–235). Its hidden list comes from `config_path()` and the environment (cli.py:243). The key path lives in `[apps]` (design lines 231–233), so the check cannot see it at that point. Either load the configuration first, which changes the order of errors, or add the key path after loading, and say which.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "`_round_workspace` runs its isolation check before the configuration is read" (src/agent_review/cli.py:235-244)

D10 (line 209) says the app's key file "joins the paths the startup check proves the worker user cannot read." The check runs in `cli._round_workspace` before the configuration is loaded, as its docstring says (`cli.py:235-236`). It builds `hidden` from the home, the config path and the gh directories (`cli.py:243`), then calls `check_isolation` (`cli.py:244`). The key path comes from the configuration (line 189), so it isn't known at that point. Either load the configuration first (the code avoids this on purpose), or run a second check after loading and before any `sq` call. Say which.

### [CONCERN] The `urllib` calls have no timeout and no error mapping

Line 193 routes the key calls through `urllib`, but gives no timeout, no mapping of HTTP statuses (401, 403, 404, 422, 429, 5xx) to errors, and no rule for a failure between the installation lookup and the token request. The existing `gh` calls have a 60-second bound and map every failure to a `HostError` (gh_calls.py:27, 47–57). Without a timeout, a stalled request stalls the whole poll. State the timeout, the error class and the retry behaviour.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Errors from `urllib` and signing would stop the watcher, and the new I/O paths have no failure handling" (project-documents/user/slices/109-slice.start-squadron-reviews.md:193)

The watcher catches only `AgentReviewError` (`src/agent_review/watch/watcher.py:96` for listings, `:114-117` per pull request), and the CLI boundary catches only `AgentReviewError` and a closed pipe (`src/agent_review/cli.py:80-94`). A `urllib` `URLError`, `HTTPError` or timeout, and a pyjwt or cryptography error on a bad key, are not `AgentReviewError`s. One GitHub 502 while minting a token would end a `watch` that is not `--once`. D8 names an error only for unreadable keys (line 189) and for a missing installation (line 194). Also missing: a timeout for each `urllib` call (the `gh` path uses `GH_TIMEOUT_SECONDS`, `src/agent_review/host/gh_calls.py:27`); the failure of the new listing query, the summary read, the `git clone --shared` (network), and the attempts-file write (line 140 says the file is written before Squadron runs, so if the write fails no review may start); and, for `sq`, what the error says on timeout. Line 164 promises Squadron's stderr, but a timeout raises `CommandTimedOutError` with no output (`src/agent_review/process/subprocess_runner.py:147`). Wrap every app-token failure in one `AgentReviewError` subclass, and state each new path's timeout and error.

### [CONCERN] The effort claim misquotes the plan

Line 411 says "The plan said 4." The slice plan gives slice 109 "Effort: 5/5" (project-documents/user/architecture/100-slices.review-loop.md:25). Correct the sentence.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: ""The plan said 4" is wrong: the plan says 5/5" (project-documents/user/slices/109-slice.start-squadron-reviews.md:411)

The plan's entry for 109 reads "Risk: Medium. Effort: 5/5" (`project-documents/user/architecture/100-slices.review-loop.md:25`). Line 411 says "Relative effort: 5/5. The plan said 4." Delete the second sentence.

### [FAIL] A review-only section does not load when the file sets a top-level `merge_method`

`_inherit_merge_method` copies a valid top-level `merge_method` into every section that does not set one (`_with_merge_method`, lines 81–88). `RepositoryConfig` forbids extra keys (repository_config.py:26). The design's `RepositorySection` (line 108) holds only `fix` and `review`, and the design never mentions `merge_method`. So a review-only section in a file with a top-level value fails with an extra-key error. The top-level value is how the PM sets merge for every repository (arch Subsystem 2, line 32), so step 5 (line 335) and the criterion at line 285 fail in that configuration. Fix: either `RepositorySection` accepts `merge_method` and ignores it when fixing is off, or the inheritance skips sections with `fix = false`. Add a load test with a top-level value.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The `sq` environment on a plain machine is unspecified, and the existing builder would cut off the sign-in

Line 208 says a plain-machine review "is allowed: everything runs as the person there already" but never says which environment `sq` gets. `build_isolated_env` always sets `GH_CONFIG_DIR` to the isolated directory (build_isolated_env.py:78), `open_worktree` empties that directory (workspace.py:155–156), and with no worker user it points `GIT_CONFIG_GLOBAL` at the null device (build_isolated_env.py:58, 81). A `sq` run in that environment has no `gh` sign-in and no git credential helper, so walkthrough step 3 (lines 322–327) fails on a plain machine. State that a plain-machine review uses the parent environment, and list which keys D10 changes for the container.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The attempt is written before the run lock is taken, so a refused lock counts as a failure

Data Flow step 3 writes the attempt, then takes the run lock. A run by hand already holds the lock, which the architecture expects (arch Risks, line 111), and `run_lock` then refuses (src/agent_review/workspace/run_lock.py:38–43). The attempt stays with a null result, and D4 counts a null result as a failure (line 140). Two such refusals block that head under row 4 (line 130). Take the lock first, then write the attempt, and state that a refused lock writes nothing.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A torn write of the attempts file blocks every review until a person repairs it

The file is rewritten on every start and every result (line 140). A kill during a write leaves it unreadable, and line 144 then stops every review until someone deletes or repairs it. That is a state only a person can end. Specify an atomic write (a temporary file, then `rename`, as `refresh_clone` imports it, refresh_clone.py:14). Also say what happens to a file that parses but has an unknown `schema_version`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Squadron's unthreaded block also lists findings that already have a thread

The block also lists Block findings that already have a thread from an earlier post, with reason `already-posted` and `blocks: true` (squadron/review/pr_unthreaded.py:26–28, 103–107). A finding the operator rejected and resolved, which persists on a later head, is listed again. Line 155 would hand the pull request to a person with "findings without a thread", which is false for these entries, and line 156 would block a merge over a thread the operator resolved. Exclude `already-posted` from "unthreaded", and add a test line.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The end rule does not guard the head that is merged after the round limit

Row 3 stops reviews at the round limit (line 129). The end-rule row checks only "the head the last round answered" (line 156), which is the round's `head_before`. A push made by the last round is never reviewed, and `decide_end` judges `head_after` (end/decide_end.py:97–99), then merges it when checks pass. Line 156 says the row prevents a merge "over" a finding that must hold, but for the pushed head it cannot. Either state that a merge after the limit is unreviewed (arch line 76 implies it) and correct the rationale, or review the last pushed head once.

Reviewer: haiku-xhigh, run 1

### [CONCERN] `report` reads `merge_method` on every configured section, which a review-only section lacks

D1 says `report` "leaves it out" of a review-only repository (line 107). The component table does not list `measure.py` (lines 68–77). `collect_measure` iterates every configured repository (line 128), lists its pull requests (line 133), and reads `s.merge_method` on each section (line 163). Under D1 that attribute is absent on a review-only section, so `report` fails for any configuration that has one. Name the filter, and say where `merge_method` lives.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The app's permission set may not cover Squadron's summary edits

Line 190 grants `contents: read`, `pull_requests: write` and `issues: read`. Squadron creates its summary with POST `issues/{n}/comments` (squadron/codehost/github_cli.py:337–345). On every later head it edits that comment with PATCH `issues/comments/{id}` (github_cli.py:347–355; review_pr_post.py:103–113). As I read GitHub's permission table, editing an issue comment needs Issues write. If that is right, the second head's review fails at the update, and so does every review after the first. Confirm against GitHub's current table before implementing. The recorded-answer tests (line 351) would not catch this.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The "5,000 calls an hour" claim does not hold for a busy repository under `everyone`

Line 136 says "the limit of 5,000 calls an hour is far away for one team." With `authors = "everyone"` on a repository with 100 open pull requests, each covered pull request's comments are read once per poll (line 136), plus the listing. At a 60-second poll that is about 6,000 reads an hour, before the round pass. Give the arithmetic per repository, and say what bounds it: a longer review interval, or a cache keyed by head and `updatedAt`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Walkthrough steps that a person is asked to do by hand, which the agent can run

Steps 3, 5, 6, 7 and 10 (lines 322–327, 335, 337–341, 343, 353) ask a person to open pull requests, push commits, edit the configuration by hand, and close and delete branches. The agent holds the operator's `gh` sign-in and can run these itself: `gh pr create`, `git push` to a branch it creates, editing the copied configuration, and closing the two scratch pull requests with their branches. Only step 9 needs a credential the agent lacks (the app key, line 351). Name the commands. Line 308 also assumes `{operator}/review-agent-scratch` exists, and no step creates it.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The clone approach was checked on Squadron 0.26.11, which the slice does not pin

Line 168 records the check "with Squadron 0.26.11". Line 55 says everything except the app part works with 0.26.10, which is what `pyproject.toml:12` and `uv.lock:1231` pin, and what `.venv` has. The flags D6 uses exist in 0.26.10 (squadron/cli/commands/review_pr.py:265–330). The behaviour claim, that review and sort run from a `--shared` clone and agent-review's clone is unchanged, is recorded only for 0.26.11. Re-run the check on 0.26.10, or move the pin first and say so.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Squadron's profile and templates are read from the worker's home, which the empty home hides

`docs/container.md:133` tells the operator to place a `providers.toml` profile at `/home/worker/.config/squadron/`. Squadron also reads a `templates/code.yaml` override from `~/.config/squadron/` (squadron/data/templates/code.yaml:109). D10 makes the home empty for each run, so a profile other than `sdk` is not found, and a template override is ignored. Say which configuration reviews read, and document the empty home in `docs/container.md`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Proportionality: cuts that keep every PM ask

The PM asked for all three additions in this slice (line 214), so the scope stays. Within it, these can be cut or shortened without losing an ask: (a) D4's 7-day pruning (line 141): nothing reads beyond 24 hours (row 5) or 30 minutes (row 4), so prune at 24 hours or not at all; (b) `review.model` and `review.judge_model` (lines 161, 243–244): not asked for, and Squadron's defaults work, so add them when someone needs them; (c) the Value section (lines 25–28) and the restatement of the PM's request in the Overview (line 19): one line each; (d) the Patterns and Conventions block (lines 219–221) repeats D5, D6 and D7.

Reviewer: haiku-xhigh, run 1

### [FAIL] Data Flow lets rounds fix other people's pull requests

Line 89 says "one round answers every unanswered finding on the pull request, whoever opened it." That contradicts Excluded (line 44: "Fixing pull requests the operator did not open"), D3 (line 134: "For other people's pull requests there are no rounds"), the parent architecture (`project-documents/user/architecture/100-arch.review-loop.md:40`: "It fixes only the operator's own"), and the slice plan (`project-documents/user/architecture/100-slices.review-loop.md:25`: "Fixing keeps today's rule (the operator's own)"). Built from line 89, the round pass would push commits to colleagues' branches. Limit the sentence to the operator's own pull requests. No scope changes, so no conflicts-with tag.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The Component table omits the modules, port types and existing tests that the type and signature changes reach

Changing `Config.repositories` (`src/agent_review/config/config.py:31`), `RoundContext.repository` (`src/agent_review/round_context.py:18`) and `lookup_repository` reaches `round/prepare_round.py`, `round/round_commands.py`, `round/write_round.py`, `round/review_request.py`, `round/check_round_can_start.py`, `round/answer_in_worktree.py`, `round/run_round.py` (lines 80, 98, 165, 182), `respond_report.py`, `end_report.py`, `findings_report.py:101`, `measure.py:128,163`, `watch/end_line.py:35`, `watch/watch_loop.py:59` and `config/merge_method_hint.py`. Also unlisted: `end/end_pull_request.py` (must read the summary, see below), `cli.py` (the watcher's new dependencies), and the port types that need the author's type and `updatedAt` (`host/port/submitted_review.py`, `pull_request_comment.py`, `thread_comment.py`, `review_thread.py`, and `host/github_mapping.py`). Existing tests that break are not mentioned: `tests/test_config.py` (line 51 reads `.reviewers`; lines 118–128 and 174 match error locations like `repositories."…".reviewers`; 212–213 `load_section` returns `RepositoryConfig`; 226–231 reads `.checks`; 448–508 reads `merge_method`/`merge_by`), `tests/test_answered_review.py` (8 calls), `tests/test_findings.py` (11), `tests/test_decide_end.py` (2), and the watcher tests that construct `Watcher`. If the new response fields are required (`src/agent_review/host/github_responses/comment_node.py:10-17`, `author.py:8-11`), the recorded fixtures in `tests/fixtures/github/` fail validation. Say which fields are optional, or that fixtures are re-recorded.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The app-token code makes three key-signed calls, not two, and `GET /app` breaks the architecture's one exception

Line 193 says "The two calls that use the key go through Python's `urllib`." D7 (line 174) adds `GET /app`, which needs the same key-signed JWT, so three calls go through `urllib`. The parent allows one exception: "The one exception is getting a GitHub App's token" (`100-arch.review-loop.md:33`; also :87). Either read the app's slug from `[apps]` (one fewer call and one fewer exception), or amend architecture lines 33 and 87 to name it.

Reviewer: haiku-xhigh, run 2

### [CONCERN] An unthreaded block that says `omitted=N` hides findings the reader can't see

When the block's budget is full, Squadron lists entries until the next one doesn't fit and writes `omitted=N` on its first line (`squadron/review/pr_unthreaded.py:76-81`, `:113-137`). A reader that takes only the entries sees fewer findings than Squadron wrote, and a pull request whose omitted findings block can pass. Add a Test Cases line: a block with `omitted=N` (N > 0) → handed to a person, and say the reader counts `omitted`. The size is rare, but this is the case D5's end-rule row exists to catch.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The end rule's new row needs a summary the design doesn't pass in, and doesn't say which head's

`decide_end` is pure: it takes the context, the last round, the threads and the readiness (`src/agent_review/end/decide_end.py:89-95`). The new row needs the summary, so `end_pull_request._Ending.apply` (`src/agent_review/end/end_pull_request.py:119-124`) must read the comments, parse the summary and pass it in. The design lists only `end/decide_end.py` (line 76). It also says "the head the last round answered." After a round that pushed, that is the head before the push. The head after has no review, because line 134 stops reviews at the limit, and `decide_end` judges `head_after or head_before` (`decide_end.py:97`). Say which summary is read, and what the row does when the last round pushed and no summary names either head.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The summary hand-off departs from the architecture's Data Flow, step 4

Architecture step 4 (`100-arch.review-loop.md:58`) writes "a round as finished with nothing to do" when the review is not yet named, and otherwise "write nothing. Stop." D5 adds a third outcome: a hand-off for a summary with unthreaded findings. The architecture's rule that not passing is a hand-off (line 78) supports it, but the parent doesn't provide it. Slice plan issue 1 (`100-slices.review-loop.md:25`) asks only for the clean case. Either accept the change and edit step 4 to say a summary can be the review, or drop the not-clean hand-off from this slice.

Reviewer: haiku-xhigh, run 2

### [CONCERN] With `post_as = "app"`, the worker never sees the app's findings

D7 (line 175) says every rule that names "the operator's Squadron thread" now says "the operator's or the poster's." The worker's input doesn't follow. `_to_finding` trusts only reviewers and the operator (`select.py:70`, `trusted_logins = [*reviewers, operator.login]`), and the worker prompt drops every comment that isn't trusted (`src/agent_review/worker/prompt.py:126-128`). With `post_as = "app"`, the finding's first comment is the app's, so the worker gets the thread id and path but not the text it must judge. Walkthrough step 9 and success criterion line 291 ("a round answers it") can't pass. Add the poster to the trusted logins and add a Test Cases line. The architecture's trust rule (`100-arch.review-loop.md:37` and :48) also needs the poster.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The review pass has no command, against the architecture's rule that every loop action is a command

The architecture says "Every action the loop takes is reachable as a command, so a round can be run by hand to see why it went wrong" (`100-arch.review-loop.md:31`). The review pass is an action the loop takes, and the design gives no command for it. There is no `review` command, and step 4 uses only `watch --once`. Add one (for example `review <pr>`), or record the departure from line 31.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Proportionality: several parts can be cut or made lighter

(a) The `RepositorySection` split touches about fifteen modules (see the `fix = false` findings). Keep `RepositoryConfig` and use fix-off lookups instead. (b) `GET /app` and its JWT path (see that finding): read the slug from `[apps]`. (c) "One new query" (line 75): `HostPort.list_pull_requests` (`src/agent_review/host/port/host_port.py:29-36`) already lists a repository's pull requests, through search with a required author (`host/github_authored_pull_requests.py:39`), returning only URL and state. "everyone" needs a repository query rather than search, because GitHub search stops at 1,000 results, which the existing reader fails over (`github_authored_pull_requests.py:59-63`). Say why the new query exists and why it isn't `list_pull_requests`. (d) The "Provides" bullet on company-wide credentials (line 272) describes a future slice, and the architecture says the corporate service is not designed here (`100-arch.review-loop.md:96`). Cut it. (e) `schema_version` in `review-attempts.json` (line 261) has no reader for any other version. Cut it, or justify it.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The slice's dependency list differs from its plan entry

The frontmatter (line 6) and Prerequisites (line 54) list 105. The plan's entry for 109 lists "Dependencies: [103, 104, 108]" (`100-slices.review-loop.md:25`). D10 needs 105 (the worker user), so the design is right. Either state in the design that it adds 105 and why, or amend the plan entry.

Reviewer: haiku-xhigh, run 2

### [NOTE] Dependencies differ from the plan

The frontmatter lists 105, and the plan (100-slices.review-loop.md:25) lists [103, 104, 108]. D10 needs 105, so update the plan rather than the design.

Reviewer: haiku-xhigh, run 1

### [NOTE] Slice 108's settle time is not addressed

Slice 108 D8 says that counting a clean re-review needs "the reviewed marker, the summary comment's edit time and a settle time" (project-documents/user/slices/108-slice.answer-squadron-reviews.md:165). The design uses the first two and does not mention the third. The watcher's own review is synchronous under the lock, so a settle time matters only for a run by hand. Say so.

Reviewer: haiku-xhigh, run 1

### [NOTE] The watcher's printed-line memory is keyed by URL

`_printed` is a `dict[str, str]` keyed by URL (lines 58, 178–184). Design line 255 needs a review line and a round line for the same URL, each compared with its own kind. That is a change to `Watcher`, not only to `line_labels.py`, which line 77 names.

Reviewer: haiku-xhigh, run 1

### [NOTE] Dry run and the attempts file

D4 says every start is written. Walkthrough step 3 says `watch --once --dry-run` "writes nothing" (line 325). Say that a dry run writes no attempts and starts no `sq`.

Reviewer: haiku-xhigh, run 1

### [NOTE] Squadron's marker contract is not in the repo or the installed package

The design cites `docs/PR-MARKERS.md` by section (line 62), and the installed package does not ship it. The markers as 0.26.10 writes them are the summary `<!-- squadron-review: {key} -->` (pr_comment.py:22, 47–54), the reviewed line `<!-- squadron-reviewed: {key} sha=… verdict=… -->` (pr_markers.py:71–77), and the unthreaded block `<!-- squadron-unthreaded: … -->` (pr_unthreaded.py:25). Name them in D5, and point the implementer at those files.

Reviewer: haiku-xhigh, run 1

### [NOTE] The listing: an existing port method, a bound, and deleted accounts

`HostPort.list_pull_requests` already exists (src/agent_review/host/port/host_port.py:29–36). It searches by author, and `ListedPullRequest` holds only a URL and a state (listed_pull_request.py:10–15). Say whether the new listing sits beside that method, and what it returns. The pull request node needs the author's type as well. Also say what happens at the pagination bound (10 pages, gh_calls.py:26, 106–117), and how a deleted account (author null) counts under `everyone`.

Reviewer: haiku-xhigh, run 1

### [NOTE] Failure modes not stated for the re-read and for a moved head

If the comment re-read after `sq` exits fails, the review's result is not stated. If the head moves during the clone, `refresh_clone` raises (refresh_clone.py:66–70), which counts as a failed attempt for a head that is no longer current. Say what each does.

Reviewer: haiku-xhigh, run 1

### [NOTE] Filing the Squadron issue is an outward action with no named owner

"Filed as an issue on Squadron with this design" does not say who files it or when. Filing on another project's tracker is outward-facing, so confirm before filing and name the owner.

Reviewer: haiku-xhigh, run 1

### [NOTE] The architecture does not describe the review checkout

Architecture Subsystem 4 (arch line 36) describes only worktrees. The review's throwaway clone is a second kind of workspace, and the architecture edit should record it.

Reviewer: haiku-xhigh, run 1

### [NOTE] D11's "last" does not match the Development Approach

D11 says the app part comes last. Development Approach step 6 (line 408) builds the container after the app (step 5), and D10 uses the app's token. Say which order is meant. The container refusal of `post_as = "me"` could come earlier.

Reviewer: haiku-xhigh, run 1

### [NOTE] Where the container refusal of `post_as = "me"` is raised

If the refusal is raised at config load, `watch`, `respond`, `findings` and `report` all stop, rounds included, although D4 says rounds go on when reviews fail. Raise it in the review pass, and say so.

Reviewer: haiku-xhigh, run 1

### [PASS] Squadron 0.26.10 has every flag in the D6 command

`--cwd`, `--model`, `--judge-model`, `--no-save`, `--post`, `--inline` and `--judge` are all in squadron/cli/commands/review_pr.py:265–330 at 0.26.10. `apply_judgement` handles a missing review file (review_pr_judge.py:210–215), so `--no-save` with `--judge` is safe.

Reviewer: haiku-xhigh, run 1

### [PASS] Squadron's operator lookup and host list match D9

`identify_operator` calls `GET /user` (squadron/codehost/github_cli.py:425–434). The host list is the `hosts.yml` keys plus github.com (github_config.py:44–77; github_cli.py:753–760), so a `ghe.com` host with only `GH_TOKEN` is refused. The two Squadron changes D9 asks for are correct.

Reviewer: haiku-xhigh, run 1

### [PASS] `GH_TOKEN` reaches Squadron's `gh` calls

Squadron's runner merges its `env` over `os.environ` (squadron/core/process_runner.py:132), so a `GH_TOKEN` in `sq`'s own environment reaches `gh`, as D8 assumes.

Reviewer: haiku-xhigh, run 1

### [PASS] The clean path matches the loop-over rule

A finished round with no `head_after` ends the loop: `check_loop_ended` returns the last round (end/check_loop_ended.py:56–58), and `record_nothing_to_answer` writes "finished" for a new review (round/short_runs.py:51–53). D5's clean path uses both as stated.

Reviewer: haiku-xhigh, run 1

### [PASS] The reviewer can only read, for the review template

`squadron/data/templates/code.yaml:83` allows only `read_file`, `list_files` and `grep`, so "The reviewer can only read" holds for the review template. I did not check the judge's tools.

Reviewer: haiku-xhigh, run 1

### [PASS] pyjwt and cryptography are already in the lock, through Squadron

`squadron-ai` depends on `mcp` (uv.lock:1237), and `mcp` depends on `pyjwt[crypto]` (uv.lock:516). pyjwt 2.15.1 is locked at uv.lock:795–805. So the design's claim holds.

Reviewer: haiku-xhigh, run 1

### [NOTE] The D6 check was run on Squadron 0.26.11, but the pin is 0.26.10

The D6 command is valid for the pinned 0.26.10. `--cwd` (`.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr.py:265`), `--model` (:269), `--no-save` (:297), `--post` (:298), `--inline` (:301), `--judge` (:309) and `--judge-model` (:318) are all present. Name 0.26.10 as the version the check ran on, or say when 0.26.11 is pinned. Development steps 4 and 5 run on 0.26.10.

Reviewer: haiku-xhigh, run 2

### [NOTE] The app token's permissions may not cover the summary write

Squadron writes the summary as a conversation comment (`review_pr_post.py:103-113`, via `post_comment` and `update_comment`). The token grants `issues: read` and `pull_requests: write`. Confirm which permission that write needs before step 9. The recorded-answer tests can't show it.

Reviewer: haiku-xhigh, run 2

### [NOTE] A killed `--inline` run leaves threads without a summary; the retry does not duplicate them

Squadron writes the summary, then the threads, then the summary again with its reviewed marker (`review_pr_post.py:158-173`). A kill in between leaves threads on the head with no marker. The retry does not duplicate them, because `plan_threads` skips a finding for which the operator already has a thread (`squadron/review/pr_threads.py:139-155`, `:197-198`). The cost is a second model run, which D4 already counts. Add the killed-run case to Test Cases with that expected result.

Reviewer: haiku-xhigh, run 2

### [NOTE] The unthreaded-reviewer count in D3 is not quantified

"the limit of 5,000 calls an hour is far away for one team" has no figure. Every covered pull request's comments are read on every poll, and read again in the round pass for the operator's own. With `everyone` in a busy repository and a short `poll_seconds`, the total is pull requests × polls per hour × calls per pull request. Give the number.

Reviewer: haiku-xhigh, run 2

### [NOTE] The example configuration can't load as written

The example's repository section has `fix` absent or false, but none of the fixing keys (`reviewers`, `round_limit`, `checks`, `command_timeout_seconds`, `crashed_round_age_seconds`, `worker`). With `fix` absent those keys are required (`repository_config.py:29-34`), so copying the example fails. Mark it as a fragment to merge into an existing section, or show a complete one.

Reviewer: haiku-xhigh, run 2

### [NOTE] Who files the Squadron issue is not stated

"Filed as an issue on Squadron with this design" doesn't say who files it or whether it has been. Filing is outward-facing, so name the owner and get confirmation first.

Reviewer: haiku-xhigh, run 2

### [PASS] The Squadron, lock-file and container claims that hold

Checked and correct: D9's `GET /user` (`.venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py:425-427`) and its hosts-file-only host set (`github_cli.py:759`, `codehost/github_config.py`). `pyjwt` and `cryptography` are in `uv.lock` through `mcp`'s `pyjwt[crypto]` (`uv.lock:516`, `:795-805`). `CLAUDE_CODE_OAUTH_TOKEN` is documented (`docs/container.md:131`) and already copied to the worker (`build_isolated_env.py:29`). The Interfaces Required symbols all exist. The Dockerfile `test` target matches walkthrough step 8 (`Dockerfile:68-78`).

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 52463 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 243
- Tokens — prompt / cached / cache write / completion / reasoning: 15658808 / 14892261 / 766369 / 433414 / not computed
- Duration: 1811.9 s
- Cost: $2.31
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
