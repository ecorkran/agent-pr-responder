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
reviewedSha: c7e4e00944f21441999568d842553eb6e2f9e37f
reviewedBlob: 3ee9c39e303b2ce8aa57a2c93a7a0494da532241
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
    chars: 35515
    sha256: 53b0c5f3bcf43d9cc6aa207cb2cf1090328f9c38927743ae46ba2af49c368f2d
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 17960
    sha256: d0dee2c96f916aa014da5043343ba26a2a0fd5775949ffdb73087f80491f966a
    whole: true
filesRead:
  - "pyproject.toml"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "project-documents/user/slices/109-slice.start-squadron-reviews.md"
  - "src/agent_pr_responder/round_context.py"
  - "src/agent_pr_responder/review_state.py"
  - "src/agent_pr_responder/round/record_writer.py"
  - "src/agent_pr_responder/end/end_pull_request.py"
  - "src/agent_pr_responder/workspace/workspace.py"
  - "src/agent_pr_responder/workspace/read_commit_identity.py"
  - "src/agent_pr_responder/workspace/build_isolated_env.py"
  - "src/agent_pr_responder/process/gh_environment.py"
  - "src/agent_pr_responder/host/github.py"
  - "src/agent_pr_responder/host/gh_calls.py"
  - "src/agent_pr_responder/host/github_rules.py"
  - "src/agent_pr_responder/round/check_round_can_start.py"
  - "src/agent_pr_responder/findings/select.py"
  - "src/agent_pr_responder/config/load.py"
  - "src/agent_pr_responder/config/config.py"
  - "src/agent_pr_responder/config/repository_config.py"
  - "src/agent_pr_responder/config/worker_config.py"
  - "src/agent_pr_responder/watch/watcher.py"
  - "src/agent_pr_responder/watch/decide_watch.py"
  - "src/agent_pr_responder/round/run_round.py"
  - "src/agent_pr_responder/round/answered_review.py"
  - "src/agent_pr_responder/end/check_loop_ended.py"
  - "src/agent_pr_responder/workspace/worktree.py"
  - "src/agent_pr_responder/workspace/refresh_clone.py"
  - "src/agent_pr_responder/round/real_run.py"
  - "src/agent_pr_responder/workspace/commit_identity.py"
  - "src/agent_pr_responder/worker/child.py"
  - "src/agent_pr_responder/worker/worker_request.py"
  - "src/agent_pr_responder/worker/process_worker.py"
  - "src/agent_pr_responder/worker/prompt.py"
  - "src/agent_pr_responder/cli.py"
  - "src/agent_pr_responder/measure.py"
  - "src/agent_pr_responder/worker_user/check_isolation.py"
  - "src/agent_pr_responder/worker_user/resolve.py"
  - "src/agent_pr_responder/host/github_authored_pull_requests.py"
  - "src/agent_pr_responder/host/github_open_pull_requests.py"
  - "tests/test_imports.py"
  - "tests/test_dockerfile_pins.py"
  - "tests/test_isolated_env.py"
  - "src/agent_pr_responder/round/run_command.py"
  - "src/agent_pr_responder/watch/line_labels.py"
  - "src/agent_pr_responder/logins.py"
  - "src/agent_pr_responder/round_record/find.py"
  - "project-documents/user/reference/010-reference.agent-system.md"
  - "docs/container.md"
  - "uv.lock"
  - "src/agent_pr_responder/watch/watch_loop.py"
  - "src/agent_pr_responder/host/__init__.py"
  - "src/agent_pr_responder/config/__init__.py"
  - "src/agent_pr_responder/config/watch_config.py"
  - "src/agent_pr_responder/host/port/host_port.py"
  - "src/agent_pr_responder/host/github_queries.py"
  - "src/agent_pr_responder/host/port/operator.py"
  - "src/agent_pr_responder/workspace/repository_env.py"
  - "src/agent_pr_responder/squadron_marker.py"
searches:
  - "list_files **/*.py in ."
  - "list_files project-documents/user/slices/* in ."
  - "list_files **/pyproject.toml in ."
  - "list_files src/**/*.py in ."
  - "list_files {docs,project-documents/user/architecture,project-documents/user/reference,project-documents/user/slices}/**/*.md in ."
  - "grep (?i)operator in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep viewerPermission|repository_permission|RepositoryPermission|read_repository_permission|viewer_permission in /Users/manta/source/repos/manta/agent-kit"
  - "grep Operator\\(|operator=|identify_operator|read_commit_identity|COPIED_NAMES|CLAUDE_CODE_OAUTH_TOKEN|build_isolated_env|GitHubHost\\(|gh_env\\b|Workspace\\(|resolve_worker_user|_round_workspace|check_isolation\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/**/*.py in ."
  - "grep worktree\\.run\\(|\\.run\\(|own_review|def run_setup|def run_checks|def run_command in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep ^#{1,4} |AS test|--target|setup-token|API key authentication|Agent SDK|service in /Users/manta/source/repos/manta/agent-kit"
  - "list_files {Dockerfile,docs/*,.dockerignore} in ."
  - "grep def test_|repositories in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep Operator\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep author|login|__typename in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host"
  - "grep \\b(PullRequestComment|SubmittedReview|ThreadComment|PullRequest|ReviewThread)\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\b(PullRequestComment|SubmittedReview|ThreadComment|PullRequest)\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^name = \"(pyjwt|cryptography|squadron-ai)\"$ in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep label|comment|ask for a review|Asking in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep \\{ name = \"(cryptography|pyjwt)\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep run: |would run|no round: |end: |waiting in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files project-documents/user/**/*.md in ."
  - "list_files src/**/*.py in ."
  - "list_files docs/**/* in ."
  - "list_files tests/**/*.py in ."
  - "grep [Oo]perator in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep \\.run\\(|isolated_env|_isolated_env|build_isolated_env|\\.env\\b in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep squadron in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep viewerPermission|isCrossRepository|__typename|Bot in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep Operator\\(|operator=|GitHubHost\\(|RoundContext\\(|identify_operator in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep COPIED_NAMES|build_isolated_env|CLAUDE_CODE_OAUTH_TOKEN|TOOLS_BY_PROVIDER_TYPE|PERMISSION_MODE|\"bash\"|read_file in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^\\s*(from|import) squadron|^\\s*import (jwt|urllib|cryptography)|from urllib|import urllib|os\\.environ in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep Operator\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep GitHubHost\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep GitHubHost\\(|gh_env|GH_ENV|os\\.environ|monkeypatch\\.setenv in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep run \\(|no round|would run|\"end:|merged|ready in /Users/manta/source/repos/manta/agent-kit"
  - "grep repositories|missing|required|extra|unknown in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep pyjwt|cryptography|squadron-ai|^name = \"(pyjwt|cryptography)\" in /Users/manta/source/repos/manta/agent-kit"
  - "grep @app\\.command|def (watch|check|findings|respond|end|report|measure)|--once|--dry-run in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/cli.py"
  - "grep ^#+ |^## 8|^8\\.|test in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep AS |--target|target|FROM in /Users/manta/source/repos/manta/agent-kit"
  - "grep name = \"pyjwt\"|pyjwt in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep [Oo]perator in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep \"run: |\"no round: |run: \\{|no round: \\{|LineLabel\\.RUN|watching  in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\[repositories\\]|\\[shared\\]|repositories =|list_pull_requests|list_open_pull_requests in /Users/manta/source/repos/manta/agent-kit/tests/support"
turns: 138
promptTokens: 7533521
cachedTokens: 7000418
cacheWriteTokens: 533005
completionTokens: 348415
durationSeconds: 1446.4
costUsd: 1.461622
squadronVersion: 0.26.12
findings:
  - id: F001
    severity: fail
    category: specification
    summary: "RepositoryConfig cannot describe a list-only team file"
    location: "src/agent_pr_responder/config/repository_config.py:30-34"
  - id: F002
    severity: fail
    category: verification
    summary: "The watcher's line change contradicts the one-person \"unchanged\" criterion"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:236-241"
  - id: F003
    severity: concern
    category: architecture
    summary: "The component table omits modules the decisions change"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:72-84"
  - id: F004
    severity: concern
    category: security
    summary: "The model credential reaches setup and check commands today, and D10 names no mechanism to stop it"
    location: "src/agent_pr_responder/workspace/build_isolated_env.py:26-29"
  - id: F005
    severity: concern
    category: sequencing
    summary: "The worker-user refusal runs before the config is read"
    location: "src/agent_pr_responder/cli.py:232-245"
  - id: F006
    severity: concern
    category: integration
    summary: "`report` needs a listing the design does not name"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:381"
  - id: F007
    severity: concern
    category: verification
    summary: "\"Tests unchanged\" does not hold for the planned changes"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:479"
  - id: F008
    severity: concern
    category: accuracy
    summary: "The shared file's repository key has two parts"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:289"
  - id: F009
    severity: concern
    category: verification
    summary: "Walkthrough step 2 cannot run as written"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:394-400"
  - id: F010
    severity: concern
    category: error-handling
    summary: "New I/O paths have no failure handling beyond \"missing or invalid\""
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:90-91"
  - id: F011
    severity: concern
    category: state
    summary: "A started record in a list or off pull request is never closed"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:94-95"
  - id: F012
    severity: concern
    category: architecture
    summary: "Architecture: one person per instance and per-person configuration"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:115-119"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F013
    severity: concern
    category: integration
    summary: "Integration contracts with slices 109 and 111 do not match this design"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:345-346"
    conflictsWith: "project-documents/user/architecture/100-slices.review-loop.md"
  - id: F014
    severity: concern
    category: accuracy
    summary: "The future-work entry the design says it added is not in the plan"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:50"
  - id: F015
    severity: concern
    category: proportionality
    summary: "Proportionality: D12 and D13 restate other material"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:246-258"
  - id: F016
    severity: concern
    category: integration
    summary: "The push-permission check would refuse every shared round and end"
    location: "src/agent_pr_responder/round/check_round_can_start.py:78-100"
  - id: F017
    severity: concern
    category: integration
    summary: "No read path for a single pull request's settings"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:88-98"
  - id: F018
    severity: concern
    category: verification
    summary: "The new author type and port fields need a default decision"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:79"
  - id: F019
    severity: concern
    category: scope
    summary: "The Value says teammates install nothing, but check-settings has them run the tool"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:27"
  - id: F020
    severity: concern
    category: specification
    summary: "The Value promises a teammate with no file the defaults; the data flow says nothing runs"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:27"
  - id: F021
    severity: concern
    category: state
    summary: "A killed list run leaves nothing to stop the next poll"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:201-202"
  - id: F022
    severity: concern
    category: error-handling
    summary: "The 65,536-character limit is not enforced on the JSON copy or on a rejected write"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:199,204"
  - id: F023
    severity: concern
    category: sequencing
    summary: "The order of the start count, the token and the worktree is wrong in the design"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:96"
  - id: F024
    severity: concern
    category: sequencing
    summary: "The build order runs other people's code before the worker boundary exists"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:489-495"
  - id: F025
    severity: concern
    category: security
    summary: "Architecture: the worker boundary for a shared service"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:229-231"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F026
    severity: concern
    category: verification
    summary: "The walkthrough hands edits to \"you\", including a push to the scratch repository's default branch"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:402-410"
  - id: F027
    severity: concern
    category: integration
    summary: "The git credential helper for the app has no mechanism"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:182,186"
  - id: F028
    severity: concern
    category: proportionality
    summary: "Proportionality: edge-case prose repeats Test Cases"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:181-221"
  - id: F029
    severity: concern
    category: architecture-boundary
    summary: "The repository's settings file departs from the architecture's per-person configuration"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:123-132"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F030
    severity: concern
    category: architecture-boundary
    summary: "The roles change the worker's input set, the round record's owner and the watcher's scope"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:147-159"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F031
    severity: concern
    category: architecture-boundary
    summary: "`report` stops counting list outcomes, which the architecture's measure requires"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:206"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F032
    severity: concern
    category: existing-code
    summary: "Two files the component table marks as changes do not exist"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:74"
  - id: F033
    severity: concern
    category: security
    summary: "The host token has no stated boundary from the worktree's commands"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:182"
  - id: F034
    severity: concern
    category: under-specification
    summary: "A call does not carry the repository its token is for"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:181-182"
  - id: F035
    severity: concern
    category: contradiction
    summary: "The list worker keeps `bash`, while the design says it cannot write"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:197"
  - id: F036
    severity: concern
    category: under-specification
    summary: "The list answer's format and retry are not specified"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:213"
  - id: F037
    severity: concern
    category: under-specification
    summary: "Switching from `list` to `fix` starts rounds on reviews that were already listed"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:193"
  - id: F038
    severity: concern
    category: state-sequence
    summary: "`end` is not mode-aware, so a `list` or `off` pull request can be merged"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:243"
  - id: F039
    severity: concern
    category: state-sequence
    summary: "Two instances can handle the same pull request during a move, and nothing detects it"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:339"
  - id: F040
    severity: concern
    category: under-specification
    summary: "The daily-limit file has three different rules for \"missing\""
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:464"
  - id: F041
    severity: concern
    category: operator-walk
    summary: "A shared instance cannot be started as the walkthrough runs it"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:229"
  - id: F042
    severity: concern
    category: proportionality
    summary: "Proportionality: configuration that nothing requires"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:140"
  - id: F043
    severity: note
    category: accuracy
    summary: "The rate arithmetic counts requests; GitHub's GraphQL budget is points"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:192"
  - id: F044
    severity: note
    category: accuracy
    summary: "The placeholder `{operator}` remains in the walkthrough"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:386"
  - id: F045
    severity: note
    category: specification
    summary: "`[shared] default_model` is a third default"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:126"
  - id: F046
    severity: note
    category: sequencing
    summary: "Development order: the list uses instructions and model choice added later"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:489-491"
  - id: F047
    severity: note
    category: verification
    summary: "Test cases missing for less likely inputs"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:420-465"
  - id: F048
    severity: note
    category: architecture
    summary: "The architecture's exception for direct HTTPS needs widening"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:183-186"
  - id: F049
    severity: pass
    category: integration
    summary: "The named interfaces exist"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:65"
  - id: F050
    severity: pass
    category: accuracy
    summary: "The prerequisites and the lock file hold"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:59-60"
  - id: F051
    severity: pass
    category: accuracy
    summary: "The `request_review` claim holds"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:256"
  - id: F052
    severity: pass
    category: accuracy
    summary: "The toolchain and test-target claims hold"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:232"
  - id: F053
    severity: note
    category: unverified
    summary: "Dated claims about GitHub and Anthropic cannot be checked from this review"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:172-186"
  - id: F054
    severity: note
    category: under-specification
    summary: "Pagination and rate limits are counted in calls, and the listing is not paged"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:191-192"
  - id: F055
    severity: note
    category: error-handling
    summary: "Network failures in the `urllib` path have no status to name"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:185"
  - id: F056
    severity: note
    category: under-specification
    summary: "The repository-level \"missing file\" line has no memory key"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:242"
  - id: F057
    severity: note
    category: under-specification
    summary: "Bot logins need quoting in TOML tables"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:142"
  - id: F058
    severity: note
    category: operator-walk
    summary: "The walkthrough depends on a review workflow the design does not define"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:402"
  - id: F059
    severity: note
    category: edge-case
    summary: "A comment that is over the limit even with only links is unhandled"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:204"
  - id: F060
    severity: pass
    category: existing-code
    summary: "Claims about existing code that check out"
    location: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:60"
---

# Review: slice — slice 110

**Verdict:** FAIL
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 38 findings | $0.8358 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 38 findings | $0.6188 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 58 → 42 findings | $0.0070 |

## Findings

### [FAIL] RepositoryConfig cannot describe a list-only team file

D2 (lines 129-130) makes `checks` and `round_limit` needed only when some `respond` is `fix`. D3 (line 137-138) and Interfaces Required (line 66) say `resolve_settings` builds a `RepositoryConfig` that "stays the shape the round and the end rule read". The class requires `round_limit` (`Field(ge=1)`, no default), `checks` (`min_length=1`, no default) and `worker`. A file with only `reviewers`, which test line 430 expects to be valid, cannot produce a `RepositoryConfig` without inventing a check command and a round limit. Either make those fields optional for list-only sections (changing the class the design says it keeps), or state the values `resolve_settings` supplies and why nothing reads them.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "A list-only team file cannot produce the `RepositoryConfig` the design says it returns" (src/agent_pr_responder/config/repository_config.py:30-31)

D2 says `checks` and `round_limit` are needed only when some `respond` is `"fix"` (design L129-130). D3 says `resolve_settings` returns a `RepositoryConfig` that the round, checks and end rule read unchanged (L137-138). But `RepositoryConfig` requires `round_limit >= 1` and `checks` with `min_length=1`. The Test Case "Only reviewers → valid" (L430) therefore cannot be built as written. Resolving a list-only repository either fails validation or needs invented placeholder checks and a round limit. The design has to pick one: make both fields optional for list-only settings, which changes the round, checks and end code it says stay the same, or name the placeholder values and where they come from.

### [FAIL] The watcher's line change contradicts the one-person "unchanged" criterion

D11 says "The watcher's lines gain the author and the mode" with no limit to shared instances. Overview line 21 says a one-person instance "keeps working exactly as it does", and walkthrough step 1 (line 392) expects the one-person config to print "the lines it printed before". The existing tests pin the current text: `tests/test_watcher.py:81-248` (e.g. `run: round 1 will be closed as crashed`, `no round: no review is due`) and `tests/test_cli_watch.py:121,132`. Both cannot hold. Either limit the new format to shared instances or change the criterion and those tests.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The one-person walkthrough promises unchanged lines, but D11 changes every line" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:236-241)

D11 says the watcher's lines "gain the author and the mode" (L236-241). Walkthrough step 1 says one person's `watch --once --dry-run` "prints the lines it printed before" (L392). `docs/container.md:155` documents the `run:` and `no round:` lines, and about 20 test lines reference the labels or the `watching` line (watch/line_labels.py:8-16; tests/test_watcher.py, test_watcher_failures.py, test_watch_loop.py, test_cli_watch.py, test_watcher_end.py). Decide whether one person's lines change, and list the tests and docs that change with them.

### [CONCERN] The component table omits modules the decisions change

These modules carry the operator, the git identity or the watch startup, and D4, D5 or D10 change them:
- `src/agent_pr_responder/round/run_round.py:76,81,98` reads the git identity first and passes `context.operator` to the refusal and to `answered_review`.
- `round/record_writer.py:19` passes `context.operator`.
- `end/end_pull_request.py:86` passes `context.operator` to `check_loop_ended`; only that module is listed.
- `workspace/read_commit_identity.py` reads `git config --global user.name/email`, and `Workspace.read_commit_identity` (`workspace/workspace.py:124-130`) exposes it. D5 says app commits do not read git's configuration, so this module and its callers (`round/real_run.py`, `round/answer_in_worktree.py`) need a change.
- `watch/watch_loop.py:64-67` refuses a file with no `repositories` entries, and `watch/watcher.py:86,200-206` uses `config.repositories` to list and announce.
- `host/app_token.py` is in the table without "(new)" (line 78); the file does not exist in `src/`.
- `tests/support/recording_host.py` and `tests/support/pull_request_hosts.py` implement `HostPort` and need the new reads.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Modules the design changes are missing from its component table" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:72-84)

The table leaves out code that D4, D5 or D10 change: `round/run_round.py:81,98`, `round/record_writer.py:19` and `end/end_pull_request.py:86`, which pass `context.operator` on; `workspace/read_commit_identity.py:40`, which reads the operator's git identity that D5 replaces (L186); `worker_user/check_isolation.py` and `worker_user/resolve.py`, where the startup check and the worker user live (L227); `workspace/workspace_paths.py`, which must hold the job-home path (L107); and the HostPort test doubles `tests/support/recording_host.py` and `tests/support/pull_request_hosts.py`, which need the new read.

### [CONCERN] The model credential reaches setup and check commands today, and D10 names no mechanism to stop it

D10 (line 229) and criterion 373 say `model_env` does not reach setup and check commands. There is one environment: `Workspace._isolated_env` (`workspace/workspace.py:173-180`) builds `Worktree.env`, which `round/run_command.py:42` uses for setup, own review and checks, and `worker/process_worker.py:40` uses for the worker. `COPIED_NAMES` already copies `CLAUDE_CODE_OAUTH_TOKEN` into that environment, so setup and checks see the model sign-in today, and `tests/test_isolated_env.py:130-133` pins it. Say how a call chooses its environment (e.g. `Worktree.run` takes the names to pass), take the token out of the shared copy, and name the tests that change. `docs/container.md:191-194` says the worker cannot see any token, which shared mode also changes.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The model credential reaches setup and check commands today, and the existing tests pin that" (src/agent_pr_responder/workspace/build_isolated_env.py:29)

`CLAUDE_CODE_OAUTH_TOKEN` is copied into the one environment that every worktree command uses (build_isolated_env.py:29), so setup and checks get it now. D10 requires `model_env` to reach the worker and the own review only (design L229), which needs a second environment builder. `tests/test_isolated_env.py:42-50` pins the exact key set of that one environment, `:130-133` asserts the model token reaches it, and `tests/test_process_worker.py:63` asserts the worker's environment equals `build_isolated_env`'s output. The design lists none of these as tests to change.

### [CONCERN] The worker-user refusal runs before the config is read

Lines 226-227 say a shared instance refuses to start without a worker user, and the key file is covered by the same startup check. `_round_workspace` runs before any config is loaded (its docstring, lines 235-236; called at `cli.py:129` and `cli.py:207`). `resolve_worker_user` returns None for a non-root user with the variable unset (`src/agent_pr_responder/worker_user/resolve.py:29-35`), so a shared file on a non-root host starts with no worker user and no refusal. The key path is in the config, so it can be checked only after load. Put config load and the `[shared]` decision before the worker-user and isolation checks, and say that the key-file check reruns when its path changes. Test lines 425-426 depend on this order.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The startup check cannot learn the key file's path in the order the design needs" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:227)

D10 says the startup check "also covers the key file, and is made again when its path changes" (L227). The hidden list is built from the environment and the config path before any file is read (src/agent_pr_responder/cli.py:241-243), while the watcher loads the configuration on every poll (watch/watcher.py:76). The design does not say when the key path is read, what re-runs the check when it changes, or what happens when the path changes between polls. Slice 109 hit the same ordering problem and settled it (109 L255).

### [CONCERN] `report` needs a listing the design does not name

Line 381 requires `report` on a shared instance to count round records on every author's pull requests. `src/agent_pr_responder/measure.py:133` calls `list_pull_requests(..., operator.login)`, which searches `author:` (`src/agent_pr_responder/host/github_authored_pull_requests.py:39`). D6 (lines 189-193) names only a read of open pull requests. `report` also needs merged and closed ones: `measure.py:36-54` classifies by the pull request's state. Name a read over every author and every state, with its paging bound.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The new GitHub read lists open pull requests only, but `report` needs every state and every author" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:79)

L79 and D6 (L190) add a read that "lists a repository's open pull requests." `collect_measure` lists every state for each author (measure.py:133), and `classify_ending` depends on closed and merged states (measure.py:52-54). Success criterion L381 needs every author's pull requests in every state. The design should name the state filter and the author set for the new read, or say it reuses `list_pull_requests`.

### [CONCERN] "Tests unchanged" does not hold for the planned changes

Line 479 and development step 1 (line 486) say one person's behavior and tests stay unchanged, so the existing tests prove it. D4 removes `Operator`, which 13 test files and support modules construct or set through `operator=` (e.g. `tests/support/dry_rounds.py:35`, `tests/support/end_rounds.py:85`, `tests/test_decide_watch.py:82`). D5 changes the `GitHubHost` constructor (`src/agent_pr_responder/host/github.py:86`, used by more than a dozen test files) and `Workspace`'s arguments. D10 changes the exact-key test in `tests/test_isolated_env.py:42-50` and the `HOME` assertion at line 89. The design does not list these edits, so its proof claim is overstated.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: ""Tests unchanged" is not true for the `Operator` and `GitHubHost` changes" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:486)

The Development Approach promises "one person's behavior and tests unchanged" (L486). There are 16 `Operator(` constructions in 13 test files and 26 `GitHubHost(` constructions in 14 test files, plus five in `cli.py` (cli.py:105, 130, 169, 183, 210). L78 gives `GitHubHost` its credentials instead of the process environment. If the constructor's signature changes, all of these break. The design should say the new parameter defaults to the process environment, and list the test files that change.

### [CONCERN] The shared file's repository key has two parts

The example `[shared.repositories."<OWNER>/<REPOSITORY>"]` has two parts. The existing key rule requires three (`src/agent_pr_responder/config/config.py:61-63`, `KEY_PARTS = 3`), and line 332 uses `host/owner/name`. D1 says an instance serves one host (line 116), but the design does not say whether the key carries the host or the host comes from `[app]`. As written the example fails the existing validation.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The shared repository key has two forms, and the existing code reads one of them wrongly" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:289-291)

`[shared.repositories."<OWNER>/<REPOSITORY>"]` has two parts, but the existing validator requires `host/owner/name` (src/agent_pr_responder/config/config.py:61-63). `_repositories_by_host` splits on the first `/` (src/agent_pr_responder/watch/watcher.py:204), so a two-part key would name the owner as the host. The work-starts example (L332) uses `host/owner/name`. Choose one form and say how the shared table is validated.

### [CONCERN] Walkthrough step 2 cannot run as written

Step 2 runs `check-settings docs/team-settings.example.toml` and expects exit 0. No criterion creates that file: line 375 lists `shared-instance.md`, `team-settings.md` and `list-with-your-agent.md`. The API example at lines 309-316 uses `[people.<LOGIN>]`, and `<` is not allowed in a TOML bare key, so the file cannot parse even with placeholders. Add a valid example, with real values, to the documentation criteria.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The walkthrough runs a file the design does not deliver" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:396)

Step 2 runs `check-settings docs/team-settings.example.toml` (L396). That file is not in the technical scope, the component table or the documentation list (L375 names three other docs). The step cannot run until the file exists. Add it to the deliverables.

### [CONCERN] New I/O paths have no failure handling beyond "missing or invalid"

The new reads and writes are the per-repository GraphQL read (line 90), `GET /users/{slug}[bot]` for the commit address (line 186), the `work-starts.json` write before each job (line 219), the job-home removal (line 107) and the list comment write (line 204). Only the settings file's "missing or invalid" case (line 91) and the token's 502 (line 461) have a stated outcome. A 502 or timeout on the listing, a failed starts-file write and a failed comment write each need one: fail the repository's poll and go on, or stop the job. A failed starts-file write must stop the job before it starts.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "A failed list comment write has no handling, and the comment is not found by a stated rule" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:198-202)

D7 handles a worker failure (L202) but not a failed create or update of the comment after the model has run. Nothing is recorded, so the pull request stays due and the next poll calls the model again, each start counted against `daily_jobs` (L96, L218). Nor does the design say how the comment is found: "found as for a round" (L201) is defined for round records, not for a comment. The design should name the match (the marker and the writer's login) and say what a failed write does.

### [CONCERN] A started record in a list or off pull request is never closed

Data flow step 4 closes a crashed round only for `fix`. `list` decides only "a list that is due, or nothing", and `off` is skipped (step 3). Test line 454 says a change from `fix` to `list` during a started round leaves the record "closed as crashed after its age, and the list goes on", which step 4 does not do. The record then stays `started` until the author moves back to `fix`. Make the crashed-round check run in every mode (closing a record needs no model call) and say so in step 4.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "A round left `started` under `list` or `off` is never closed" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:92)

A round record left `started` by a killed run is closed by the crashed-round check, which `decide_watch` runs for every pull request (src/agent_pr_responder/watch/decide_watch.py:31-38). The data flow skips `off` pull requests before any check (L92) and gives `list` only "a list that is due, or nothing" (L95). The Test Case at L454 expects a `list` pull request's crashed record to be closed, which the data flow never does. An `off` pull request keeps its `started` record until the person sets `fix` again, and the design does not say so. Name the step for both modes.

### [CONCERN] Architecture: one person per instance and per-person configuration

The architecture says "One person per instance ... Serving several people means one instance each" and that this "is the only mode this architecture designs" (lines 94-95). Subsystem 2 has "One file per person" (line 32), and Authority (line 51) fixes the repositories, reviewers, commands and merge rule in that person's file. Subsystem 8 and Data Flow step 4 name the operator's pull requests, threads and record (lines 39-40, 58). D1, D2 and D4 move to one instance for a team, with the team's settings in the repository and the roles split. The PM's slice plan entry asks for this (20261229), and criterion 379 says the architecture will be edited. Name the architecture sections here and edit them before the code is built.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "One-person-per-instance is reversed without the architecture changing" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:113-119)

The architecture says "One person per instance… Serving several people means one instance each" and "That is the only mode this architecture designs" (arch L94-95). It also says a container image runs the watcher "for one person" (arch L97), and that the corporate shared service "needs its own design" (arch L96). D1 and the Value section (L28-29) add a shared mode for a team on one machine. The Overview says the single-person instance "keeps working exactly as it does" and does not name the departure. The slice plan does assign this slice (100-slices L25), so the architecture is the document that has to change first. The design should name the architecture sentences it revises (arch L40, L94-97), not leave that to "edited with this design" (L379).

### [CONCERN] Integration contracts with slices 109 and 111 do not match this design

Line 345 says 109's `review` table "belongs in the team's file". D1 (line 117) keeps the day's limits in the service file, and 109's design puts `review.daily_limit` in the service config's repository section (`project-documents/user/slices/109-slice.start-squadron-reviews.md:284-294`). Line 345 also gives 109 `work-starts.json` for its attempts, but 109 keeps `review-attempts.json` with a result field (109 lines 306-312), which `work-starts.json` lacks. 109 names its app section `[apps."<HOST>"]` (109 lines 278-282); 110 uses `[app]`. Line 346 says 111 gets "one function that runs a job for one pull request", which no row of the component table names. Settle where the limits live, name the function and its module, and align 109's contract.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Moving the daily review limit into the team's file contradicts D1 and the slice plan" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:345)

D1 says `[shared]` holds "the day's limits" and "a team cannot change these" (L117). The slice plan says the service's file on the server "says… how much work a day" (100-slices L25). L345 says slice 109's `review` table "belongs in the team's file." Slice 109's `review` table holds `daily_limit` (109 L284-290), so a team could raise its own review limit. Keep the limit in `[shared]`, or change D1 and the plan.

Also raised in run 2: "This slice's app and token contract conflicts with slice 109's design" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:187)

Slice 109 defines `[apps."host"]` per host (109 L231), `host/app_token.py` as new (109 L77), a one-minute token with `issues: read` (109 L232), and `review-attempts.json` (109 L306). This design defines `[app]` (L36, L270-274), changes `host/app_token.py` (L78), reads `checks` and `statuses` (L174), and asks 109 to use `work-starts.json` as its form (L345). The plan says 109 comes after 110 (100-slices L27), so 109's design needs its own revision before it is built. The design should list those edits, not only say they will happen.

### [CONCERN] The future-work entry the design says it added is not in the plan

Line 50 says asking for work from a pull request is "Added to the slice plan's future work." `project-documents/user/architecture/100-slices.review-loop.md` lines 48-50 list only the Amoeba room and slice 107. Add the entry to the plan, or drop the sentence.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The design says a request is in the slice plan's future work, and it is not" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:50)

L50 says the comment-or-label request was "Added to the slice plan's future work." The plan's Future Work section (100-slices.review-loop.md) lists only the Amoeba room and slice 107. Add the entry, or remove the claim.

### [CONCERN] Proportionality: D12 and D13 restate other material

D12 repeats the reasoning and the quoted terms of the reference (`project-documents/user/reference/010-reference.agent-system.md:106-110`). Line 250 says Bedrock, Vertex, Foundry and Entra are "configured the same way", which line 251 admits is untested. D13 repeats slice 102's behavior: `request_review` already fails on an unrecorded request (`src/agent_pr_responder/host/github.py:226-245`), and the branch-rule read exists (`host/github_rules.py`). Cut D12 to the decision, the key path and a pointer to the reference, and cut D13 to its one operator instruction.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Proportionality: policy and billing prose belongs in the docs" (project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md:246-258)

D12 quotes Anthropic's terms, compares Enterprise seats, and says Bedrock, Vertex AI, Foundry and Entra "are configured the same way" (L248-250). The design says only the key is tested (L251), so the other providers are untested claims. D13 restates the architecture's Copilot risk and the `gh` behaviour that `request_review` already handles (L253-258; host/github.py:238-245). Cut both to a pointer in `docs/shared-instance.md`. Keep the decisions that `model_env` carries the provider's names (L229) and that the Copilot rule is the required setting (L255).

### [CONCERN] The push-permission check would refuse every shared round and end

Line 180 says `viewerPermission` is null for an app and "so it is not used in shared mode". But `check_pull_request` refuses any pull request whose `viewer_permission` is not ADMIN, MAINTAIN or WRITE (lines 92-100). It is called from `check_round_can_start` (line 56) and from `end/check_loop_ended.py:39`, so as written every shared round and every end-rule run on another person's pull request is refused, which breaks success criterion line 359. The design must say that the token's grant replaces this check in shared mode, and add a test row: a shared pull request with a null permission proceeds. The one-person refusal in `tests/test_round_refusals.py:128-133` must stay.

Reviewer: haiku-xhigh, run 1

### [CONCERN] No read path for a single pull request's settings

D6 reads the settings file once per repository in the watcher's poll (line 191). `respond`, `findings`, `end` and `review` take only a URL. `read_round_context(url, config_path, host)` (`src/agent_pr_responder/review_state.py:24-44`) loads the config and calls `lookup_repository` locally, and `run_round` does the same (`round/run_round.py:77`). `cli.py:105,169,183` builds `GitHubHost` from the process environment, not from the app. `resolve_settings` is "no I/O" (line 75). The design does not say how a single-pull-request command gets the team file, which mode applies to `respond <url>` (line 243 says it follows the author's mode), or what `findings` prints when the file is missing.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The new author type and port fields need a default decision

Line 79 adds the author's type to pull requests, comments, reviews and thread comments. `Author` has only `login` (`src/agent_pr_responder/host/github_responses/author.py:11`). The design does not say whether the port fields have defaults. There are 27 direct constructions of `PullRequest`, `PullRequestComment`, `SubmittedReview` and `ThreadComment` in 17 test files (e.g. `tests/support/round_helpers.py`, `tests/test_findings.py`), and they break if the new field is required. Slice 109 (line 84) gives its new fields defaults for this reason; 110 should say the same.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The Value says teammates install nothing, but check-settings has them run the tool

Line 27 says "Nobody else installs or runs anything." D2 (line 132) has the team run `check-settings` before merging, and D11 (line 244) says a team learns of a broken file from it. `check-settings` is not in the slice plan's entry for 110. Limit it to the administrator and let the log tell the team, change the Value, or cut the command.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The Value promises a teammate with no file the defaults; the data flow says nothing runs

Line 27: "A teammate's whole setup is a few lines in a file in their repository, or none." Line 91 and test line 437 say a missing file means nothing runs in that repository and the poll is marked failed. `cli.py:218-219` then exits 1 on each `watch --once` while such a repository is listed. Decide whether a missing file means the defaults (`list`, no merge) or nothing, and change the Value or the data flow to match.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A killed list run leaves nothing to stop the next poll

A list writes its comment only at the end. A failure is recorded in that comment (line 202), but a killed run, or a crash between the model call and the post, leaves no record. The next poll sees the review unnamed and runs the list again. D9 bounds the spend (line 218), so one review can take up to `daily_jobs` model calls. Say what a killed list leaves, and treat a start with no result as a failed list, as slice 109 D4 does for its attempts.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The 65,536-character limit is not enforced on the JSON copy or on a rejected write

Line 199 says the JSON block has "the same content", and line 204 trims only the explanations of dropped findings. The JSON copy repeats those explanations, so trimming the checklist alone leaves the comment over the limit. A write GitHub rejects for length creates no comment, so nothing records the failure and the next poll tries again. Trim both copies (or drop explanations from the JSON), and say what happens when the write still fails.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The order of the start count, the token and the worktree is wrong in the design

Line 96 counts a start "before a round or a list starts", and line 219 says "before the worktree is made". Line 461 says a 502 on a token request counts no start. In `Workspace.open_worktree` the credential is needed by `refresh_clone`, which runs inside the worktree setup after the lock and marker (`src/agent_pr_responder/workspace/workspace.py:149-162`). A count taken first therefore counts a start that never ran. Specify: credential, then count, then worktree. Also say whether a manual `respond` (line 220 mentions only due jobs) counts toward `daily_jobs`.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The build order runs other people's code before the worker boundary exists

Development step 4 makes rounds and merges on everyone's pull requests usable, and line 495 calls the instance useful after step 4. The second user, the job home and the refusal without a worker user (D10, lines 226-228) are step 7. Between steps 4 and 7 the shared pass runs other people's code with the operator's sign-ins reachable. Move the refusal, the second user and the job home before the shared pass, or have the shared pass refuse to run until step 7.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Architecture: the worker boundary for a shared service

Authority (architecture line 47) says "In the container the worker runs as a second OS user that cannot read the sign-ins ... A shared service must have that boundary." Identity (line 94) counts "the model credentials" among the sign-ins. D10 (line 231) accepts that the worker, running a pull request's code, can read the model credential, and defers the fix to slice 111. The slice plan limits 110 to one team that trusts its members, so the PM accepted the risk. The architecture's exception still has to be written, with its condition, before the code is built. `docs/container.md:191-197` also describes the opposite.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The walkthrough hands edits to "you", including a push to the scratch repository's default branch

Steps 5 to 7 ask "your login" to edit the default-branch settings file (lines 406, 408) and the service file (line 410). The default-branch change is a push to `main` of the scratch repository, so name who makes it: the agent can make the commit with `git` once the PM authorizes that push, or merge a pull request in the scratch repository. Give the service-file edit as a command. Step 3 also relies on "the repository's review workflow" and a reviewer login, and the design names neither.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The git credential helper for the app has no mechanism

Line 182 says `gh` is git's credential helper, and line 186 says git's own configuration is not read. Clone, fetch and push run git with `parent_env` (`src/agent_pr_responder/workspace/refresh_clone.py:44-51`, `workspace/worktree.py:140-146`), which in shared mode holds root's git configuration and no helper, so a private clone or fetch has no credential. Name the mechanism, as slice 109 D6 does (`GIT_CONFIG_COUNT` with `credential.helper`), and say which environment each git call gets.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Proportionality: edge-case prose repeats Test Cases

Several decisions are also one-line test cases: a merge without `merge_method` (line 128, test line 432); the ten-minute refresh (181, test 459); the viewer check (184, test 458); the 4,000-character limit (211, test 439); the unreadable starts file (221, test 464); and the list's due and failure rules (201-202, tests 449-452). Cut each sentence to its decision and let the test line carry the case. That is part of the 501 lines the design needs for a slice rated 5/5.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The repository's settings file departs from the architecture's per-person configuration

Architecture L32 and L51 say configuration is one file per person in `~/.config/agent-pr-responder/`, and that it fixes the repositories, reviewers, commands, round limit and whether the agent may merge. D2 moves reviewers, checks, merge, model and instructions into `.github/agent-pr-responder.toml` on the default branch (L123-127), and the API block adds a server file (L264-292). The design needs to say which file the architecture's configuration section means in shared mode. As written, arch L51 is false for the shared instance.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The roles change the worker's input set, the round record's owner and the watcher's scope

Architecture L27 defines a finding by the operator's login. L37 limits what reaches the worker to reviewers, the operator, and the login that posts the repository's reviews. L39 says the round record is "owned by the operator". L40 says the watcher "fixes only the operator's own". D4 adds the pull request's owner to the trusted set (L153) and to the answered rule (L154), and moves ownership to the writer (L151). For one person these are identical. For shared mode the architecture's rules are replaced, and the design should name the sentences it changes.

Reviewer: haiku-xhigh, run 2

### [CONCERN] `report` stops counting list outcomes, which the architecture's measure requires

Architecture L82 says "every round ends in a record… so the count is complete and does not depend on any machine's files." D7 makes `list` write no round record and says `report` "does not count listed pull requests." With the default `respond = "list"` (L126, L306-307), most pull requests in a shared instance fall outside the measure, so the measure stops meaning "share of reviewed pull requests that reached a person." Either list outcomes need a countable record on the host, or the architecture's measure definition has to change, and the design should say so.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Two files the component table marks as changes do not exist

`config/app_config.py` (L74) and `host/app_token.py` (L78) are listed as "Change", but neither exists under `src/agent_pr_responder/config/` or `src/agent_pr_responder/host/`. Only `config/shared_config.py` is marked "(new)". `host/app_token.py` is also a new file in slice 109 (109 L77). The table should mark both as new, or drop them.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The host token has no stated boundary from the worktree's commands

The architecture says the worker's process holds no host credential and has no token variable (arch L24, L37, L47). D5 says `gh` and `git` get `GH_TOKEN` "in their own environment" (L182), and L83 says `build_isolated_env` gets "credentials for the network calls." Today one environment serves every command in the worktree (src/agent_pr_responder/workspace/workspace.py:173-180). `Worktree.run` uses it for the worker, setup, checks and the own review (worktree.py:80-87; round/run_command.py:42; worker/process_worker.py:40). The Risk section (L471) says the reach is "that repository's checkout and the model credential," which holds only if the token stays out of that environment. With `contents: write` the token can push and merge (L179), so a check's test code that reads it would reach the default branch. The design should state that the worker, setup, checks and own review never get `GH_TOKEN`, and that only `Worktree.push`, `refresh_clone` and the host calls do.

Reviewer: haiku-xhigh, run 2

### [CONCERN] A call does not carry the repository its token is for

D5 says `HostCredentials` gives "the environment for one call," and that `GitHubHost`, `refresh_clone` and `Worktree.push` ask it each time (L181). The calls do not carry a repository. `gh_env()` takes no arguments (src/agent_pr_responder/host/gh_calls.py:42-44), and `read_call(runner, argv, read_name, model)` (gh_calls.py:47-49) and `_mutate` take none either. `GitHubHost` is one per process, but the tokens are one per repository (D5, and integration point L346). The design has to say how a call names the repository whose token it needs.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The list worker keeps `bash`, while the design says it cannot write

The worker's tools are `read_file, list_files, grep, write_file, edit_file, bash` (src/agent_pr_responder/worker/child.py:38-40), with no read-only set. The worker's instructions tell it to edit files (worker/prompt.py:13-23). D7 says `list` runs "with tools that only read files" (L197), and D8 says read-only "is enforced by the tools given" (L213). Only `read_file`, `list_files` and `grep` read. `bash` writes and runs whatever the worker user can run, and the design's only check is that the worktree did not change. The design should name a read-only tool set and a list-specific instruction.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The list answer's format and retry are not specified

D8 says the answer's format "is checked as before" (L213). Before, the worker answers `fixed`, `rejected` or needs a person, each with a reply (arch L37; worker/prompt.py:138-149). D7 gives `real`, `not_real` and `needs_person`, with an explanation and a suggestion (L197, L199, and the JSON at L322-327). The design does not say whether `list_answer.py` (L81) reuses `WorkerAnswer` or has its own schema, or whether a malformed list answer gets the one retry a round gets. The Test Case "The answer is not valid twice → the same" (L452) assumes that retry.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Switching from `list` to `fix` starts rounds on reviews that were already listed

D6 says a change from `list` to `fix` "makes a round due on open pull requests whose latest review no round has answered" (L193). A `list` pull request has no round record, so every unanswered review on every open pull request becomes due at once, each push going to someone else's branch. Only `daily_jobs` limits it. This is normal use, since changing a setting is ordinary. The first due review should be limited to those submitted after the review the list comment names, or after the setting took effect, and a Test Case line should say so.

Reviewer: haiku-xhigh, run 2

### [CONCERN] `end` is not mode-aware, so a `list` or `off` pull request can be merged

D7 says nothing is merged in `list`, "whatever merge says" (L205). Success criterion L360 says `off` "does nothing." But `end` works "on the server as the app" with no mode check (L243), and the watcher calls `end_pull_request` for any pull request with no due round (src/agent_pr_responder/watch/watcher.py:162-169). `end_pull_request` merges where a merge method is set (end/end_pull_request.py:138-141). A `list` pull request whose record is finished, after a switch from `fix`, can therefore be merged by `end` or by the watcher. Make `end` refuse `list` and `off`, and add a Test Case.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Two instances can handle the same pull request during a move, and nothing detects it

Migration says to stop the one-person instance first (L339), but nothing enforces it. Each instance reads only its own writer's round record (D4, L151), so a `started` record written by one is invisible to the other. Architecture L111 relies on a started record to stop a second run, and that does not work across writers. Both instances would reply and possibly push. The design should make the stop a checked precondition, or state the collision as unhandled and say how to avoid it.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The daily-limit file has three different rules for "missing"

The state table says a lost file means "the day's count starts again" (L106). The Test Case says "The starts file is missing → no starts" (L464), which can be read as "no job starts." D9 defines only the unreadable case (L221). A first run has no file, so this is normal use. The Test Case should read "missing → zero starts; a job runs."

Reviewer: haiku-xhigh, run 2

### [CONCERN] A shared instance cannot be started as the walkthrough runs it

The container start passes only `$CONFIG`, two volumes and no environment (docs/container.md:138-146). D10 requires the `model_env` names to be set, or startup fails (L229), and the key must be readable by root and not by the worker (L227). The design gives no step that passes the model variables into the container or mounts the key. The walkthrough runs `watch --once` in the container (L402-418) without either. The design should add both steps, naming the `docker run` option or env file and the mount, to `docs/shared-instance.md` and to the walkthrough.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Proportionality: configuration that nothing requires

`models`, the per-repository narrowing (L140 and L291), has no requirement in the slice plan and no Test Case. `round_limit` "at most 5" (L130) is a new bound with no Test Case, and the existing code requires only `ge=1` (repository_config.py:30). `default_model` (L277) appears in the API block and in a Test Case (L424), but no decision says what it is for. Cut `models`, or give it a Test Case. State what `default_model` does.

Reviewer: haiku-xhigh, run 2

### [NOTE] The rate arithmetic counts requests; GitHub's GraphQL budget is points

The estimate of about 1,900 calls an hour counts requests. The GraphQL allowance is a point budget that depends on how many nodes each query asks for, so the estimate does not show headroom. Measure the listing's and the reads' point cost on the scratch repository before relying on the 5,000 figure.

Reviewer: haiku-xhigh, run 1

### [NOTE] The placeholder `{operator}` remains in the walkthrough

D4 removes the operator concept for shared instances, but the walkthrough names the scratch repository with `{operator}`. Keep it only where the one-person steps need it.

Reviewer: haiku-xhigh, run 1

### [NOTE] `[shared] default_model` is a third default

Line 126 says the two defaults, `respond` and `merge`, are "the only defaults". A person who sets no `model` gets `default_model` from `[shared]` (line 277). State that default, or say it belongs to the service.

Reviewer: haiku-xhigh, run 1

### [NOTE] Development order: the list uses instructions and model choice added later

D7 (line 197) and D8 (line 212) put the person's model and instructions into a list's prompt, but they come in step 6, after the list in step 5. Build the model and instructions first, or describe the list's first version as using the service's default model.

Reviewer: haiku-xhigh, run 1

### [NOTE] Test cases missing for less likely inputs

No line covers `round_limit` above 5, `daily_jobs` of zero, a `[shared.repositories]` key on a host other than `[app] host`, or a `models` list that narrows the offered models. None is normal use, so these are notes, each a one-line test case.

Reviewer: haiku-xhigh, run 1

### [NOTE] The architecture's exception for direct HTTPS needs widening

The architecture allows direct HTTPS only for getting an app's token (architecture lines 33 and 87). This design also uses `urllib` for the installation lookup and the `GET /users/{slug}[bot]` read, which are not token calls. Include them in the architecture edit that criterion 379 already requires.

Reviewer: haiku-xhigh, run 1

### [PASS] The named interfaces exist

`HostPort`, `GitHubHost`, `Workspace`, `Worktree`, `ProcessWorker`, `Watcher`, `run_round`, `end_pull_request` and `collect_measure` exist at the named paths. `RepositoryConfig` is in `src/agent_pr_responder/config/repository_config.py`.

Reviewer: haiku-xhigh, run 1

### [PASS] The prerequisites and the lock file hold

Slices 103, 104, 105 and 108 are marked complete in the slice plan. `pyjwt[crypto]` and `cryptography` are in `uv.lock`, pulled in through `mcp`, which `squadron-ai` depends on, so "already in uv.lock through Squadron" holds transitively.

Reviewer: haiku-xhigh, run 1

### [PASS] The `request_review` claim holds

`GitHubHost.request_review` raises `HostWriteError` when GitHub records no new review request after `gh` exits 0 (`src/agent_pr_responder/host/github.py:237-245`), as D13 says.

Reviewer: haiku-xhigh, run 1

### [PASS] The toolchain and test-target claims hold

`docs/container.md` section 8, "Adding a toolchain", exists, and the Dockerfile has the `test` stage that walkthrough step 8 builds (`Dockerfile:68`).

Reviewer: haiku-xhigh, run 1

### [NOTE] Dated claims about GitHub and Anthropic cannot be checked from this review

The permission results (L179-180), the noreply address for `ghe.com` hosts (L186), the GraphQL `HEAD:` expression (L191) and the terms quote (L248) are dated 20261229. They cannot be reproduced here. Verification step 9 (L418) is where they get checked, so the design should not rely on the stated results.

Reviewer: haiku-xhigh, run 2

### [NOTE] Pagination and rate limits are counted in calls, and the listing is not paged

`read_pages` pages at 100 and stops after ten pages (src/agent_pr_responder/host/gh_calls.py:26, 100-117). L90 says one query returns the open pull requests, and L192 compares calls with 5,000 an hour. A repository with more than 100 open pull requests needs the paged read. GitHub's GraphQL limit is counted in points, not calls. Name the page size and the bound.

Reviewer: haiku-xhigh, run 2

### [NOTE] Network failures in the `urllib` path have no status to name

L185 says a failure "names the call and the status." A timeout or dropped connection has no status. Say what the message contains in that case, and whether repeated secondary-rate-limit responses are retried or left to the next poll.

Reviewer: haiku-xhigh, run 2

### [NOTE] The repository-level "missing file" line has no memory key

`Watcher._printed` is keyed by pull request URL (src/agent_pr_responder/watch/watcher.py:62, 182-188). L242 needs the line printed "when it changes" per repository, so it needs a key for the repository. Name it.

Reviewer: haiku-xhigh, run 2

### [NOTE] Bot logins need quoting in TOML tables

A bot's `[people]` table must be written `[people."dependabot[bot]"]`, because brackets are not bare-key characters (L124, L142). The Test Case at L445 needs that form.

Reviewer: haiku-xhigh, run 2

### [NOTE] The walkthrough depends on a review workflow the design does not define

Step 3 relies on "the repository's `review` workflow" commenting on the scratch pull request. This slice does not define that workflow, which comes from slice 109 or the scratch repository. Name where it comes from.

Reviewer: haiku-xhigh, run 2

### [NOTE] A comment that is over the limit even with only links is unhandled

D7 shortens explanations and keeps the links, but does not say what happens when the links and headings alone exceed GitHub's 65,536-character limit. A Test Case line would settle it, for example: the comment says so and lists the links only.

Reviewer: haiku-xhigh, run 2

### [PASS] Claims about existing code that check out

`pyjwt` (uv.lock:795) and `cryptography` are in `uv.lock`. `viewerPermission` is read today (src/agent_pr_responder/host/github_mapping.py:45), and `isCrossRepository` is in the pull-request query (host/github_queries.py:12). `request_review` already fails on an unrecorded review request (host/github.py:238-245). Squadron is imported in `src/` only in `worker/child.py`, inside functions (child.py:29-30, 56-58, 76-86).

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 46154 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 138
- Tokens — prompt / cached / cache write / completion / reasoning: 7533521 / 7000418 / 533005 / 348415 / not computed
- Duration: 1446.4 s
- Cost: $1.46
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
