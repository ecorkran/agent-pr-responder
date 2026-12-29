---
docType: review
layer: project
reviewType: slice
slice: write-the-round
projectRules: [general.md]
project: review-agent
verdict: FAIL
verdictSource: derived
sourceDocument: project-documents/user/slices/102-slice.write-the-round.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: 350fcfe1ee937e1710893798327c26585671d0ed
reviewedBlob: 0fa502f86c5e093f2870e3fdc4463948545bd2a7
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/slices/102-slice.write-the-round.md"
    chars: 40465
    sha256: 66b44fcbea7374762fb229a2e4f54f9d2284171b8c67c1878c2822d5176eaf5e
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 13205
    sha256: 2e4f1fafc8a39c11e7f52d442969b12558dd9a854389bf15c0fb20bfe031d2c1
    whole: true
filesRead:
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/run_git.py"
  - "src/review_agent/workspace/build_git_args.py"
  - "src/review_agent/workspace/run_lock.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/workspace/refresh_clone.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "src/review_agent/workspace/change.py"
  - "src/review_agent/workspace/workspace_paths.py"
  - "src/review_agent/round/run_dry_round.py"
  - "src/review_agent/round/dry_round.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/round/prepare_round.py"
  - "src/review_agent/round/prepared_round.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/render.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/github_mapping.py"
  - "src/review_agent/host/port/pull_request_comment.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/respond_report.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/workspace/constants.py"
  - "src/review_agent/workspace/__init__.py"
  - "src/review_agent/workspace/state_dir.py"
  - "src/review_agent/workspace/git_version.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/process/gh_environment.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/process/command_runner.py"
  - "src/review_agent/process/runner_errors.py"
  - "tests/support/replaying_runner.py"
  - "tests/support/recording_runner.py"
  - "tests/support/config_text.py"
  - "tests/test_worktree.py"
  - "tests/test_workspace_worktree.py"
  - "tests/support/git_repos.py"
  - "tests/test_github_queries.py"
  - "tests/test_workspace_args.py"
  - "tests/support/workspace_setup.py"
  - "tests/test_workspace_clone.py"
  - "tests/test_isolated_env.py"
  - "tests/support/gh.py"
  - "tests/test_github_calls.py"
  - "tests/fixtures/github/pull-request.json"
  - "src/review_agent/host/github_responses/pull_request_node.py"
  - "src/review_agent/host/github_responses/graphql_response.py"
  - "src/review_agent/host/github_responses/connection.py"
  - "tests/test_round_refusals.py"
  - "tests/test_review_state.py"
  - "tests/test_run_dry_round.py"
  - "tests/test_cli_respond.py"
  - "src/review_agent/round/__init__.py"
  - "src/review_agent/round/round_commands.py"
  - "src/review_agent/findings/select.py"
  - "src/review_agent/findings/finding_selection.py"
  - "src/review_agent/findings/finding.py"
  - "src/review_agent/logins.py"
  - "tests/test_workspace_lock.py"
  - "tests/support/dry_round_setup.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/worker/worker_answer.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/round_record/__init__.py"
  - "project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "src/review_agent/config/command.py"
  - "src/review_agent/config/worker_config.py"
  - "tests/test_imports.py"
  - "tests/test_github_host.py"
  - "tests/test_clone_snapshot.py"
  - "src/review_agent/round_record/parse.py"
  - "src/review_agent/process/__init__.py"
  - "src/review_agent/host/github_responses/__init__.py"
  - "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
searches:
  - "list_files **/review_agent/**/*.py in ."
  - "list_files **/review-agent/**/pyproject.toml in ."
  - "list_files project-documents/user/slices/*.md in ."
  - "list_files src/review_agent/workspace/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files project-documents/user/slices/* in ."
  - "list_files project-documents/user/**/*100* in ."
  - "grep NotBuiltYetError|run_dry_round|DryRound|dry_round|read_review_state|before_findings|check_round_can_start|RoundRecordLookup\\(|PullRequest\\(|Change\\(|respond_report|render_respond_report in /Users/manta/source/repos/manta/agent-kit"
  - "grep NotBuiltYetError|run_dry_round|DryRound|dry_round|read_review_state|before_findings|check_round_can_start|RoundRecordLookup\\(|PullRequest\\(|Change\\(|render_respond_report in /Users/manta/source/repos/manta/agent-kit/src /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep NotBuiltYetError|run_dry_round|DryRound|dry_round|read_review_state|before_findings|check_round_can_start|RoundRecordLookup\\(|PullRequest\\(|Change\\(|render_respond_report in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep NotBuiltYetError|run_dry_round|DryRound|dry_round|read_review_state|before_findings|check_round_can_start|RoundRecordLookup\\(|PullRequest\\(|Change\\(|render_respond_report|respond in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep build_git_args|NETWORK_SUBCOMMANDS|tree_id|read_change|snapshot_commit|open_worktree|run_lock|PULL_REQUEST_QUERY|REVIEW_THREADS_QUERY|COMMENTS_QUERY|commondir|GIT_DIR|GIT_COMMON|GIT_INDEX|git_subcommand|\\bindex\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/fixtures/**/* in ."
  - "grep 102|open_worktree|tree_id|index|commondir|GIT_DIR|lock in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "grep round_limit =|RepositoryConfig\\(|repository_config\\(|REQUIRED_KEYS|section\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep only a person|two record comments|more than one round record in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices"
  - "grep D6|duplicate|delete|more than one in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - "list_files **/review_agent/**/*.py in ."
  - "list_files project-documents/user/**/*.md in ."
  - "list_files src/review_agent/workspace/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files tests/fixtures/**/* in ."
  - "grep NotBuiltYetError|not built yet|only `respond --dry-run`|run_dry_round|DryRound|before_findings|read_review_state|check_round_can_start in /Users/manta/source/repos/manta/agent-kit"
  - "grep NotBuiltYetError|not built yet|run_dry_round|DryRound|before_findings|read_review_state\\(|check_round_can_start|dry_round in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep NotBuiltYetError|read_review_state\\(|dry_round|DryRound|build_git_args|NETWORK_SUBCOMMANDS in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep def read_pull_request|def read_review_threads|def identify_operator|HostPort in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep (?i)two record comments|delete all but one|only a person can clear|### D6 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
turns: 175
promptTokens: 5548366
cachedTokens: 5031798
cacheWriteTokens: 516478
completionTokens: 370692
durationSeconds: 1621.2
costUsd: 1.417936
runId: run-20261130-p4-1923a81e
squadronVersion: 0.24.43
findings:
  - id: F001
    severity: fail
    category: state-consistency
    summary: "Host writes with an unknown outcome can leave two round-record comments"
    location: "project-documents/user/slices/102-slice.write-the-round.md:249-251"
  - id: F002
    severity: concern
    category: error-handling
    summary: "A read failure on a run with nothing to do writes a hand-off"
    location: "project-documents/user/slices/102-slice.write-the-round.md:131-132"
  - id: F003
    severity: concern
    category: slice-scope
    summary: "\"Nothing to answer\" drops a write the slice plan and architecture both name"
    location: "project-documents/user/slices/102-slice.write-the-round.md:189-193"
  - id: F004
    severity: concern
    category: spec-consistency
    summary: "D4's \"no git call discovers its repository\" is broken by its own bootstrap call"
    location: "project-documents/user/slices/102-slice.write-the-round.md:204-209"
  - id: F005
    severity: concern
    category: hidden-dependency
    summary: "Moving the lock out of `open_worktree` leaves a hidden precondition"
    location: "project-documents/user/slices/102-slice.write-the-round.md:174-177"
  - id: F006
    severity: concern
    category: testing
    summary: "Existing tests break under the new contracts, and the test plan does not list them"
    location: "project-documents/user/slices/102-slice.write-the-round.md:398-406"
  - id: F007
    severity: concern
    category: correctness
    summary: "The rules-based request skips a human reviewer's request"
    location: "project-documents/user/slices/102-slice.write-the-round.md:281"
  - id: F008
    severity: concern
    category: correctness
    summary: "The draft-review parameter is named and then ignored"
    location: "project-documents/user/slices/102-slice.write-the-round.md:89"
  - id: F009
    severity: concern
    category: architecture-alignment
    summary: "The rules read uses REST, does not name the host, and has no parser"
    location: "project-documents/user/slices/102-slice.write-the-round.md:280"
  - id: F010
    severity: concern
    category: scope
    summary: "The ghe.com confirmation the slice plan requires is deferred"
    location: "project-documents/user/slices/102-slice.write-the-round.md:96"
  - id: F011
    severity: concern
    category: integration
    summary: "The `run_round` failure contract does not say what is raised and what is carried"
    location: "project-documents/user/slices/102-slice.write-the-round.md:312-321"
  - id: F012
    severity: concern
    category: under-specification
    summary: "Types and signatures the code must change are undefined or inconsistent"
    location: "project-documents/user/slices/102-slice.write-the-round.md:350-357"
  - id: F013
    severity: concern
    category: under-specification
    summary: "The changed-module list omits D4's changes, including the integrity snapshot"
    location: "src/review_agent/workspace/clone_snapshot.py:54-56"
  - id: F014
    severity: concern
    category: sequence
    summary: "Block exit and the hand-off are not ordered"
    location: "project-documents/user/slices/102-slice.write-the-round.md:137-145"
  - id: F015
    severity: concern
    category: documentation-accuracy
    summary: "\"The next run sees the same review again\" is wrong after a started record"
    location: "project-documents/user/slices/102-slice.write-the-round.md:262"
  - id: F016
    severity: concern
    category: testing
    summary: "No test line for pending reviews"
    location: "project-documents/user/slices/102-slice.write-the-round.md:232"
  - id: F017
    severity: concern
    category: proportionality
    summary: "Proportionality: sections restate other documents and cases the tests already cover"
    location: "project-documents/user/slices/102-slice.write-the-round.md:359-365"
  - id: F018
    severity: fail
    category: correctness
    summary: "A hand-off written before the round starts does not name the review it answered"
    location: "project-documents/user/slices/102-slice.write-the-round.md:259"
  - id: F019
    severity: concern
    category: correctness
    summary: "The first step takes a lock in a directory that nothing creates"
    location: "src/review_agent/workspace/run_lock.py:19"
  - id: F020
    severity: concern
    category: architecture
    summary: "A crashed round on a pull request that has closed is never closed"
    location: "project-documents/user/slices/102-slice.write-the-round.md:459"
  - id: F021
    severity: concern
    category: architecture
    summary: "Failures are written at once, not left for the next run, against the architecture's failure path"
    location: "project-documents/user/slices/102-slice.write-the-round.md:261"
  - id: F022
    severity: concern
    category: architecture
    summary: "Requesting a review is decided by the branch's rules when the key is absent, and rows 4–5 are new"
    location: "project-documents/user/slices/102-slice.write-the-round.md:168"
  - id: F023
    severity: concern
    category: testing
    summary: "The D4 test requirement contradicts D5's use of the parent environment for `git config`"
    location: "project-documents/user/slices/102-slice.write-the-round.md:401"
  - id: F024
    severity: concern
    category: security
    summary: "The worker can change the operator's global git config, which the parent's push and fetch then read"
    location: "project-documents/user/slices/102-slice.write-the-round.md:515"
  - id: F025
    severity: concern
    category: under-specification
    summary: "Pydantic response models are not named for three new host responses"
    location: "project-documents/user/slices/102-slice.write-the-round.md:109"
  - id: F026
    severity: note
    category: proportionality
    summary: "`SubmittedReview.state` is not used by any decision"
    location: "project-documents/user/slices/102-slice.write-the-round.md:232"
  - id: F027
    severity: note
    category: error-handling
    summary: "`gh pr edit` has no stated error type or environment"
    location: "project-documents/user/slices/102-slice.write-the-round.md:240"
  - id: F028
    severity: note
    category: architecture-alignment
    summary: "The architecture does not list the branch-rules read"
    location: "project-documents/user/slices/102-slice.write-the-round.md:280"
  - id: F029
    severity: note
    category: correctness
    summary: "Pagination of the rules endpoint is unaddressed"
    location: "project-documents/user/slices/102-slice.write-the-round.md:88"
  - id: F030
    severity: note
    category: documentation-accuracy
    summary: "\"Same function stopped after step 9\" is not exact"
    location: "project-documents/user/slices/102-slice.write-the-round.md:173"
  - id: F031
    severity: note
    category: configuration
    summary: "`crashed_round_age_seconds` is required for every command"
    location: "project-documents/user/slices/102-slice.write-the-round.md:166-169"
  - id: F032
    severity: note
    category: sequence
    summary: "The rules read runs before the worker"
    location: "project-documents/user/slices/102-slice.write-the-round.md:282"
  - id: F033
    severity: note
    category: testing
    summary: "`read_commit_identity` depends on the parent's global configuration in tests"
    location: "project-documents/user/slices/102-slice.write-the-round.md:220"
  - id: F034
    severity: note
    category: testing
    summary: "Walkthrough step 7 expects a model-dependent result"
    location: "project-documents/user/slices/102-slice.write-the-round.md:443"
  - id: F035
    severity: note
    category: documentation-accuracy
    summary: "The report has no URL when the record write failed"
    location: "project-documents/user/slices/102-slice.write-the-round.md:297"
  - id: F036
    severity: pass
    category: existing-code
    summary: "Existing-code claims that check out"
    location: "project-documents/user/slices/102-slice.write-the-round.md:100-119"
  - id: F037
    severity: note
    category: under-specification
    summary: "The API Contracts section omits functions and types the design depends on"
    location: "project-documents/user/slices/102-slice.write-the-round.md:357"
  - id: F038
    severity: note
    category: consistency
    summary: "Where `Worktree.push` runs is inconsistent with slice 101"
    location: "project-documents/user/slices/102-slice.write-the-round.md:223"
  - id: F039
    severity: note
    category: under-specification
    summary: "The end-of-run removal of the state `index` has no step"
    location: "project-documents/user/slices/102-slice.write-the-round.md:150"
  - id: F040
    severity: note
    category: error-handling
    summary: "Timeouts and error types are missing for `gh pr edit` and the rules read"
    location: "project-documents/user/slices/102-slice.write-the-round.md:240"
  - id: F041
    severity: note
    category: consistency
    summary: "The mutation error path would duplicate `read_response`, or the design should say how it reuses it"
    location: "project-documents/user/slices/102-slice.write-the-round.md:241"
  - id: F042
    severity: note
    category: consistency
    summary: "The rules call's branch is named three ways, and the design does not say which branch matters"
    location: "project-documents/user/slices/102-slice.write-the-round.md:233"
  - id: F043
    severity: note
    category: testing
    summary: "Tests that build `PullRequest` and `RoundRecordLookup` positionally will break, and no default is stated"
    location: "project-documents/user/slices/102-slice.write-the-round.md:108"
  - id: F044
    severity: note
    category: correctness
    summary: "`crashed_round_age_seconds` is unchecked, and the walkthrough sets it to 1"
    location: "project-documents/user/slices/102-slice.write-the-round.md:166"
  - id: F045
    severity: note
    category: interfaces
    summary: "A dry run raises errors that a real run returns, and slice 103 must catch both"
    location: "project-documents/user/slices/102-slice.write-the-round.md:265"
  - id: F046
    severity: note
    category: testing
    summary: "Walkthrough expectations depend on the model's verdicts"
    location: "project-documents/user/slices/102-slice.write-the-round.md:443"
  - id: F047
    severity: note
    category: architecture
    summary: "`pushes_bring_review` puts a single host product's behaviour on the host port"
    location: "project-documents/user/slices/102-slice.write-the-round.md:333"
  - id: F048
    severity: note
    category: error-handling
    summary: "Rules are read before the worker, so a rules error blocks a round that would not request a review"
    location: "project-documents/user/slices/102-slice.write-the-round.md:282"
  - id: F049
    severity: note
    category: testing
    summary: "Two decided edge cases have no Test Cases line"
    location: "project-documents/user/slices/102-slice.write-the-round.md:232"
  - id: F050
    severity: note
    category: data-integrity
    summary: "A crashed round after a successful push keeps no `head_after`"
    location: "project-documents/user/slices/102-slice.write-the-round.md:188"
  - id: F051
    severity: pass
    category: architecture
    summary: "The layer directions hold"
    location: "project-documents/user/slices/102-slice.write-the-round.md:100-119"
  - id: F052
    severity: pass
    category: testing
    summary: "The walkthrough's record edit matches what the code writes"
    location: "project-documents/user/slices/102-slice.write-the-round.md:441"
---

# Review: slice — slice 102

**Verdict:** FAIL
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 28 findings | $0.6558 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 31 findings | $0.7565 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 32 → 25 findings | $0.0056 |

## Findings

### [FAIL] Host writes with an unknown outcome can leave two round-record comments

D7 keeps the record comment's id in memory and says `append` creates a comment when none is known. D8 (line 259) writes the hand-off with `append` when the started write failed. If the first `addComment` times out (`CommandTimedOutError`), or returns `HostWriteError` after GitHub accepted it, the writer has no id, so the hand-off creates a second marked comment. From then on `find_round_record` returns "more than one round record" (`src/review_agent/round_record/find.py:24-30`), and `check_round_can_start` refuses every run (`src/review_agent/round/check_round_can_start.py:57-60`). Only a person can clear that, and D2 (line 175) says so itself. The same gap applies to the push: a push that times out after the remote accepted it is a `PushFailedError`, so `head_after` is written empty although the pull request's head moved. Fix: after any failed create, read the operator's comments again before choosing create or update. When the push fails with a runner error, read the remote head before writing `head_after`. Add test lines for a create that times out after acceptance (one comment after the hand-off) and a push that times out after acceptance (`head_after` set).

Also raised in run 2: "A create that fails after the comment exists can leave a second record comment" (project-documents/user/slices/102-slice.write-the-round.md:250)

Reviewer: haiku-xhigh, run 1

### [CONCERN] A read failure on a run with nothing to do writes a hand-off

Step 5 starts the round, and step 6 reads the submitted reviews and the findings inside it. D8 catches every `ReviewAgentError` from step 5 and writes a hand-off before the started record (line 259). So a transient `HostError` on `read_reviews` during a run that has no findings writes a `handed_to_person` round. That round consumes one of `round_limit`, and if it names the review the watcher will not retry it. The same failure at step 3 is not recorded (line 266). The architecture records any failure before step 9 (architecture line 68), so the design's boundary matches neither. Fix: move the two reads ahead of the boundary, since they write nothing, and state the boundary in the architecture's step numbers. Otherwise record failures from step 3 and say so.

Reviewer: haiku-xhigh, run 1

### [CONCERN] "Nothing to answer" drops a write the slice plan and architecture both name

The slice plan (`project-documents/user/architecture/100-slices.review-loop.md:20`) says that with no finding to answer, the record is written as finished with nothing to do. Architecture step 4 (line 57) and The Measure (line 81, "including one with nothing to do") say the same. D3 writes nothing unless the answered review differs from the last round's `review_id`. The reason given, that every round counts toward `round_limit`, is sound. But the change is not listed as a deviation, and slice 101's design (`101-slice.judge-and-fix-dry.md:68`) names this write as slice 102's. Fix: amend architecture step 4, The Measure and the slice-plan entry to match D3, and say so in D3.

Also raised in run 2: ""Nothing to answer" no longer always writes a record, against architecture step 4 and the plan" (project-documents/user/slices/102-slice.write-the-round.md:189-193)

Reviewer: haiku-xhigh, run 1

### [CONCERN] D4's "no git call discovers its repository" is broken by its own bootstrap call

Line 204 says no git call discovers its repository. Line 209 reads the administrative directory with `git rev-parse --absolute-git-dir` in the worktree, which discovers it through the worktree's `.git` file. The design does not exempt that call. The test at line 401 requires every git call except `clone` to have `GIT_DIR` and `GIT_COMMON_DIR` set, with no exemption. That test also fails for `git --version` (`src/review_agent/workspace/git_version.py:20-23`), which runs before the clone exists, and for `git config --global` (line 220), which runs at step 2 before any clone exists. Fix: read the worktree's `.git` file once in Python, right after `worktree add`, and check that the path it names is inside the clone's `worktrees` directory. That needs no git call. Then narrow line 401 to calls that have a repository.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Moving the lock out of `open_worktree` leaves a hidden precondition

`open_worktree` removes the clone when a marker is left by an earlier run (`src/review_agent/workspace/workspace.py:78-85`). That is safe only while no other run is active, and today the lock inside `open_worktree` enforces it. D2 moves the lock out (line 174) and does not say that `open_worktree` now needs its caller to hold `run_lock`. A second caller, such as the watcher or a test, could delete a live run's clone. Fix: pass a lock token that `open_worktree` requires, or state the precondition on `open_worktree` and in the API section.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Existing tests break under the new contracts, and the test plan does not list them

Technical Requirements say the suite passes but do not list the existing tests that change:
- `tests/support/dry_round_setup.py:60-70` (`host_calls`) replays four reads. D6 adds a reviews read at step 6 (line 132), so every replayed dry-run test fails on argv order or missing calls (`tests/test_run_dry_round.py`, `tests/test_cli_respond.py`). `test_full_run` (`tests/test_run_dry_round.py:80-81`) also asserts exactly the findings reads.
- `tests/test_run_dry_round.py:60, 100-101` and `tests/test_cli_respond.py:134` assert that a refusal or a nothing-to-answer run creates no state directory. D2 takes the lock, and so creates the state directory, before any refusal.
- `tests/test_workspace_lock.py:48-66` expects `open_worktree` to refuse a held lock. D2 removes that.
- `tests/test_workspace_clone.py:98-113` expects network calls to get exactly the parent environment. D4 adds the overlay to fetch.
- `tests/test_round_refusals.py:57` calls `check_round_can_start` with four arguments. Its positional `PullRequest` (lines 29-39) and `RoundRecordLookup` (lines 40, 75) break when fields are added. `tests/support/dry_rounds.py:35` also builds `RoundRecordLookup` positionally.
- `tests/test_review_state.py:68-93` tests `before_findings`, which D2 removes.
- `tests/test_cli_respond.py:60-66` asserts `NotBuiltYetError`. Lines 157-176 patch `cli.run_dry_round`.
- `tests/test_worktree.py:26` builds `Worktree` with five arguments. D4 needs the administrative directory and the index path.
- `tests/support/workspace_setup.py:21-31` and `tests/test_findings_report.py` build `PullRequest` positionally. D6 adds fields.
- `tests/test_respond_report.py:39, 235` and `tests/support/dry_rounds.py:63` build `DryRound` and `Change`, which gains `tree`.
- `tests/fixtures/github/pull-request.json` must be re-recorded (line 231).

Fix: add a paragraph listing these changes, or state that the affected tests are rewritten to the new contracts.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The rules-based request skips a human reviewer's request

Row 7 (line 277) suppresses the request whenever a Copilot rule says Copilot reviews pushes, whoever `request_review_from` names. Line 281 then tells the operator to set `request_review = true` for a human reviewer. Without that setting, the default silently skips the request, and no walkthrough step checks it. Fix: apply row 7 only when the reviewer is Copilot.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The draft-review parameter is named and then ignored

Line 89 names `review_draft_pull_requests`, and D9 (line 280) says unknown keys are ignored. The pull request's draft state is never read: `src/review_agent/host/github_queries.py:7-15` has no `isDraft`. If that parameter means Copilot does not review drafts, a draft under `review_on_push` is suppressed in row 7 and never reviewed. The parameter's meaning is inferred from its name and was not checked. Fix: read `isDraft`, apply the parameter in row 7, or state that drafts are out of scope.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The rules read uses REST, does not name the host, and has no parser

Architecture subsystem 3 (architecture line 33) says the host port names the pull request's host on every call. D9 reads `repos/{owner}/{repo}/rules/branches/{branch}` with no `--hostname` (also line 88). The walkthrough (line 448) does pass `--hostname`, so the spec and the walkthrough disagree. `GitHubHost` has only `build_argv` (`src/review_agent/host/github.py:118-127`), which builds GraphQL calls. `read_response` (`github.py:152`) validates a GraphQL envelope, so a list response fails with "response does not match the query". The design does not name an argv builder, a parser or an error type for this read. Fix: specify `gh api --hostname {host} repos/...`, a REST argv builder, and a parser for a list of rules.

Also raised in run 2: "The rules read does not name the host, which the architecture requires on every call" (project-documents/user/slices/102-slice.write-the-round.md:280)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The ghe.com confirmation the slice plan requires is deferred

The slice plan (`100-slices.review-loop.md:33`) says the slice 102 design "must first confirm, on github.com and on the ghe.com host," that the rule exposes the field and that the operator may read it. Line 96 confirms github.com only and moves ghe.com to walkthrough step 8. D9 handles the failure, but the plan makes the check a precondition of the design, not a late walkthrough step. Fix: record the ghe.com check as an open precondition for the Project Manager, with its result, before the design is approved.

Also raised in run 2: "The plan's ghe.com check is deferred, and the default ships unverified there" (project-documents/user/slices/102-slice.write-the-round.md:96)

Reviewer: haiku-xhigh, run 1

### [CONCERN] The `run_round` failure contract does not say what is raised and what is carried

Before step 5, `run_round` raises: refusals, a held lock, configuration, identity and the first host reads. From step 5, it carries failures in `RoundRun.failure` (line 258). Slice 103 is told it can "learn from its result whether a round was written" (line 411). The contract block has no `Raises:` section. The watcher must catch both channels, and must know that `RoundRefusedError` is an expected outcome while a lock `WorkspaceError` is not. `src/review_agent/round/run_dry_round.py:23-25` documents this split and the design should match it. Fix: add a `Raises:` block to the contract and list what is carried.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Types and signatures the code must change are undefined or inconsistent

- `RoundRun.context` is a `RoundContext`, which no section defines. `ReviewState` (`src/review_agent/review_state.py:20-29`) has the same fields, with `selection` required.
- `Worktree` needs the administrative directory and the index path for the overlay. Its constructor (`src/review_agent/workspace/worktree.py:30-37`) takes neither, and lines 350-354 do not list it.
- `read_change()` (`worktree.py:72-76`) takes no tree. Line 211 diffs against "that tree," and line 221 commits `change.tree`, so the tree must come from the last `tree_id()` call. Say so, or pass the tree in.
- The branch argument is `branch` at lines 233 and 333 but `base_ref` at line 280. Line 340 gives `request_review` a `PullRequest` where every other write takes a `ref`.
- `RoundRecordLookup.comment` (line 248) has no default, so the existing three-argument constructions break.

Fix: define these in the API section.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The changed-module list omits D4's changes, including the integrity snapshot

Line 378 lists the changed modules. D4 needs the overlay on every git call, which touches `workspace/refresh_clone.py:40-59`, `workspace/end_run.py:59-80`, `workspace/workspace_paths.py` (for the `index` path) and `workspace/git_version.py`. The snapshot is the case that matters: `capture_clone_snapshot` reads HEAD and refs with the isolated environment (`clone_snapshot.py:54-56`), which has no `GIT_DIR`. So it reads HEAD through the worker-writable `.git` file, which is the attack D4 closes. Line 213 says HEAD is read through the administrative directory, and the current code does not do that. Fix: add these modules to the changed list and pass the administrative directory and the index path into the snapshot.

Also raised in run 2: "The D4 overlay reaches more call sites than the "Changed here" list names, and the `Worktree` constructor is unspecified" (project-documents/user/slices/102-slice.write-the-round.md:378)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Block exit and the hand-off are not ordered

Step 11 runs inside the `open_worktree` block. When the block exits, slice 101's `open_worktree` compares the clone, removes the worktree and raises the first end-of-run failure (`src/review_agent/workspace/workspace.py:74-76`). If that happens after `finished` is written, or after the push, the design does not say whether D8 records it. If D8 records it, a `finished` round, or a pushed head, is replaced by a hand-off. If it escapes, the run prints no report for a round that was written and pushed. Step 10 ("record the hand-off and return") also does not say whether it runs inside the block. Fix: state the order, state whether end-of-run failures are recorded or raised, and add a test line for each.

Also raised in run 2: "Closing a round whose worktree cannot be removed overwrites its `finished` record" (project-documents/user/slices/102-slice.write-the-round.md:144-145)

Reviewer: haiku-xhigh, run 1

### [CONCERN] "The next run sees the same review again" is wrong after a started record

If the hand-off cannot be written after the started record, the record stays `started`. The next run is refused until `crashed_round_age_seconds` passes (lines 183-187; tests at lines 468 and 470). The line says the next run sees the same review again, so an operator who re-runs will be surprised. Fix: say the next run is refused until the crash age passes.

Reviewer: haiku-xhigh, run 1

### [CONCERN] No test line for pending reviews

D6 decides that a review without `submittedAt` is left out. Pending reviews are normal, since a reviewer may leave an unsubmitted review, so this case happens in normal use. The Test Cases list (lines 457-479) has no line for it. Fix: add a test line: "A pending review by an allowed reviewer is not the answered review."

Reviewer: haiku-xhigh, run 1

### [CONCERN] Proportionality: sections restate other documents and cases the tests already cover

Cut or reference these:
- `Database / Storage Schema` (359-365) restates slice 100's model. Line 361 says it is unchanged.
- `Special Considerations`, second bullet (514-515), restates architecture Authority.
- D4's "The problem" bullets (199-203) restate the slice plan's notes (`100-slices.review-loop.md:34`).
- D8's prose on a failed hand-off (262) and on Ctrl-C (264) repeats Test Cases 468-470.
- D3's last line (195) repeats Excluded (line 66).
- Success Criteria (384-411) repeats Test Cases and D10. Risk Assessment (485-491) repeats the "not run" notes in Interfaces Required (82-96).

Also raised in run 2: "Proportionality: the design restates the plan and the architecture where it could refer to them" (project-documents/user/slices/102-slice.write-the-round.md:199)

Reviewer: haiku-xhigh, run 1

### [FAIL] A hand-off written before the round starts does not name the review it answered

D8 says a failure before the started record appends a `handed_to_person` round "with the reason and no verdicts". It does not say the round carries `review_id` and `review_submitted_at`. The model allows omitting them (`src/review_agent/round_record/round.py:20`), so as written they are omitted. This is a normal path: a check, setup or worker failure after the reviews are read (walkthrough step 5, line 439) writes exactly this record. Excluded (line 66) leaves the retry decision to slice 103, but 103 can only avoid a retry if the record names the review (integration, line 371). The architecture says "the watcher does not retry the same review" (architecture line 68). With no review named, each poll sees the same review as new, starts another round, and records another hand-off until `round_limit` is reached. D3's nothing-to-answer rule (line 190) compares review ids and misreads these rounds too. Fix: state in D7/D8 that every round this run writes carries the answered review's id and time when one exists, and add a Test Cases line for a checks failure after the reviews are read.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The first step takes a lock in a directory that nothing creates

Step 1 takes `Workspace.run_lock()` before any read (line 127; D2, lines 174–177). `run_lock` opens `state_dir/lock` with `path.open("a")` (`run_lock.py:19–23`). The state directory is created only inside `open_worktree` (`src/review_agent/workspace/workspace.py:58`), and D2 moves the lock out of that method. On a machine where the state directory does not exist, every `respond`, dry or real, fails with "cannot open the lock" before anything else. Slice 101's dry run works on such a machine, so this is a regression on a fresh install. The identity read at step 2 also runs through `run_git`, which needs an existing working directory (`src/review_agent/workspace/run_git.py:16–35`), and the design names none. Existing tests assert the current order: `tests/test_run_dry_round.py:60` and `:101` and `tests/test_cli_respond.py:134` assert no state directory after a refusal or a nothing-to-answer run, and `tests/test_workspace_lock.py:45` asserts `open_worktree` creates the lock file. Fix: have the lock create the state directory, name the identity read's directory, update those assertions, and add a Test Case for a first run on an absent state directory.

Reviewer: haiku-xhigh, run 2

### [CONCERN] A crashed round on a pull request that has closed is never closed

The crash check runs after refusals 1–5 (line 183), and refusal 1 refuses any pull request that is not open (`src/review_agent/round/check_round_can_start.py:37–40`). If a person merges or closes the pull request after a crash, the started record stays started forever: every run is refused and nothing writes the hand-off. The architecture requires that every failure ends as a recorded hand-off, that the record is the source of truth, and that the measure counts it (architecture lines 39, 68, 81). Architecture steps 2 and 3 (lines 55–56) have the same ordering, so the parent has the gap too. Only a person editing the comment can end this state. Fix: close a crashed round before the open-state refusal (the record write does not touch the pull request), or define how the measure counts a started record past its age on a closed pull request. Either way, amend architecture steps 2–3 and change Test Case line 459.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Failures are written at once, not left for the next run, against the architecture's failure path

The architecture says a failure after the push "leaves the started record in place; the next run closes it" (architecture line 68). D8 writes the hand-off at once and keeps the architecture's path only for when that write also fails. The change is reasonable: the person sees the hand-off sooner, and the plan's "every failure ends as a recorded hand-off" is met either way. But the design should say it changes the parent's failure path, and the architecture should be amended to match.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Requesting a review is decided by the branch's rules when the key is absent, and rows 4–5 are new

Architecture step 12 requests a review "when the configuration says so" (architecture line 65), and Subsystem 2 lists "whether a re-review is requested and from whom" as configuration (line 32). D1 makes the branch's rules decide when `request_review` is absent (line 168). D9 rows 4–5 (lines 274–275) add two more reasons not to request, which line 279 admits the architecture does not contain. The plan asks for the rules read (plan line 33), so the behaviour is wanted, but the architecture has to be amended to match: step 12, the End Rule (lines 74–77), and the configuration list, which also lacks the new age key.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The D4 test requirement contradicts D5's use of the parent environment for `git config`

Line 401 requires that only `clone`, `fetch` and `push` get the parent's environment, and that every other git argument list is run with `GIT_DIR` and `GIT_COMMON_DIR` set. D5 (line 220) runs `git config --global --includes --get user.name` (and `user.email`) "with the parent's environment". That call is none of clone, fetch or push, and it names no repository, so the test as written fails on the design's own code. `git --version` (`src/review_agent/workspace/git_version.py:20–25`) is also outside the rule. Fix: name the non-repository calls and exempt them explicitly.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The worker can change the operator's global git config, which the parent's push and fetch then read

`build_isolated_env` copies `HOME` (`src/review_agent/workspace/build_isolated_env.py:13`), and the worker's shell runs as the same OS user. The isolated environment's `GIT_CONFIG_GLOBAL` hides the global file only from the worker's own git calls. The parent's `fetch` (`refresh_clone.py:44`) and the push (D5, line 223) run with the parent's environment and read `~/.gitconfig`. The command-line settings reset `credential.helper` and nothing else. A worker-written `url.<base>.insteadOf` would send the push to another host, and the record would then say `head_after` for a branch that did not move. The fetch is partly protected by the head check (`refresh_clone.py:60–64`); the push has no such check. Special Considerations (line 515) says the fixed push arguments stand between the worker and the push, which is not true of this path, and D4's "does not close" list (line 215) omits it. Fix: state the path there, and either read the operator's global config once at step 2 and point the parent's git calls at that copy, or compare those files after each worker call.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Pydantic response models are not named for three new host responses

Architecture Technology requires "Pydantic at every boundary: ... host responses" (architecture line 85). The new reads and writes are the submitted reviews (line 232), the four mutation payloads (lines 236–239, including `commentEdge`), and the rules response (line 280). The component table (line 109) names `host/github.py`, `github_mutations.py` and `github_rules.py`, but not `host/github_responses/`, where every response model lives (`src/review_agent/host/github_responses/__init__.py:26–29`), nor `github_mapping.py`, which must map the two new `PullRequest` fields. Fix: name the response models for each read and write, and add those modules to the table.

Reviewer: haiku-xhigh, run 2

### [NOTE] `SubmittedReview.state` is not used by any decision

The answered review uses `submitted_at` and the author only. Drop the field, or say what it is for (for example, excluding dismissed reviews).

Reviewer: haiku-xhigh, run 1

### [NOTE] `gh pr edit` has no stated error type or environment

The four GraphQL writes map to `HostWriteError` (line 241). `request_review` runs `gh pr edit`, and the design does not say which error a non-zero exit or a timeout raises, or whether it uses `gh_env()`. D8 would record it as a hand-off, but the type should be named.

Reviewer: haiku-xhigh, run 1

### [NOTE] The architecture does not list the branch-rules read

The architecture's host-port read list (architecture line 34) has no branch-rules read, and its step 12 (line 65) has no rows 4 and 5. Line 279 admits the second point. Update the architecture when the design is accepted.

Reviewer: haiku-xhigh, run 1

### [NOTE] Pagination of the rules endpoint is unaddressed

Line 88 says the endpoint returns every applicable rule, in a single read. GitHub's REST list endpoints are paginated, and this one's default page size is unverified here because this review had no network access. The design should page the read or say why one page is enough.

Reviewer: haiku-xhigh, run 1

### [NOTE] "Same function stopped after step 9" is not exact

A crashed round and a nothing-to-answer run return at steps 4 and 7 (lines 130 and 133), before step 9. Say that a dry run stops at the first return.

Reviewer: haiku-xhigh, run 1

### [NOTE] `crashed_round_age_seconds` is required for every command

`findings` never closes a round, but it loads the same required key, so an existing section stops `findings` too (walkthrough step 2). The architecture's rule that a missing required value is an error makes this consistent. The design also says nothing checks that the age exceeds a round's duration (line 166), and the code cannot check it. Separately, the `request_review_from` validator repeats `RepositoryConfig._check_logins` (`src/review_agent/config/repository_config.py:30-36`), and the two should share one function.

Reviewer: haiku-xhigh, run 1

### [NOTE] The rules read runs before the worker

Rows 4 and 5 are known only after the worker answers, so the read happens for every round that has a reviewer and no decided row. An unreadable endpoint then hands off rounds that would never request a review, such as an all-rejected round. State the trade-off, or move the read after the worker and before step 11.

Reviewer: haiku-xhigh, run 1

### [NOTE] `read_commit_identity` depends on the parent's global configuration in tests

The identity is read through the parent environment, so tests must control the operator's global configuration through the environment passed to `Workspace`. The design does not say which working directory `git config --global` runs in, and `run_git` requires one.

Reviewer: haiku-xhigh, run 1

### [NOTE] Walkthrough step 7 expects a model-dependent result

The step expects round 2 to push, which depends on the model changing a file. State the expected output as conditional on a change.

Reviewer: haiku-xhigh, run 1

### [NOTE] The report has no URL when the record write failed

D10 prints `Round record {the comment's URL}`. When the write failed before a comment existed, there is no URL. Say what the line shows.

Reviewer: haiku-xhigh, run 1

### [PASS] Existing-code claims that check out

These claims match the code: `run_lock` is taken inside `open_worktree` (`src/review_agent/workspace/workspace.py:59`); `before_findings` exists (`review_state.py:36`); `NotBuiltYetError` is used only by `cli.py:110-113` and defined at `errors.py:74`; `NETWORK_SUBCOMMANDS` holds `clone` and `fetch` (`build_git_args.py:8`); `read_change` uses `--cached` (`worktree.py:74-75`); `Change` has `stat` and `diff` only (`change.py:8-13`); `RoundRecordLookup` has three fields (`lookup.py:11-17`); and `render_round_record`, `find_round_record`, `login_in`, `unanswered_findings`, `escape_control_characters`, `ProcessWorker`, `run_setup` and `prepare_round` exist. The design's statement that D2 changes `open_worktree`, against slice 101's line 487, is acknowledged at line 179.

Reviewer: haiku-xhigh, run 1

### [NOTE] The API Contracts section omits functions and types the design depends on

`RoundRun.context` is typed `RoundContext`, which no section defines. `read_round_context`, `read_findings`, `write_round`, `decide_review_request`, `CommitIdentity` and `SubmittedReview` appear only in prose or the HostPort block. `ReviewState` (`src/review_agent/review_state.py:20–29`) already carries most of what `RoundContext` would, and `findings` and the report use it; the design should say which survives.

Reviewer: haiku-xhigh, run 2

### [NOTE] Where `Worktree.push` runs is inconsistent with slice 101

D5 says the push runs "on the clone". Slice 101's D3 (its line 217) says every `Worktree` method runs in the worktree. Name the directory in D5.

Reviewer: haiku-xhigh, run 2

### [NOTE] The end-of-run removal of the state `index` has no step

State Management says the index "is removed before each use and at the end of a run". `end_run` (`src/review_agent/workspace/end_run.py:22–56`) does not remove it, and no Data Flow step does. Assign the removal to `open_worktree`'s end-of-run path.

Reviewer: haiku-xhigh, run 2

### [NOTE] Timeouts and error types are missing for `gh pr edit` and the rules read

The four mutations inherit `GH_TIMEOUT_SECONDS` by implication ("as the reads do", line 241; `src/review_agent/host/github.py:110–115`). `request_review` (line 240) and the rules read (line 280) give neither a timeout nor an error type for a non-zero exit. D8 catches any `ReviewAgentError` (line 260), so the handling works, but the error type should be named.

Reviewer: haiku-xhigh, run 2

### [NOTE] The mutation error path would duplicate `read_response`, or the design should say how it reuses it

`read_response` treats a non-empty `errors` array and a non-zero exit as `HostError` (`src/review_agent/host/github.py:153–157`). D6 requires `HostWriteError` for the same two conditions on writes. Say whether the write path passes its error type into `read_response`, so the logic exists once, or whether it repeats it.

Reviewer: haiku-xhigh, run 2

### [NOTE] The rules call's branch is named three ways, and the design does not say which branch matters

D6 names `pushes_bring_review(ref, branch)` (line 233), the HostPort block says `branch` (line 333), D9 says `base_ref` (line 280), and the walkthrough reads the base branch (line 448). The push goes to the head branch, and the choice between base and head is not argued. Pick one name and justify the branch.

Reviewer: haiku-xhigh, run 2

### [NOTE] Tests that build `PullRequest` and `RoundRecordLookup` positionally will break, and no default is stated

`PullRequest` gains `id` and `base_ref`, and `RoundRecordLookup` gains `comment`. `tests/support/workspace_setup.py:19–31` and `tests/test_round_refusals.py:29–40, 51, 75` construct them positionally. Slice 101 said `PullRequest`'s new fields have no default and every test passes them (101 D2). This design should say the same for each new field.

Reviewer: haiku-xhigh, run 2

### [NOTE] `crashed_round_age_seconds` is unchecked, and the walkthrough sets it to 1

The design says the value must exceed a round's duration and that "nothing checks that" (line 166). The walkthrough then sets it to 1 (line 441). The run lock covers one instance only (line 177), so a second machine can see a live round as crashed. Consider a minimum, or state the risk in the walkthrough.

Reviewer: haiku-xhigh, run 2

### [NOTE] A dry run raises errors that a real run returns, and slice 103 must catch both

D8 makes a real run return failures in `RoundRun.failure`, while a dry run raises them (line 265). Refusals, lock errors and identity errors raise in both modes. Slice 103 calls `run_round` per pull request, so it must catch raised `ReviewAgentError`s as well as read `failure`. Say so in Integration Points.

Reviewer: haiku-xhigh, run 2

### [NOTE] Walkthrough expectations depend on the model's verdicts

Step 3 expects "resolved 1", and step 7 expects "round 2 pushes" and a review request. A rejected-only answer pushes nothing, and row 5 then gives no request (line 275). These are model outputs. The walkthrough should say what the other verdicts produce, as slice 101's walkthrough does.

Reviewer: haiku-xhigh, run 2

### [NOTE] `pushes_bring_review` puts a single host product's behaviour on the host port

The port method is named generically, but its meaning is "a push already gets a review", which is one GitHub product's behaviour. D9 and the walkthrough both say the rule is about Copilot. The Copilot mapping lives in `github_rules.py`, which is right; the port name and contract should say what the host reports.

Reviewer: haiku-xhigh, run 2

### [NOTE] Rules are read before the worker, so a rules error blocks a round that would not request a review

Step 8 reads the rules before the worker (line 134), and an unreadable rules response is a hand-off before any work (line 282). Rows 4 and 5 (lines 274–275) mean no request is made whatever the rules say, so a round that ends in a needs-a-person verdict can still fail on an unread rules response. Either read the rules after the verdicts, or state that this error is accepted.

Reviewer: haiku-xhigh, run 2

### [NOTE] Two decided edge cases have no Test Cases line

A review with no `submittedAt` is left out (line 232), and a copilot rule without `parameters` is not a push-triggers-review rule (line 280 leaves this unstated). Neither has a Test Cases line. Both are rare in normal use, so these are notes.

Reviewer: haiku-xhigh, run 2

### [NOTE] A crashed round after a successful push keeps no `head_after`

D3 says a crashed round's "heads stay as written" (line 188). If the push succeeded and the replace did not, the record has `head_before` but no `head_after`, although the branch moved. Architecture Subsystem 7 asks for "the head before and after". A person reading the record cannot see the pushed commit. Consider reading the branch head at closure, or state the gap.

Reviewer: haiku-xhigh, run 2

### [PASS] The layer directions hold

The new `round/` modules depend on `host/port`, `workspace` and `review_state`, as `run_dry_round` does now (`src/review_agent/round/run_dry_round.py:9–15`). `review_request.py` is a pure function of values. The host code does not import `round/`, and `cli.py` remains the only place that builds the host, the workspace and the worker.

Reviewer: haiku-xhigh, run 2

### [PASS] The walkthrough's record edit matches what the code writes

`render_round_record` writes `record.model_dump_json()` (`src/review_agent/round_record/render.py:25`), which is compact, so the search string `"state":"handed_to_person"` appears exactly as walkthrough step 6 expects. The `Round` model needs no change for D7: it already has `review_id`, `verdicts`, `head_after` and `reason` (`src/review_agent/round_record/round.py:13–26`).

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 34725 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 175
- Tokens — prompt / cached / cache write / completion / reasoning: 5548366 / 5031798 / 516478 / 370692 / not computed
- Duration: 1621.2 s
- Cost: $1.42
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
