---
docType: review
layer: project
reviewType: slice
slice: start-squadron-reviews
targetKind: slice
rulesSource: project
conventionsSource: none
projectRules: []
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/slices/109-slice.start-squadron-reviews.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261229
dateUpdated: 20261229
reviewedSha: 8d167109ec2aee7485c90811731566d4051032e2
reviewedBlob: ec23704d834e0d51a87de9616e9dc088947d9dac
reviewedBlobCurrent: true
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 112
injected:
  - key: input
    path: "project-documents/user/slices/109-slice.start-squadron-reviews.md"
    chars: 34833
    sha256: 46e93facbbd3aa1cbaf139af5f2af1fa60d7ecb5e03d3fa508f4d3c0a15a5672
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 17809
    sha256: 2390dea9f89f0eee56624e429396c1408179510d1c8d780cfe61c8bb09cdf90a
    whole: true
filesRead:
  - "src/agent_review/config/load.py"
  - "src/agent_review/config/config.py"
  - "src/agent_review/config/repository_config.py"
  - "src/agent_review/squadron_marker.py"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "src/agent_review/host/gh_calls.py"
  - "src/agent_review/host/github.py"
  - "src/agent_review/process/gh_environment.py"
  - "src/agent_review/workspace/build_isolated_env.py"
  - "src/agent_review/workspace/refresh_clone.py"
  - "src/agent_review/round/answered_review.py"
  - "src/agent_review/findings/select.py"
  - "src/agent_review/findings/finding_selection.py"
  - "src/agent_review/end/decide_end.py"
  - "src/agent_review/round_context.py"
  - "src/agent_review/review_state.py"
  - "src/agent_review/host/port/submitted_review.py"
  - "src/agent_review/logins.py"
  - "src/agent_review/host/github_mapping.py"
  - "src/agent_review/host/github_responses/comment_node.py"
  - "src/agent_review/host/github_responses/review_node.py"
  - "src/agent_review/host/github_responses/author.py"
  - "src/agent_review/watch/decide_watch.py"
  - "src/agent_review/watch/watcher.py"
  - "src/agent_review/round/check_unattended_round.py"
  - "src/agent_review/watch/line_labels.py"
  - "src/agent_review/round/run_round.py"
  - "src/agent_review/round/short_runs.py"
  - "src/agent_review/round_record/round.py"
  - "src/agent_review/round/record_facts.py"
  - "src/agent_review/round/review_request.py"
  - "src/agent_review/round/answer_in_worktree.py"
  - "src/agent_review/workspace/workspace.py"
  - "src/agent_review/workspace/workspace_paths.py"
  - "src/agent_review/workspace/run_lock.py"
  - "src/agent_review/worker/child.py"
  - "src/agent_review/worker/process_worker.py"
  - "src/agent_review/cli.py"
  - "src/agent_review/worker_user/resolve.py"
  - "src/agent_review/worker_user/end_processes.py"
  - "src/agent_review/process/__init__.py"
  - "src/agent_review/worker_user/check_isolation.py"
  - "src/agent_review/host/port/listed_pull_request.py"
  - "src/agent_review/host/port/host_port.py"
  - "src/agent_review/host/github_authored_pull_requests.py"
  - "src/agent_review/host/github_queries.py"
  - "Dockerfile"
  - "tests/test_dockerfile_pins.py"
  - "src/agent_review/config/path.py"
  - "pyproject.toml"
  - ".venv/lib/python3.12/site-packages/squadron/codehost/github_reviews.py"
  - "tests/test_squadron_marker.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_markers.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_unthreaded.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_comment.py"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_post.py"
  - "src/agent_review/worker/read_answer.py"
  - "tests/test_imports.py"
  - "tests/test_worker_imports.py"
  - "uv.lock"
  - ".venv/lib/python3.12/site-packages/squadron/tools/registry.py"
  - "src/agent_review/process/subprocess_runner.py"
searches:
  - "list_files src/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review-agent*/**/pyproject.toml in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/* in /Users/manta/source/repos/manta/agent-kit/src/agent_review/host"
  - "list_files **/*.{py,md,toml,yml,yaml,Dockerfile,lock} in /Users/manta/source/repos/manta/agent-kit/docs"
  - "list_files {pyproject.toml,uv.lock,Dockerfile,docker/**,tests/**/*.py} in /Users/manta/source/repos/manta/agent-kit"
  - "grep credential in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep is_squadron_comment\\(|answered_review\\(|select_findings\\(|RoundContext\\(|read_round_context\\(|lookup_repository\\(|gh_env\\(|refresh_clone\\(|build_isolated_env\\(|GitHubHost\\(|SubmittedReview\\(|PullRequestComment\\(|ThreadComment\\(|RepositoryConfig\\(|Config\\(|read_findings\\(|check_round_can_start\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep import squadron|from squadron|squadron in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files **/PR-MARKERS.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep squadron|pyjwt|cryptography|^name = \"(pyjwt|cryptography)\" in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^class |def list_open_pull_requests|def list_pull_requests in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files .venv/lib/*/site-packages/squadron/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/squadron*/**/PR-MARKERS.md in /Users/manta"
  - "grep squadron-(review|unthreaded|reviewed|finding) in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "grep squadron-review|squadron-unthreaded|squadron-reviewed|squadron-finding|sha= in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep --no-save|--judge-model|--inline|\"--cwd\"|--dry-run|\"/user\"|GET /user|user\\\"\\)|api/user|/user' in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "list_files .venv/bin/sq* in /Users/manta/source/repos/manta/agent-kit"
  - "grep squadron-finding|PR-MARKERS|squadron-summary|unthreaded in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages"
  - "grep def .*review|--post|--inline|--judge|--from in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/*review* in /Users/manta/source/repos/manta/agent-kit"
  - "grep squadron- in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep <!--|marker|MARKER in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost"
  - "grep --post|--inline|--judge|--cwd|--no-save|judge-model|add_option|typer.Option\\( in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr.py"
  - "grep \"<!--|'<!--|<!-- |-->\" in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep squadron-finding|squadron-review|squadron_finding|squadron_review|squadron-unthreaded|squadron-reviewed in /Users/manta/source/repos/manta/agent-kit"
  - "grep <!-- in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep marker in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review"
  - "list_files .venv/lib/python3.12/site-packages/squadron_ai*/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep -finding|finding:|reviewed:|unthreaded|squadron_marker|MARKER_|_marker in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep git\\+|squadron|Squadron in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron_ai-0.26.10.dist-info/METADATA"
  - "grep marker|PR-MARKERS|squadron-finding in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "grep from squadron|import squadron|squadron\\. in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files .venv/lib/python3.12/site-packages/squadron/review/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep def thread_marker|def review_marker|def reviewed_marker|def unthreaded in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages"
  - "grep reviewed_marker\\(|unthreaded_block\\(|compose_summary\\(|create_comment|update_comment|submit_review|post_review in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/*{post,pr_,github_cli,host_pr,threads}*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep reviewed_marker|unthreaded_block|unmarked_body|summary_body|def review_body in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_inline.py"
  - "grep def find_marked_comments|startswith|in body|first line|first_line in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py"
  - "grep class Verdict|PASS =|CONCERNS =|FAIL =|UNKNOWN = in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/models.py"
  - "grep def identify_operator|/user|\\\"user\\\"|viewer|def _login|api_path|\\\"api\\\" in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py"
  - "grep def identify_operator|api\\\", \\\"user|\\[\\\"api\\\", \\\"user|viewer|login in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py"
  - "grep CLAUDE_CODE_OAUTH_TOKEN|providers\\.toml|template|worker's home|Squadron|review in /Users/manta/source/repos/manta/agent-kit/docs/container.md"
  - "grep review_id|review_submitted_at in /Users/manta/source/repos/manta/agent-kit/src/agent_review/round_record"
  - "grep hosts\\.yml|hosts_file|GH_TOKEN|GH_ENTERPRISE|ghe\\.com|hosts in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py"
  - "grep check|ready|merged in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/104-slice.end-rule-and-the-measure.md"
  - "list_files .venv/lib/python3.12/site-packages/squadron/tools/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep outside|is_relative_to|relative_to|confine|within the|escape in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/tools/registry.py"
  - "grep read_file|list_files|grep|def _resolve|is_relative_to|relative_to|outside in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/tools/cf_tools.py"
  - "grep def install_sigterm_handler|SIGTERM|signal\\. in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
sectionsInDocument: 40
sectionsCovered: 40
effort: xhigh
turns: 113
promptTokens: 7632503
cachedTokens: 7316943
cacheWriteTokens: 315478
completionTokens: 201474
durationSeconds: 840.6
costUsd: 1.06887
costBasis: provider
squadronVersion: 0.26.11
findings:
  - id: F001
    severity: concern
    category: wrong-claim
    summary: "The design lists `host/credentials.py` as an existing module, and it does not exist"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:76"
  - id: F002
    severity: concern
    category: under-specification
    summary: "The base branch the throwaway clone needs is not in the listing, and its fetch has no failure handling and runs for every round"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:91"
  - id: F003
    severity: concern
    category: integration
    summary: "As the code stands, `answered_review` drops a summary"
    location: "src/agent_review/round/answered_review.py:21-25"
  - id: F004
    severity: concern
    category: under-specification
    summary: "The config split names no model for a `fix = false` section, and one term conflicts"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:119-121"
  - id: F005
    severity: concern
    category: integration
    summary: "`RoundContext` gets its poster from a config table that `read_round_context` does not load"
    location: "src/agent_review/review_state.py:33-44"
  - id: F006
    severity: concern
    category: behavior
    summary: "Once review is on, colleague pull requests' lines are reprinted on every poll"
    location: "src/agent_review/watch/watcher.py:186-193"
  - id: F007
    severity: concern
    category: behavior
    summary: "Nothing caps the reviews one poll may run before the rounds"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:152"
  - id: F008
    severity: concern
    category: integration
    summary: "An app-only instance cannot fetch private repositories, though D7 says it needs no sign-in"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:218"
  - id: F009
    severity: concern
    category: integration
    summary: "`agent-review review <pr>` is given no workspace, so in the container it would run `sq` as root"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:37"
  - id: F010
    severity: concern
    category: test-impact
    summary: "The host's `gh` environment, the port types and the test doubles change in ways the design does not list"
    location: "src/agent_review/host/gh_calls.py:42-44"
  - id: F011
    severity: concern
    category: security
    summary: "Plain-machine `authors = \"everyone\"` with `post_as = \"me\"` puts the person's full sign-in within a colleague's reach"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:461"
  - id: F012
    severity: concern
    category: proportionality
    summary: "Proportionality: several parts restate or over-specify and can be cut"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:255-260"
  - id: F013
    severity: concern
    category: architecture
    summary: "The architecture names only the operator's Squadron review at two points, while the design counts the poster's"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:179"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F014
    severity: note
    category: behavior
    summary: "Squadron labels the operator's own pull request as not the operator's when the app posts"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:205"
  - id: F015
    severity: note
    category: test-cases
    summary: "Test Cases lack the summary's half-written and malformed forms"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:435"
  - id: F016
    severity: note
    category: sequence
    summary: "On a plain machine, a SIGKILLed watcher can leave `sq` running after its lock is released"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:197"
  - id: F017
    severity: note
    category: estimate
    summary: "The call arithmetic counts only the review reads"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:153"
  - id: F018
    severity: note
    category: verification
    summary: "The app path's functional criterion is checked only by step 9, and the app tests cannot use recorded answers"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:401"
  - id: F019
    severity: note
    category: security
    summary: "The reviewing model can reach the app token through its environment"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:259"
  - id: F020
    severity: note
    category: completeness
    summary: "The `pyproject.toml` and `uv.lock` changes are not in Component Structure"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:56"
  - id: F021
    severity: pass
    category: contract
    summary: "The Squadron marker strings, body order and posting order match D5"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:173-182"
  - id: F022
    severity: pass
    category: contract
    summary: "Squadron's login lookup and host list are as D9 says"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:233"
  - id: F023
    severity: pass
    category: contract
    summary: "The `sq` flags in D6 exist in Squadron 0.26.10"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:189"
  - id: F024
    severity: pass
    category: architecture
    summary: "The import rules the design must keep are already tested"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:336"
  - id: F025
    severity: pass
    category: integration
    summary: "The named existing code exists under the names the design uses"
    location: "project-documents/user/slices/109-slice.start-squadron-reviews.md:60-61"
---

# Review: slice — slice 109

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] The design lists `host/credentials.py` as an existing module, and it does not exist

Component Structure names `host/credentials.py` beside `host/gh_calls.py` and `host/github.py` as modules to change. `src/agent_review/host/` has no such file, and it is not marked new. The environment logic the row describes lives in `src/agent_review/host/gh_calls.py:42-44` (`gh_env()`) and `src/agent_review/process/gh_environment.py`. Name the module the change lands in, or mark the file new.

### [CONCERN] The base branch the throwaway clone needs is not in the listing, and its fetch has no failure handling and runs for every round

Step 1 lists each open pull request's URL, author, draft state, fork flag and head. Step 3 and D6 (line 192) fetch the base branch, but no listed field carries its name. `ListedPullRequest` holds only `url` and `state` (`src/agent_review/host/port/listed_pull_request.py:10-15`). `refresh_clone` is shared with rounds through `workspace.py:208-215`, so the base fetch would run for every round. Today it fetches only `refs/pull/N/head` (`src/agent_review/workspace/refresh_clone.py:44-51`). The design does not give the refspec, the base field, or what a failed base fetch does for a review and for a round.

### [CONCERN] As the code stands, `answered_review` drops a summary

D5 (line 179) passes the summary on as a `SubmittedReview` with id `squadron-summary:{sha}`, and the design says it can be the answered review. But `answered_review` admits a review only through `is_squadron_review`, which requires a non-None `first_comment_body` that carries the thread marker (lines 21-25, candidate filter at 40-48). A summary has no thread marker. Unless the design sets `first_comment_body` to the summary, which it does not say, the summary is skipped. For an app poster it also fails the `reviewers` branch. Issue 1 then does not close. The design must say how the summary is admitted, by a separate path or a candidate rule for its id.

### [CONCERN] The config split names no model for a `fix = false` section, and one term conflicts

D1 requires that with `fix = false` every key may be left out, that a misspelled key is an error, and that `RepositoryConfig` does not change (Component Structure line 70). D1 line 124 rejects a section type holding both. So a second model must hold today's keys as optional with `extra = "forbid"`, plus the review table. The split must route each section before `Config._inherit_merge_method` runs (`src/agent_review/config/config.py:35-50`). None of this is named. Component Structure names only `review_config.py` and `app_config.py`. Development Approach line 473 names a `RepositorySection` that the rest of the design never defines.

### [CONCERN] `RoundContext` gets its poster from a config table that `read_round_context` does not load

Component Structure line 78 says `RoundContext` gains `poster` and `summary` "both from reads it already makes". The summary is such a read. The poster is not: for a repository with fixing on, it comes from the `review` table (`Config.reviews`, D1 line 121). `read_round_context` only calls `lookup_repository` (`review_state.py:34`), which returns a `RepositoryConfig` with no review fields (`src/agent_review/config/repository_config.py:23-42`). For `post_as = "app"` the slug also comes from `apps`. The design should say `read_round_context` loads those tables, and what `findings` and `respond` do when a table is absent.

### [CONCERN] Once review is on, colleague pull requests' lines are reprinted on every poll

The printed-line memory is forgotten for every pull request missing from the operator's listing. `_forget_unlisted` runs at the end of each `poll()` (watcher.py:86), and its `listed` argument is the operator's own open pull requests. Colleague pull requests are not in that list, so their `review:` and `no review:` lines are deleted from memory each poll and printed again. At the default 60 seconds that is a line every minute per colleague pull request. Component Structure line 81 says the memory is keyed by pull request and kind of line, but does not say what forgets it. Forget only what the review listing no longer returns.

### [CONCERN] Nothing caps the reviews one poll may run before the rounds

Turning the setting on reviews the open pull requests already there, up to `daily_limit` (line 152). Reviews come first (line 100) and run one at a time under the run lock (line 198), each up to `timeout_seconds` of at most 3000 (line 196). So the first poll after a change can run up to `daily_limit` reviews back to back before any round on the operator's own pull requests, and each review can take many minutes. `respond` by hand fails while the lock is held. Bound the reviews per poll, or let rounds run between them.

### [CONCERN] An app-only instance cannot fetch private repositories, though D7 says it needs no sign-in

D7 says an instance that only reviews as an app needs no person's sign-in. But agent-review's own bare clone is made and fetched through git with `parent_env` (`src/agent_review/workspace/refresh_clone.py:39-51`). Git authenticates through whatever credential helper that configuration names. D6 (line 197) and D10 give the app token and the `gh` credential helper only to `sq`'s environment. With no sign-in there is no helper, so the clone and the base fetch of a private repository fail. Say how `refresh_clone` gets the app's credential, for example the same helper through `GIT_CONFIG_COUNT` with `GH_TOKEN` for that call.

### [CONCERN] `agent-review review <pr>` is given no workspace, so in the container it would run `sq` as root

Line 37 names the command, and line 154 says it refuses forks and writes a record. The CLI has two workspace builders. `_workspace` has no worker user (`src/agent_review/cli.py:227-229`). `_round_workspace` resolves the worker user and runs the isolation check (`cli.py:232-245`). D10 (line 240) says `sq` runs as the worker user in the container. If `review` uses `_workspace`, a by-hand review in the container runs `sq` as root. The review pass also needs `Workspace` entry points for process ending and the key-file check. `Workspace` keeps those private: `_worker_user` (`workspace.py:76`), `run_lock` (`:110-122`) and `_isolated_env` (`:173-180`).

### [CONCERN] The host's `gh` environment, the port types and the test doubles change in ways the design does not list

(a) `gh_env()` is a module function, called from `gh_calls.py:55`, `github.py:237, 271, 289` and `github_merge.py:77`. `github_merge.py` is not in Component Structure. D8 (line 76) has the host object carry the environment, so `GitHubHost.__init__` (`github.py:86`) changes. It is built in `cli.py:105, 130, 169, 183, 210` and at about 25 test and load sites. `tests/test_github_rules.py:51` and `tests/test_github_writes.py:94, 172` assert `env == gh_env()`.
(b) D7 and D8 need two host objects for one host, one reading as the person and one as the app. `Watcher` takes one `host: HostPort` (`src/agent_review/watch/watcher.py:39-49`). The design does not say how the watcher gets both.
(c) Adding `list_open_in_repository` to the `HostPort` protocol breaks its test doubles, `tests/support/recording_host.py:116` and `tests/support/pull_request_hosts.py:34`. They will fail pyright strict wherever passed as a `HostPort`. Neither is listed.
(d) New fields on the ports and on `RoundContext` (lines 77-79), added without defaults, break positional constructions: `RoundContext` at `tests/support/end_rounds.py:86`, `tests/test_decide_watch.py:79`, `tests/support/dry_rounds.py:32` and `tests/test_findings_report.py:55`. `select_findings` gains a parameter and its calls at `tests/test_findings.py:55` and about a dozen others break. `SubmittedReview`, `ThreadComment` and `PullRequestComment` break at `tests/support/host_setup.py:31, 48` and `tests/support/round_helpers.py:71, 88`.
The design should say which constructors take defaults and list the test files it changes.

### [CONCERN] Plain-machine `authors = "everyone"` with `post_as = "me"` puts the person's full sign-in within a colleague's reach

Line 461 says the reviewer "is held to its checkout by Squadron's tools". The installed Squadron does not show this. Its one "jail root" check, `.venv/lib/python3.12/site-packages/squadron/tools/registry.py:45-65`, drops exclusion patterns that resolve outside the root. It does not confine reads. If the reviewer's read tool can reach `~/.config/gh/hosts.yml`, a colleague's pull request can get the operator's GitHub token posted in a comment that the colleague can read. D2 (line 130) permits `"everyone"` on a plain machine, and line 466 only recommends against it. Either refuse `post_as = "me"` with `authors` other than `"me"` on a plain machine, or say where read confinement is enforced and test it.

### [CONCERN] Proportionality: several parts restate or over-specify and can be cut

D12 (lines 255-260) repeats the architecture's own text, which already says this at lines 24 and 50 of `100-arch.review-loop.md`. One pointer is enough. D7's login table (lines 210-215) restates GitHub's behaviour from one workflow token. Keep the sentence on slug and `Bot`. D8's token-reuse rule (line 225) adds a policy nothing measures yet. Mint one token per review and one per poll. The call arithmetic (line 153) belongs in Risk. The check note (line 199) belongs in Verification. The decisions the slice plan asks for (D1 to D4, D10) stay.

### [CONCERN] The architecture names only the operator's Squadron review at two points, while the design counts the poster's

D5 (line 179) and D7 (line 205) count a summary or thread review by the poster. The architecture's Finding definition (line 27) does too. But Data Flow step 4 (line 58) says "Squadron review by the operator (slice 108, D4)", and Subsystem 8 (line 40) says "A Squadron review posted under the operator's login also counts". Bringing the design back to the operator only would drop app reviews from answers, which changes this slice. Update steps 4 and 8 of the architecture to name the poster, as the Finding definition does.

### [NOTE] Squadron labels the operator's own pull request as not the operator's when the app posts

Squadron computes `own_pull_request` against the posting login (`.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_post.py:204`). Under `post_as = "app"`, the operator's own pull request reads "no blocking findings" and gets the "Not an approval" banner (`squadron/review/pr_comment.py:89-90, 105-108`). The end rule reads the reviewed marker's verdict (line 183), so merging is unaffected, but the visible summary says the opposite of PASS. Say so in D7, or cover it in the Squadron change (D9).

### [NOTE] Test Cases lack the summary's half-written and malformed forms

Squadron writes the summary unmarked before the threads and marks it afterwards (`review_pr_post.py:158-173`). A failed thread post leaves it unmarked. A malformed unthreaded JSON line, a missing closing `-->`, and a summary with no reviewed marker are not in Test Cases, and D5 gives no handling for them. One line each, with the expected result, closes it.

### [NOTE] On a plain machine, a SIGKILLed watcher can leave `sq` running after its lock is released

A SIGTERM or Ctrl-C reaches the runner's cleanup, which kills the child's process group (`src/agent_review/process/subprocess_runner.py:73-76`, with `install_sigterm_handler` at `src/agent_review/watch/watch_loop.py:50-52`). A SIGKILL, crash or power loss does not. The lock is then released while `sq` keeps posting. The rounds' worker has a parent watchdog (`src/agent_review/worker/child.py:146-152`). The review has none, and the container ends leftover processes only at the next run's start. Say how a later run finds or waits out a leftover `sq`.

### [NOTE] The call arithmetic counts only the review reads

The estimate counts one listing per repository and one read per covered pull request. Each operator pull request also gets the round pass's reads every poll: `identify_operator`, the pull request, comments and reviews (`src/agent_review/review_state.py:33-38`, `src/agent_review/watch/watcher.py:171-172`), about four calls. GitHub's GraphQL limit counts points, not calls. Fold these in, or label the figure as review reads only.

### [NOTE] The app path's functional criterion is checked only by step 9, and the app tests cannot use recorded answers

Step 9 is blocked on the app's key, which the agent does not have, so that block is allowed. But line 329 is a functional criterion that only step 9 can check. Line 401 says the tests use "recorded answers" for the installation and token calls. Those cannot be recorded from GitHub without an app, so they will be synthetic. Say so, and say that line 329 is verified by step 9 alone.

### [NOTE] The reviewing model can reach the app token through its environment

The app token is in the environment `sq` runs under (D6, D10), and the model runs inside `sq`. On Linux a same-user process can read its parent's environment through `/proc`. Whether the reviewer's read tool allows that is not shown. The bound is the token's scope (one repository, comments only, an hour), which line 259 states. Say that the model can reach the token, so the scope is the protection.

### [NOTE] The `pyproject.toml` and `uv.lock` changes are not in Component Structure

Line 56 makes `pyjwt` and `cryptography` direct dependencies. Component Structure does not list `pyproject.toml`, and `uv.lock` must be regenerated with it, since the Dockerfile builds with `uv sync --frozen` (`Dockerfile:29, 75`).

### [PASS] The Squadron marker strings, body order and posting order match D5

In the installed Squadron 0.26.10: `squadron/review/pr_markers.py:18-19, 58-77` (thread and reviewed markers, with `verdict` last), `pr_comment.py:22` (summary marker, first line), `pr_unthreaded.py:25, 76-81` (unthreaded line, JSON line, `-->`) and `review_pr_inline.py:70-77` (visible text, block, reviewed marker last). `review_pr_post.py:158-173` writes the summary unmarked, posts the threads, then rewrites the summary with the marker, so D5's "no settle time" holds. Verdicts are `PASS`, `CONCERNS`, `FAIL` and `UNKNOWN` (`squadron/review/models.py:25-31`), as D5 lists them.

### [PASS] Squadron's login lookup and host list are as D9 says

`squadron/codehost/github_cli.py:425-427` finds the login with `GET /user`. `github_cli.py:759` serves `github.com` plus the hosts in gh's hosts file, so a `GH_TOKEN`-only host is not served. Both match D9 (lines 233-235).

### [PASS] The `sq` flags in D6 exist in Squadron 0.26.10

`squadron/cli/commands/review_pr.py:265-318` defines `--cwd`, `--model`, `--no-save`, `--post`, `--inline`, `--judge` and `--judge-model`. `--dry-run` requires `--post` (line 353), as the walkthrough uses it.

### [PASS] The import rules the design must keep are already tested

`tests/test_worker_imports.py:11-17` allows only `worker/child.py` to import Squadron in `src/`, and `tests/test_imports.py` keeps the library modules free of `typer` and the command line. The new modules (`squadron_summary.py`, `poster.py`, `review_start/`, `host/app_token.py`) import neither, so they pass without change.

### [PASS] The named existing code exists under the names the design uses

`answered_review`, `select_findings`, `run_round`, `check_unattended_round`, `decide_end`, `Watcher`, `HostPort`, `GitHubHost`, `Workspace.run_lock`, `refresh_clone`, `give_tree`, `end_worker_processes` and `CommandRunner` are all in `src/agent_review/`. `pyjwt[crypto]` and `cryptography` are in `uv.lock` (`uv.lock:212, 516`), and `squadron-ai==0.26.10` is pinned at `pyproject.toml:12`.

### Run Digest

- Response length: 30937 chars
- Response is newline-free: no
- Tool calls made: 112
- Tool calls failed: 1
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 113
- Tokens — prompt / cached / cache write / completion / reasoning: 7632503 / 7316943 / 315478 / 201474 / not computed
- Duration: 840.6 s
- Cost: $1.07 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 25
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 25
- Finding-shaped matches — surviving validation: 25
