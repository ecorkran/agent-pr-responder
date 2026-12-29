---
docType: review
layer: project
reviewType: tasks
slice: write-the-round
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/tasks/102-tasks.write-the-round.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: 1012f5f4579ec61e1db209ef693dfd84bb52b728
reviewedBlob: 998398ef35bff24b52ea60d4e25cc6ea4b0341f4
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/tasks/102-tasks.write-the-round.md"
    chars: 46448
    sha256: 7b3881b8eebf60408ea2723b8c5fd94d0714828ccd85d49f9499c29e0800210f
    whole: true
  - key: against
    path: "project-documents/user/slices/102-slice.write-the-round.md"
    chars: 49832
    sha256: da91a0c22a75b7047b33ac9cd4e49b02c23e504d19634a5dfa2f2550f6901ade
    whole: true
filesRead:
  - "src/review_agent/errors.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/workspace/workspace_paths.py"
  - "tests/support/config_text.py"
  - "tests/test_round_refusals.py"
  - "tests/support/dry_round_setup.py"
  - "src/review_agent/round/run_dry_round.py"
  - "src/review_agent/round_record/lookup.py"
  - "tests/support/replaying_runner.py"
  - "src/review_agent/review_state.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/run_git.py"
  - "src/review_agent/workspace/refresh_clone.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/workspace/run_lock.py"
  - "src/review_agent/workspace/build_git_args.py"
  - "tests/test_workspace_lock.py"
  - "tests/support/workspace_setup.py"
  - "tests/support/git_repos.py"
  - "tests/support/round_setup.py"
  - "tests/test_workspace_clone.py"
  - "src/review_agent/workspace/git_version.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "tests/support/recording_runner.py"
  - "src/review_agent/workspace/constants.py"
  - "src/review_agent/round/prepare_round.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/round/dry_round.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/github_mapping.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/github_responses/pull_request_node.py"
  - "src/review_agent/host/github_responses/__init__.py"
  - "tests/test_github_calls.py"
  - "tests/test_github_queries.py"
  - "tests/test_imports.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/verdict.py"
  - "tests/support/scripted_worker.py"
  - "tests/test_round_commands.py"
  - "tests/test_run_dry_round.py"
  - "tests/test_cli_respond.py"
  - "src/review_agent/respond_report.py"
  - "tests/support/dry_rounds.py"
  - "tests/test_workspace_args.py"
  - "tests/test_review_state.py"
  - "tests/test_worktree.py"
  - "tests/test_clone_snapshot.py"
  - "tests/test_config.py"
  - "tests/test_workspace_worktree.py"
  - "tests/test_github_host.py"
  - "tests/test_github_responses.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/parse.py"
  - "src/review_agent/round_record/render.py"
  - "DEVLOG.md"
  - "src/review_agent/workspace/change.py"
  - "tests/support/gh.py"
  - "src/review_agent/host/port/pull_request_comment.py"
  - "src/review_agent/config/load.py"
  - "tests/test_respond_report.py"
  - "src/review_agent/findings_report.py"
  - "src/review_agent/round/prepared_round.py"
  - "src/review_agent/round/round_commands.py"
  - "src/review_agent/round/__init__.py"
  - "src/review_agent/findings/select.py"
  - "src/review_agent/host/port/review_thread.py"
  - "src/review_agent/workspace/state_dir.py"
  - "src/review_agent/workspace/file_operations.py"
  - "tests/test_findings_report.py"
  - "tests/test_prepare_round.py"
  - "src/review_agent/round_record/__init__.py"
searches:
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review-agent/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review_agent/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/102-*.md in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/workspace/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/{config,round,round_record,process,host}/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep round_limit\\s*=|REQUIRED_KEYS|repository_config\\(|section\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \\bWorktree\\(|\\bPullRequest\\(|RoundRecordLookup\\(|\\bChange\\(|\\bReviewState\\(|\\bDryRound\\b|\\bRoundRun\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep command_timeout_seconds|reviewers = |\\[repositories in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep open_worktree\\(|run_git\\(|run_git_result\\(|read_change\\(|capture_clone_snapshot\\(|end_run\\(|\\.lock\\b|run_lock\\(|state_dir|tree_id\\(|snapshot_commit\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep RepositoryConfig\\(|model_copy|round_setup|command_timeout_seconds=1 in /Users/manta/source/repos/manta/agent-kit"
  - "list_files tests/fixtures/**/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep def render_round_record|SCHEMA_VERSION\\s*=|def login_in|class RoundRecord\\b|rounds:|schema_version in /Users/manta/source/repos/manta/agent-kit/src/review_agent"
  - "grep state\\.|lookup|round_record|ReviewState|\\.ref\\b|\\.repository\\b|\\.operator\\b in /Users/manta/source/repos/manta/agent-kit/src/review_agent/findings_report.py"
  - "grep FindingError|comments_truncated|NETWORK_SUBCOMMANDS|build_git_args\\(\\[|before_findings|read_response|_exit_error|RUNNER_ERRORS in /Users/manta/source/repos/manta/agent-kit"
  - "grep NotBuiltYetError|scratchpad|DEVLOG|nothing to do|Would do|cached|staged|iterdir|\\.lock\\b in /Users/manta/source/repos/manta/agent-kit"
  - "list_files DEVLOG.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep NotBuiltYetError|scratchpad in /Users/manta/source/repos/manta/agent-kit"
  - "grep respond|read_response|GitHubHost|Workspace\\(|open_worktree|PullRequest|Worktree|run_git|read_pages in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep calc\\.py|pull/\\d+|scratch in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "grep review-agent-scratch|calc\\.py in /Users/manta/source/repos/manta/agent-kit/project-documents/user"
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "grep run_git|run_git_result in /Users/manta/source/repos/manta/agent-kit"
  - "list_files src/review_agent/workspace/*.py in ."
  - "grep class \\w+\\((Protocol|HostPort)\\)|def read_comments|def read_review_threads|HostPort\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\b(end_run|capture_clone_snapshot|WorkspacePaths\\(|\\.lock\\b|open_worktree\\(|Worktree\\(|read_change\\(|tree_id\\(|snapshot_commit\\(|clone_snapshot\\(|Change\\(|RoundRecordLookup\\(|PullRequest\\(|ReviewState\\(|DryRound\\(|local_workspace\\(|Workspace\\(|read_review_state\\(|before_findings|check_round_can_star\u2026 in /Users/manta/source/repos/manta/agent-kit"
  - "grep read_response|read_pages|_exit_error|build_argv|gh_env|GH_TIMEOUT|HostError|from review_agent.host|PullRequestNode|PullRequest\\b|ReviewThread\\(|CommentNode|github_responses in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep THREAD_COMMENTS_LIMIT|raise FindingError|def select_findings|def unanswered_findings|class RoundState|class Verdict|def render_round_record|STARTED|HANDED_TO_PERSON|NEEDS_PERSON in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep review-agent-scratch|calc\\.py|scratchpad|pr1|DEVLOG in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "list_files **/DEVLOG.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep round_limit|crashed|request_review|reviewers in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.dry-round.md"
  - "grep scratch|calc\\.py|#[0-9]+|pull/[0-9]+ in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "grep scratch|calc\\.py|workflow|review comment in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "list_files tests/fixtures/github/* in /Users/manta/source/repos/manta/agent-kit"
  - "grep NotBuiltYet|exists yet|\"respond\"|respond\\b.*--dry-run|test_run_dry_round|DryRound|dry_round in /Users/manta/source/repos/manta/agent-kit"
  - "grep NotBuiltYet|exists yet|DryRound|dry_round|run_dry_round in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep NotBuiltYet|exists yet|DryRound|dry_round|run_dry_round|nothing to do|Would do|finished, nothing in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep --cached|index|stage|git add|add --all|GIT_INDEX|read-tree|write-tree in /Users/manta/source/repos/manta/agent-kit/tests"
turns: 181
promptTokens: 10242673
cachedTokens: 9648914
cacheWriteTokens: 593641
completionTokens: 379449
durationSeconds: 1586.5
costUsd: 1.722894
runId: run-20261130-p5-422350a6
squadronVersion: 0.24.43
findings:
  - id: F001
    severity: concern
    category: sequencing
    summary: "A crashed round is closed before the writer that closes it exists"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:375-381"
  - id: F002
    severity: concern
    category: error-handling
    summary: "A real run's round failure never reaches the exit path"
    location: "src/review_agent/cli.py:119-121"
  - id: F003
    severity: concern
    category: tests
    summary: "Existing tests whose pinned behavior D3 and D10 reverse are not named"
    location: "tests/test_cli_respond.py:117"
  - id: F004
    severity: concern
    category: duplication
    summary: "Task 23 asks for test helpers that already exist"
    location: "tests/support/scripted_worker.py:25"
  - id: F005
    severity: concern
    category: duplication
    summary: "Task 20 writes an in-memory host that Task 23 then duplicates"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:274"
  - id: F006
    severity: concern
    category: error-handling
    summary: "A review by a deleted account would fail every read of the reviews"
    location: "src/review_agent/host/github_mapping.py:80"
  - id: F007
    severity: concern
    category: scope
    summary: "Task 3 bundles five separable changes at effort 4/5"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:70-88"
  - id: F008
    severity: concern
    category: scope
    summary: "Task 24 bundles three independent helpers with an eight-step writer at effort 4/5"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:311-328"
  - id: F009
    severity: concern
    category: scope
    summary: "Task 28 is too large, and its single function would break the size rule"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:371-392"
  - id: F010
    severity: concern
    category: logic-error
    summary: "Report treats a carried FindingError as a crashed round"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:356"
  - id: F011
    severity: concern
    category: missing-interface
    summary: "write_round's \"run's clone snapshot\" has no source"
    location: "src/review_agent/round/prepared_round.py:22"
  - id: F012
    severity: concern
    category: test-coverage
    summary: "Task 30 has no test for four hand-off cases the design lists"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:407"
  - id: F013
    severity: concern
    category: test-coverage
    summary: "The dry-run no-commit check cannot detect a commit"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:403"
  - id: F014
    severity: concern
    category: test-coverage
    summary: "The pending-review case cannot reach answered_review"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:209"
  - id: F015
    severity: note
    category: tests
    summary: "Task 28 does not say where the reviews read goes in `host_calls`"
    location: "tests/support/dry_round_setup.py:60"
  - id: F016
    severity: note
    category: types
    summary: "Task 17 passes a value of undeclared type that Task 24 makes optional"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:247"
  - id: F017
    severity: note
    category: docs
    summary: "Task 31 states the `--dry-run` help wrongly"
    location: "src/review_agent/cli.py:104"
  - id: F018
    severity: note
    category: completability
    summary: "Task 15's fixture names and manual steps are unresolved"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:224"
  - id: F019
    severity: note
    category: error-handling
    summary: "An empty HOME would corrupt the reason's text"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:315"
  - id: F020
    severity: note
    category: test-coverage
    summary: "Two D5 paths have no test"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:333-342"
  - id: F021
    severity: note
    category: test-coverage
    summary: "The Integration Requirements are verified only indirectly"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:398"
  - id: F022
    severity: note
    category: fixtures
    summary: "Re-recording the pull-request fixture may break pinned assertions"
    location: "tests/test_github_host.py:40"
  - id: F023
    severity: note
    category: tests
    summary: "Task 1 does not name the `FULL_SECTION` literal"
    location: "tests/test_config.py:15"
  - id: F024
    severity: note
    category: completability
    summary: "Task 4's admin-directory test needs a hook the task does not describe"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:98"
  - id: F025
    severity: note
    category: format
    summary: "Formatting: missing checkboxes"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:173"
  - id: F026
    severity: note
    category: design-consistency
    summary: "The Context Summary overstates the design's component list"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:36"
  - id: F027
    severity: note
    category: design-consistency
    summary: "The design and the task file disagree in three places"
    location: "project-documents/user/slices/102-slice.write-the-round.md:83"
  - id: F028
    severity: note
    category: clarity
    summary: "The admin-directory refusal test has no seam"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:98"
  - id: F029
    severity: note
    category: clarity
    summary: "\"The scratchpad directory\" is not defined"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:224"
  - id: F030
    severity: note
    category: existing-tests
    summary: "Other test Workspaces keep the developer's global git configuration"
    location: "tests/test_run_dry_round.py:37"
  - id: F031
    severity: note
    category: test-coverage
    summary: "The slice 103 integration requirement has no test"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:397"
  - id: F032
    severity: note
    category: clarity
    summary: "SubmittedReview's author may be null, and the task does not say so"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:198"
  - id: F033
    severity: note
    category: existing-tests
    summary: "The replay order of the reviews read is not stated"
    location: "tests/support/dry_round_setup.py:60"
  - id: F034
    severity: note
    category: design-risk
    summary: "A persistent FindingError writes a new hand-off round on every run"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:380"
  - id: F035
    severity: note
    category: clarity
    summary: "If both the push and the read fail, git's error is dropped"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:322"
  - id: F036
    severity: note
    category: clarity
    summary: "HOME may be unset"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:315"
  - id: F037
    severity: note
    category: sizing
    summary: "Proportionality: 34 tasks, five of them one-bullet test tasks"
    location: "project-documents/user/tasks/102-tasks.write-the-round.md:61"
---

# Review: tasks — slice 102

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 22 findings | $0.9035 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 22 findings | $0.8162 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 21 → 14 findings | $0.0032 |

## Findings

### [CONCERN] A crashed round is closed before the writer that closes it exists

Task 28 step 4 closes a crashed round "with one write", but step 5 builds the `RoundRecordWriter` after the reviews read. The task names no writer for step 4, so the executor must invent one. The round number and verdicts come from the record read in step 3, so a writer built from `context` at step 3 would work. The task should say which writer closes the round, and when it is built.

Also raised in run 2: "The crashed-round close uses a writer that step 5 builds" (project-documents/user/tasks/102-tasks.write-the-round.md:379)

Reviewer: haiku-xhigh, run 1

### [CONCERN] A real run's round failure never reaches the exit path

The current command raises `prepared.failure` only on the dry-run path (cli.py:120-121). The design's `RoundRun.failure` contract says every error from step 7 on is carried there (design lines 360-362), and Task 31 line 428 says `respond` raises `run.failure`. Task 28 step 10 (line 385) says only "the hand-off, inside the block" and never says `prepared.failure` is copied to `failure`. Read literally, a real run whose worker or checks failed exits 0 with no `error:` line, which contradicts the exit-1 requirement.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Existing tests whose pinned behavior D3 and D10 reverse are not named

- `test_cli_respond.py:117` (the "started" row) uses a round dated 2026-11-27 (line 85). Once Task 31 passes the real clock, D3 turns that round into a crashed round. The dry run then exits 0, not 1, and the row fails. Task 32 names only the "without `--dry-run`" test.
- `test_cli_respond.py:143` asserts "write the round record: finished, nothing to do". D10 replaces that wording, and no task names this test.
- `test_round_refusals.py:78` and `:106-109` use the same 2026-11-27 date. Task 21 line 287 says the file "passes now" without saying which `now`. Their outcome depends on that choice.
- Task 21 line 287 names the wrong reversal. No existing test pins "record error after permission". The reversal that breaks tests is the crashed round returning before refusals 1 to 4.

The file's own rule requires each such test to be noted under its task, with its decision.

Also raised in run 2: "Task 21 understates which tests D3 changes" (project-documents/user/tasks/102-tasks.write-the-round.md:287)
Also raised in run 2: "Two changed assertions in test_cli_respond.py are not noted" (tests/test_cli_respond.py:117)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 23 asks for test helpers that already exist

`tests/support/scripted_worker.py` already has `ScriptedWorker` (plays steps and records prompts), `answer_message` (fenced verdicts keyed by thread id) and `write`. `tests/support/dry_round_setup.py:73-74` has `RejectingWorker`. Task 23 line 305 asks for a new "ScriptedWorker answering given verdicts for given thread ids". It should extend the existing helpers.

Also raised in run 2: "Task 23 duplicates the existing ScriptedWorker and repository helper" (tests/support/scripted_worker.py:26)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 20 writes an in-memory host that Task 23 then duplicates

Task 20 says "an in-memory host written for this test file (the full recording host comes in Task 23)". Task 23 comes after Task 20, so two `HostPort` fakes will exist. Move the recording host before Task 19, or have Task 20 use a support module that Task 23 extends.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A review by a deleted account would fail every read of the reviews

Task 13 line 198 maps `author { login }` as required and says nothing about a null author. GitHub returns `author: null` for deleted accounts. The existing code treats the author as optional: `PullRequestNode.author` is `Author | None` (pull_request_node.py:20), `_login` returns None, and `login_in` takes `str | None`. If `ReviewNode` requires the author, one deleted reviewer makes `read_reviews` raise `HostError` on every run for that pull request. The task should make the author optional, type `SubmittedReview.author_login` as `str | None`, and add a test.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 3 bundles five separable changes at effort 4/5

It adds the overlays and the `run_git` keyword, changes every `run_git` call site (refresh_clone.py, workspace.py, git_version.py, clone_snapshot.py, worktree.py), adds `admin_dir.py`, changes the `Worktree` constructor and its four construction sites, rewrites `tree_id`, and changes two function signatures. Split it into (a) overlays, the keyword and call sites, and (b) admin directory, constructor, `tree_id`, and the end-run and capture signatures.

Also raised in run 2: "Task 3 bundles about a dozen separate changes" (project-documents/user/tasks/102-tasks.write-the-round.md:70)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 24 bundles three independent helpers with an eight-step writer at effort 4/5

`hand_off_reason`, `needs_person_reason`, `WrittenRound`, the commit-message template and the `Workspace` accessors do not depend on the eight-step `write_round`. Put them in their own task, which Task 25 can then test on its own.

Also raised in run 2: "Task 24 bundles four modules and a ten-parameter, eight-step function" (project-documents/user/tasks/102-tasks.write-the-round.md:311)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 28 is too large, and its single function would break the size rule

Task 28 covers Data Flow's twelve steps, D8's hand-off rules, the crashed-round and nothing-to-answer writes, removing `run_dry_round.py`, the CLI wiring and the test replays, all at effort 4/5. The project rule asks for functions near 50 lines, and one `run_round` holding these steps will exceed it. Split the dry-run path (steps 1 to 6 and 9) from the real-run writes and hand-offs (steps 7 and 10 to 12), and name the helpers.

Also raised in run 2: "run_round is one function over twelve steps, the hand-off and the catch" (project-documents/user/tasks/102-tasks.write-the-round.md:371)

Reviewer: haiku-xhigh, run 1

### [CONCERN] Report treats a carried FindingError as a crashed round

Task 26 says "`selection` none means a crashed round". The slice design (`102-slice.write-the-round.md:410`) sets `selection` to none when the run ended before findings were read. A real run's `read_findings` can raise FindingError for a thread over the comment limit (`src/review_agent/findings/select.py:48-51`, reached from `select_findings`). That run has selection none and `failure` set, so the rule would print `closed round n: handed to a person (crashed)` for a hand-off. Name the crashed case with its own marker, or check `failure` before `selection`.

Reviewer: haiku-xhigh, run 2

### [CONCERN] write_round's "run's clone snapshot" has no source

Task 24 (task file line 318) takes "the run's clone snapshot" and compares it with HEAD in step 1. `PreparedRound` has no snapshot field. `prepare_round` keeps its pre-worker baseline in a local (`src/review_agent/round/prepare_round.py:74`), and `open_worktree` keeps `snapshot` local (`src/review_agent/workspace/workspace.py:68`). Neither Task 24 nor Task 28 says where `run_round` gets the value. Name the source and carry it in the result, for example as a `baseline` field on `PreparedRound`. Say that it is the pre-worker snapshot.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 30 has no test for four hand-off cases the design lists

Task 25 tests `write_round`'s errors. Task 30 does not test the `run_round` outcome for these cases:

- The remote branch moved before the push: hand-off with git's first line, exit 1 (slice design line 518).
- A reply on the second of three threads fails: hand-off naming the thread, exit 1 (line 523).
- A failed push, which Success Criteria names as a hand-off (line 432).
- A `prepare_round` failure other than checks-twice. Success Criteria (line 432) says "each failure `prepare_round` carries".

Add these to Task 30.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The dry-run no-commit check cannot detect a commit

Success Criteria (slice design line 433) say a dry run "makes no commit and no push". Task 29 asserts "no commit object reachable from the origin". A commit made in the clone during a dry run would be unreachable from the origin, so the check cannot see it. Assert on the runner's calls instead: no `commit-tree` call that carries the operator's identity.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The pending-review case cannot reach answered_review

`answered_review` takes `SubmittedReview`s, and `read_reviews` drops nodes with a null `submittedAt` (task line 198). A pending review never reaches `answered_review`, so "a pending review ..., leaves the submitted one as the answered review" (slice design line 512) passes trivially. Specify it through `read_reviews`: replay a page with a pending node and a submitted node, then call `answered_review`.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 28 does not say where the reviews read goes in `host_calls`

The replaying runner matches calls strictly in order (tests/support/replaying_runner.py:74-82). The reviews read must come after the comments read and before the threads read (Task 28 step 5). Task 28 line 390 says only "gains the reviews read". `test_cli_respond.py:69-103` slices `host_calls(...)[:3]` and indexes `calls[1]` and `calls[2]`, so the position matters.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 17 passes a value of undeclared type that Task 24 makes optional

`decide_review_request` takes `pushes_bring_review` with no declared type. Task 24 line 318 has `write_round` pass "the `pushes_bring_review` value (or none)". Pyright will flag a `None` passed to a `bool` parameter. Declare `bool | None`, or say what the caller passes.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 31 states the `--dry-run` help wrongly

Task 31 line 428 says the `--dry-run` help "still says it writes nothing". The current help is "Judge and fix in a worktree and print what would be written." Correct the instruction.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 15's fixture names and manual steps are unresolved

"Save each response as `tests/fixtures/github/{name}.json`" leaves the five names undefined, so Task 16 cannot name the fixtures it loads. "The scratchpad directory" is not defined in this repository or in the design. The task also does not say which comment `updateIssueComment` updates; presumably it is the one `addComment` created.

Reviewer: haiku-xhigh, run 1

### [NOTE] An empty HOME would corrupt the reason's text

`hand_off_reason` replaces the home directory with `~`. If HOME is empty, `str.replace("", "~")` inserts `~` between every character. Task 24 says the value comes from the parent environment's HOME but not what happens when it is unset or empty. It should fail, or skip the replacement, rather than fall back silently, per the project rule.

Reviewer: haiku-xhigh, run 1

### [NOTE] Two D5 paths have no test

Design D5 says a failing `read_branch_head` leaves `head_after` absent (design line 250), and a head that differs from the commit after a push that returned is a `PushFailedError` (lines 247-249). Neither is in the Test Cases list, and Task 25 does not test either. Add one test for each.

Reviewer: haiku-xhigh, run 1

### [NOTE] The Integration Requirements are verified only indirectly

Design line 462 says `findings` prints the round record the round wrote. Task 29 checks only `find_round_record`. Design line 463 says slice 103 learns from `run_round`'s result whether a round was written, and no test asserts `RoundRun.written`. Add a test that renders the findings report from the host's comments, and one that asserts `written` on a real run.

Reviewer: haiku-xhigh, run 1

### [NOTE] Re-recording the pull-request fixture may break pinned assertions

Task 13 line 197 re-records `pull-request.json` live. Existing tests pin values from it: state MERGED, author `babakks`, head ref, `isCrossRepository` false, and `viewerPermission` READ (`test_github_host.py:40-50` and `:145-151`, `test_github_responses.py:66-75`). If the live response differs, these fail. Task 14 should say to update them with the fixture.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 1 does not name the `FULL_SECTION` literal

`FULL_SECTION` is a literal section without the new key. `VALID` includes it (line 31), and `test_full_section_loads` (line 212) uses it directly. Task 1 names `VALID` and the per-key table (`BASE_LINES`, lines 167-174), so this is implied but not stated.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 4's admin-directory test needs a hook the task does not describe

The test must rewrite the worktree's `.git` file after `worktree add` and before `_prepare` reads it. That needs a runner wrapper that acts after the `worktree add` call, for example a `RecordingRunner` `before_each` hook. The task does not say so.

Reviewer: haiku-xhigh, run 1

### [NOTE] Formatting: missing checkboxes

The file's convention is a `[ ]` on every item and subitem. Line 173 is a sub-bullet without one. Task 24 (lines 319-326) and Task 28 (lines 376-387) use numbered steps without them.

Reviewer: haiku-xhigh, run 1

### [NOTE] The Context Summary overstates the design's component list

Line 36 says the design's Component Structure "lists every file that changes". Several files the tasks create are not in it: `workspace/repository_env.py`, `workspace/admin_dir.py`, the `CommitIdentity` and `RunLock` files, `round/answered_review.py`, `round/hand_off_reason.py` and `round/written_round.py`. Task 24 line 317 also puts `WrittenRound` in its own file, but design line 120 places it in `write_round.py`.

Reviewer: haiku-xhigh, run 1

### [NOTE] The design and the task file disagree in three places

(1) Interfaces Required says "the first run of each is the walkthrough" (line 83). Implementation Notes step 5 (line 555) says each write is run once by hand first, and Task 15 follows step 5. (2) The API Contracts for `Worktree.__init__` (lines 399-402) omit the parent-environment argument that Task 11 line 173 adds. (3) The `RoundRun` contract (line 410) omits `review_request`, which Task 26 line 352 adds. The design should match what the tasks build.

Reviewer: haiku-xhigh, run 1

### [NOTE] The admin-directory refusal test has no seam

Task 4 needs a `.git` file that names a directory outside `{clone}/worktrees`, read after `worktree add`. `RecordingRunner.before_each` runs before a call, so it cannot rewrite the file after `worktree add`. Name the seam, for example a runner wrapper that runs `worktree add` for real and then rewrites `.git`.

Reviewer: haiku-xhigh, run 2

### [NOTE] "The scratchpad directory" is not defined

No document in the repository defines it. Name the path, or say where the clone goes.

Reviewer: haiku-xhigh, run 2

### [NOTE] Other test Workspaces keep the developer's global git configuration

The rule at task line 45 requires every test Workspace to set `GIT_CONFIG_GLOBAL`. `workspace_for` here, and the `Workspace(...)` calls at `tests/test_workspace_lock.py:37` and `:120`, pass `dict(os.environ)`. Task 11 changes only `local_workspace`. The general rule covers these, so this is a note. Name them in Task 11 so the change is not missed.

Reviewer: haiku-xhigh, run 2

### [NOTE] The slice 103 integration requirement has no test

The slice design's Integration Requirements (line 463) say slice 103 can learn from the result whether a round was written. No task asserts `RoundRun.written` after a full round. Add that assertion to Task 29's full-round test.

Reviewer: haiku-xhigh, run 2

### [NOTE] SubmittedReview's author may be null, and the task does not say so

A deleted account has no `author`. The existing `_login` returns None in that case (`src/review_agent/host/github_mapping.py:80-82`). Say that `author_login` is `str | None`, and that `login_in` must accept None.

Reviewer: haiku-xhigh, run 2

### [NOTE] The replay order of the reviews read is not stated

The replaying runner is strict about order. Task 28 says `host_calls` "gains the reviews read", but the read sits between the comments and the threads (Data Flow step 5), so its position matters. Say so.

Reviewer: haiku-xhigh, run 2

### [NOTE] A persistent FindingError writes a new hand-off round on every run

D8 makes a FindingError a hand-off. A run after a hand-off reads the record again and starts a new round, so a thread over the limit uses up one round per run until `round_limit` refuses. Task 30 tests one run only. Keep the design as it is, but add a second-run test or name the trade-off.

Reviewer: haiku-xhigh, run 2

### [NOTE] If both the push and the read fail, git's error is dropped

Task 24 says "The read raised: raise its error". If the push also failed, git's stderr is lost. Say which error is raised and whether git's is carried.

Reviewer: haiku-xhigh, run 2

### [NOTE] HOME may be unset

`Workspace.home` comes from the parent environment's `HOME`. The general rules forbid silent fallbacks, so say what happens when `HOME` is absent: raise, or omit it from the reason.

Reviewer: haiku-xhigh, run 2

### [NOTE] Proportionality: 34 tasks, five of them one-bullet test tasks

Tasks 2, 6, 8, 10 and 22 are one-bullet test tasks at effort 1/5. Each could merge into its implementation task, keeping its commit marker. The test-with pattern still holds after a merge. This is optional.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 17946 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 181
- Tokens — prompt / cached / cache write / completion / reasoning: 10242673 / 9648914 / 593641 / 379449 / not computed
- Duration: 1586.5 s
- Cost: $1.72
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

1. [concern] Crashed round closed before the writer exists — Decided: Task 31 step 3 builds the `RoundRecordWriter` from the context right after `read_round_context`; it closes a crashed round at step 4 and writes every round after.
2. [concern] Real run's round failure never reaches the exit path — Decided: Task 33 step 10 records the hand-off and carries `prepared.failure` in `RoundRun.failure`; Task 35 raises `run.failure`.
3. [concern] Existing tests reversed by D3 and D10 not named — Fixed: Task 23 passes a `now` within the age of `STARTED_AT` and names the correct reversal (crashed round before refusals 1 to 4; no existing assertion changes); Task 29 notes `test_nothing_to_answer` (D10 wording); Task 31 notes the "started" row of `test_each_refusal_exits_1` and `test_nothing_to_answer` (D3, real clock and reviews read); Task 36 names `test_without_dry_run_exits_before_any_call`.
4. [concern] Task 23 asks for helpers that already exist — Fixed: the test-infrastructure task (now Task 20) reuses `ScriptedWorker`, `answer_message`, `write` and `round_setup.repository`; only the clock, origin branch and push-timeout runner are new.
5. [concern] Task 20 writes an in-memory host that Task 23 duplicates — Fixed: the recording host moved before the writer (now Task 20); the writer tests (Task 22) use it.
6. [concern] A review by a deleted account fails every reviews read — Decided: Task 14 makes `ReviewNode.author` optional and `SubmittedReview.author_login` `str | None`; Task 15 tests a null author and that it is never the answered review.
7. [concern] Task 3 bundles five changes — Fixed: split into Task 3 (overlays, required keyword, clone call sites) and Task 4 (admin directory, constructor, worktree overlay, `tree_id`, snapshot and `end_run` signatures); one commit after the tests (Task 5).
8. [concern] Task 24 bundles helpers with the writer — Fixed: Task 25 holds `hand_off_reason`, `needs_person_reason`, the commit message, `WrittenRound` and the `Workspace` accessors, tested in Task 26 with its own commit; `write_round` is Task 27.
9. [concern] Task 28 too large; one function breaks the size rule — Fixed: Task 31 (dry path and short runs, helpers in `short_runs.py`) and Task 33 (real writes and hand-offs, `answer_in_worktree.py` and `hand_off.py`); `run_round` kept near 50 lines; tests split into Tasks 32 and 34 under one commit.
10. [concern] Report treats a carried FindingError as a crashed round — Decided: Task 29 prints the failure form whenever `failure` is set; the crashed line only for a run with no failure and `selection` none. Task 30 tests it.
11. [concern] write_round's clone snapshot has no source — Decided: Task 27 adds `PreparedRound.baseline`, the pre-worker snapshot `prepare_round` already takes; `write_round` compares a new snapshot with it.
12. [concern] Task 30 lacks four hand-off cases — Test: Task 34 adds the remote branch moved (failed push), the reply on the second of three threads, and a worker with no valid answer twice as another carried `prepare_round` failure.
13. [concern] Dry-run no-commit check cannot detect a commit — Test: Task 32 asserts on a `RecordingRunner`: no `commit-tree` with the operator's identity and no `push`.
14. [concern] Pending-review case cannot reach answered_review — Test: Task 15 replays a page with a pending and a submitted review through `read_reviews`, then calls `answered_review`.
15. [note] Where the reviews read goes in `host_calls` — No change: Data Flow step 5 fixes the order (after the comments, before the threads), and the replaying runner fails on any other order.
16. [note] `pushes_bring_review` type undeclared — Corrected: Task 18 declares it `bool | None` (none when not read); Task 27 passes that type.
17. [note] Task 31 states the `--dry-run` help wrongly — Corrected: Task 35 says the `--dry-run` help stays as it is.
18. [note] Task 15 fixture names and manual steps — Corrected: Task 16 names fixtures by mutation name and says `updateIssueComment` updates the comment `addComment` created.
19. [note] Empty HOME corrupts the reason — No change: the Context Summary's no-silent-fallback rule governs `Workspace.home`; a NOTE adds no material.
20. [note] Two D5 paths have no test — No change: a NOTE adds no material; both paths are specified in Task 27 step 4.
21. [note] Integration Requirements verified indirectly — No change: Task 34 checks the record through `find_round_record`, and Task 37 step 3 runs `findings` live.
22. [note] Re-recording the pull-request fixture may break pins — No change: the Existing tests rule makes pinned values mechanical updates in Task 14.
23. [note] Task 1 does not name `FULL_SECTION` — No change: "every other section text in the tests" covers it.
24. [note] Task 4's admin-directory test needs a hook — No change: a NOTE adds no material; the implementer picks the runner wrapper.
25. [note] Missing checkboxes — Corrected: the parent-environment sub-item in Task 12 has a checkbox. Numbered lines are L3 steps, which the process guide numbers without checkboxes.
26. [note] Context Summary overstates the component list — Corrected: it now says the Component Structure lists the main files and the tasks add helper modules.
27. [note] Design and task file disagree in three places — Corrected the design: Interfaces Required says each mutation is first run by hand (Implementation Notes step 5); the `Worktree` contract gains keyword-only `parent_env`; `RoundRun` gains `review_request`. Task 12 and Task 29 now refer to the design instead of describing a deviation.
28. [note] Admin-directory refusal test has no seam — No change: same as 24.
29. [note] "The scratchpad directory" is not defined — Corrected: the Context Summary says the scratch clone goes in a new temporary directory outside this repository (`mktemp -d`); Tasks 16 and 37 refer to it.
30. [note] Other test Workspaces keep the developer's git configuration — No change: the Context Summary rule covers every test `Workspace`.
31. [note] Slice 103 integration requirement has no test — No change: a NOTE adds no material; `RoundRun.written` is set by Task 33 and read by the report tests.
32. [note] SubmittedReview's author may be null — Resolved with concern 6.
33. [note] Replay order of the reviews read not stated — No change: same as 15.
34. [note] A persistent FindingError writes a hand-off round per run — No change: D8's design choice; `round_limit` bounds it.
35. [note] Push and read both failing drops git's error — No change: D5 specifies the read's failure as the hand-off; a NOTE adds no material.
36. [note] HOME may be unset — No change: same as 19.
37. [note] Proportionality: one-bullet test tasks — Rejected: optional; merging would renumber every cross-reference again for no change in coverage.
