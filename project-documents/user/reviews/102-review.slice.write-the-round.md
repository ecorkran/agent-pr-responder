---
docType: review
layer: project
reviewType: slice
slice: write-the-round
conventionsSource: none
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/slices/102-slice.write-the-round.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: 8cb379c69f90b24d4e25bb99b735933175c928fb
reviewedBlob: 8f12e6e7550f56569ffc7dd733980450288cfc7c
reviewedBlobCurrent: false
revision_number: 1
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 110
injected:
  - key: input
    path: "project-documents/user/slices/102-slice.write-the-round.md"
    chars: 47815
    sha256: 867c3a6ed27b2b104a543975a787b54944b9c97c6d45770e77efbf0e6c7a983c
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 13205
    sha256: 2e4f1fafc8a39c11e7f52d442969b12558dd9a854389bf15c0fb20bfe031d2c1
    whole: true
filesRead:
  - "src/review_agent/review_state.py"
  - "src/review_agent/round/check_round_can_start.py"
  - "src/review_agent/round/run_dry_round.py"
  - "src/review_agent/round/dry_round.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/run_lock.py"
  - "src/review_agent/workspace/change.py"
  - "src/review_agent/workspace/run_git.py"
  - "src/review_agent/workspace/build_git_args.py"
  - "src/review_agent/workspace/refresh_clone.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/workspace/workspace_paths.py"
  - "src/review_agent/workspace/build_isolated_env.py"
  - "src/review_agent/workspace/constants.py"
  - "src/review_agent/workspace/git_version.py"
  - "src/review_agent/workspace/__init__.py"
  - "src/review_agent/errors.py"
  - "src/review_agent/host/github.py"
  - "src/review_agent/host/port/host_port.py"
  - "src/review_agent/host/port/pull_request.py"
  - "src/review_agent/host/port/pull_request_comment.py"
  - "src/review_agent/host/port/__init__.py"
  - "src/review_agent/host/github_mapping.py"
  - "src/review_agent/host/github_queries.py"
  - "src/review_agent/host/github_responses/pull_request_node.py"
  - "src/review_agent/host/github_responses/__init__.py"
  - "src/review_agent/host/github_responses/comment_node.py"
  - "src/review_agent/host/github_responses/graphql_response.py"
  - "src/review_agent/round_record/lookup.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/round_record/round_record.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/round_record/round_state.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/round_record/render.py"
  - "src/review_agent/round_record/parse.py"
  - "src/review_agent/round_record/marker.py"
  - "src/review_agent/round_record/__init__.py"
  - "src/review_agent/findings/select.py"
  - "src/review_agent/findings/finding_selection.py"
  - "src/review_agent/logins.py"
  - "src/review_agent/findings/__init__.py"
  - "src/review_agent/findings/finding.py"
  - "src/review_agent/config/repository_config.py"
  - "src/review_agent/config/load.py"
  - "src/review_agent/config/config.py"
  - "src/review_agent/config/__init__.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/respond_report.py"
  - "src/review_agent/round/prepare_round.py"
  - "src/review_agent/round/prepared_round.py"
  - "src/review_agent/round/round_commands.py"
  - "src/review_agent/round/__init__.py"
  - "src/review_agent/round/run_command.py"
  - "src/review_agent/worker/process_worker.py"
  - "src/review_agent/process/command_runner.py"
  - "src/review_agent/process/subprocess_runner.py"
  - "src/review_agent/process/gh_environment.py"
  - "tests/support/workspace_setup.py"
  - "tests/support/dry_round_setup.py"
  - "tests/support/dry_rounds.py"
  - "tests/support/git_repos.py"
  - "tests/support/config_text.py"
  - "tests/support/replaying_runner.py"
  - "tests/support/gh.py"
  - "tests/support/recording_runner.py"
  - "tests/support/round_setup.py"
  - "tests/support/scripted_worker.py"
  - "tests/test_worktree.py"
  - "tests/test_workspace_worktree.py"
  - "tests/test_workspace_args.py"
  - "tests/test_workspace_clone.py"
  - "tests/test_workspace_lock.py"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "tests/test_cli_respond.py"
  - "tests/test_run_dry_round.py"
  - "tests/test_clone_snapshot.py"
  - "tests/test_process_worker.py"
  - "tests/fixtures/gh-version.txt"
  - "src/review_agent/host/github_responses/author.py"
  - "src/review_agent/target.py"
  - "project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - "tests/test_imports.py"
  - "tests/test_github_queries.py"
  - "tests/test_round_refusals.py"
  - "tests/test_prepare_round.py"
  - "tests/test_round_commands.py"
  - "src/review_agent/workspace/state_dir.py"
searches:
  - "list_files src/review_agent/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files project-documents/user/slices/*.md in ."
  - "list_files project-documents/user/**/*.md in ."
  - "list_files src/review_agent/workspace/*.py in ."
  - "grep gh_env|GH_TIMEOUT_SECONDS|GH_ENV_OVERRIDES|def build_rest_argv|class HostError|class HostWriteError|class PushFailedError|class WorkspaceError|class FindingError|class RoundRefusedError|class ReviewAgentError|class SetupFailedError|class ConfigError|class TargetError|class RepositoryNotConfiguredErr\u2026 in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep read_review_state|before_findings|open_worktree|run_lock|read_change|tree_id|Worktree\\(|DryRound|run_dry_round|NotBuiltYetError|PullRequest\\(|RoundRecordLookup\\(|Change\\(|check_round_can_start|NETWORK_SUBCOMMANDS|capture_clone_snapshot|snapshot_commit|changed_paths|\\.changed\\(\\)|ReviewState\\(|Reposi\u2026 in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep 20261125|20261127|three proofs|ghe\\.com|always written|102|commondir|\\.git\\b|worktree|run_round|watcher|hand-off|handed to a person in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep open_worktree|NotBuiltYet|does not need|would not|slice 102|102 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "grep --cached|add --all|\"add\"|index|write-tree|read-tree|GIT_DIR|GIT_COMMON_DIR|commondir|\\.git\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files tests/fixtures/**/* in ."
  - "grep github_queries|QUERY|mutation in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep HostError|read_response|errors|exit|returncode in /Users/manta/source/repos/manta/agent-kit/tests/test_github_host.py"
  - "grep COPILOT|copilot|REASON_LIMIT|CRASHED|RoundRun|WrittenRound|RunLock|CommitIdentity|SubmittedReview|BranchRuleNode|ReviewRequestDecision|decide_review_request|write_round in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep only a person|cannot be cleared|clear|two record|more than one round record|D6 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/100-slice.project-scaffold-and-findings.md"
  - "grep Integration|without changing|unchanged|run_dry_round|open_worktree in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "grep real_worktree|make_clone_and_worktree|CloneAndWorktree\\b in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep tree_id|changed\\(\\)|read_change|changed_paths|commit_change|push in /Users/manta/source/repos/manta/agent-kit/tests/test_prepare_round.py"
  - "grep filter|gitattributes|gitignore|clean|commondir|\\.git in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep RUNNER_ERRORS in /Users/manta/source/repos/manta/agent-kit/src/review_agent/process"
sectionsInDocument: 36
sectionsCovered: 36
effort: xhigh
turns: 111
promptTokens: 4902653
cachedTokens: 4630237
cacheWriteTokens: 272346
completionTokens: 191657
durationSeconds: 834.4
costUsd: 0.843207
costBasis: provider
runId: run-20261130-p4-1923a81e
squadronVersion: 0.24.43
findings:
  - id: F001
    severity: pass
    category: architecture-alignment
    summary: "Layering and ownership follow the architecture"
    location: "project-documents/user/slices/102-slice.write-the-round.md:103-139"
  - id: F002
    severity: pass
    category: operator-walkthrough
    summary: "Operator walkthrough: the first failure names the configuration key"
    location: "project-documents/user/slices/102-slice.write-the-round.md:492"
  - id: F003
    severity: concern
    category: consistency
    summary: "Data Flow says `prepare_round` is unchanged, but its two `read_change()` calls must change"
    location: "project-documents/user/slices/102-slice.write-the-round.md:151"
  - id: F004
    severity: concern
    category: tests
    summary: "The rewrite list omits callers that the new constructor, `open_worktree` and `read_change` signatures break"
    location: "project-documents/user/slices/102-slice.write-the-round.md:466-474"
  - id: F005
    severity: concern
    category: tests
    summary: "An existing test requires review-agent's own git calls to use the worktree's environment, which D4 forbids"
    location: "project-documents/user/slices/102-slice.write-the-round.md:460"
  - id: F006
    severity: concern
    category: testability
    summary: "The test seam does not say how the commit identity reaches `read_commit_identity`"
    location: "project-documents/user/slices/102-slice.write-the-round.md:137"
  - id: F007
    severity: concern
    category: error-handling
    summary: "`BranchRuleNode` is not specified as having optional `parameters`"
    location: "project-documents/user/slices/102-slice.write-the-round.md:314"
  - id: F008
    severity: concern
    category: verification
    summary: "The branch that decides \"no request\" for `@copilot` is never checked against a real response"
    location: "project-documents/user/slices/102-slice.write-the-round.md:93"
  - id: F009
    severity: concern
    category: precondition
    summary: "The slice plan's ghe.com precondition is unmet, yet D9 is marked decided"
    location: "project-documents/user/slices/102-slice.write-the-round.md:301"
  - id: F010
    severity: concern
    category: architecture-alignment
    summary: "Failures before step 7 are never recorded, so a deterministic failure makes the watcher retry the same review"
    location: "project-documents/user/slices/102-slice.write-the-round.md:298"
  - id: F011
    severity: concern
    category: architecture-alignment
    summary: "With nothing to answer, a review that is already named is not recorded, which narrows the slice plan and the architecture"
    location: "project-documents/user/slices/102-slice.write-the-round.md:211-215"
  - id: F012
    severity: concern
    category: error-handling
    summary: "The writer's record after a failed `update_comment`, or a failed read-back, is undefined, so a round can be numbered wrongly"
    location: "project-documents/user/slices/102-slice.write-the-round.md:280-284"
  - id: F013
    severity: concern
    category: data-integrity
    summary: "A round killed after its push is closed with no `head_after`, although the branch has moved"
    location: "project-documents/user/slices/102-slice.write-the-round.md:210"
  - id: F014
    severity: concern
    category: security
    summary: "The hand-off reason is posted publicly and can carry the operator's local paths"
    location: "project-documents/user/slices/102-slice.write-the-round.md:296"
  - id: F015
    severity: concern
    category: security
    summary: "`read_branch_head` as written splices the branch name into the GraphQL text"
    location: "project-documents/user/slices/102-slice.write-the-round.md:257"
  - id: F016
    severity: concern
    category: error-handling
    summary: "Write failures raise `HostError` with \"reading\" wording, not the `HostWriteError` the contract names"
    location: "project-documents/user/slices/102-slice.write-the-round.md:372-377"
  - id: F017
    severity: concern
    category: under-specification
    summary: "`end_run` has no path to the administrative directory it now needs for HEAD"
    location: "project-documents/user/slices/102-slice.write-the-round.md:131"
  - id: F018
    severity: concern
    category: proportionality
    summary: "The design is heavier than slice 102 needs in several places, and it duplicates logic it could share"
    location: "project-documents/user/slices/102-slice.write-the-round.md:196-198"
  - id: F019
    severity: note
    category: dependency-direction
    summary: "Importing `gh_env` from `github.py` in `github_rules.py` creates an import cycle"
    location: "project-documents/user/slices/102-slice.write-the-round.md:313"
  - id: F020
    severity: note
    category: performance
    summary: "`tree_id()` now rehashes every file on each call, under a 60-second local timeout"
    location: "project-documents/user/slices/102-slice.write-the-round.md:234"
  - id: F021
    severity: note
    category: error-handling
    summary: "After a push timeout the design does not say that `write_round` must catch the push's error before reading the head"
    location: "project-documents/user/slices/102-slice.write-the-round.md:245-249"
  - id: F022
    severity: note
    category: failure-mode
    summary: "The read of the branch head after the push can lag behind the push"
    location: "project-documents/user/slices/102-slice.write-the-round.md:247"
  - id: F023
    severity: note
    category: configuration
    summary: "`crashed_round_age_seconds` cannot be checked against the round's own limits, and the design says nothing checks it"
    location: "project-documents/user/slices/102-slice.write-the-round.md:182"
  - id: F024
    severity: note
    category: authorization
    summary: "Closing a crashed round runs before the pull-request refusals"
    location: "project-documents/user/slices/102-slice.write-the-round.md:209"
  - id: F025
    severity: note
    category: data-accuracy
    summary: "Verdicts are recorded at `started`, so a crashed round's summary can show counts for replies that were never posted"
    location: "project-documents/user/slices/102-slice.write-the-round.md:286"
  - id: F026
    severity: note
    category: failure-mode
    summary: "A reply over GitHub's comment length limit fails mid-round"
    location: "project-documents/user/slices/102-slice.write-the-round.md:575"
  - id: F027
    severity: note
    category: failure-mode
    summary: "A failed rules read hands off a round whose outcome would be \"no request\" anyway"
    location: "project-documents/user/slices/102-slice.write-the-round.md:312"
  - id: F028
    severity: note
    category: duplication
    summary: "`request_review_from` repeats the `reviewers` login check"
    location: "project-documents/user/slices/102-slice.write-the-round.md:183"
---

# Review: slice — slice 102

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [PASS] Layering and ownership follow the architecture

The model keeps no host credential, since slice 101's worker environment is unchanged. Every host write goes through `HostPort`. The round record is the only host state (line 165). Commit and push stay in subsystem 4, and dependencies run from `round/` to `host/port` and `workspace/`, as in slice 101.

### [PASS] Operator walkthrough: the first failure names the configuration key

Step 2 expects an error naming `crashed_round_age_seconds`. `load_config` reports failing keys by TOML name (`src/review_agent/config/load.py:43-45`, `_describe` at :65-69), and `RepositoryConfig` forbids unknown keys and requires the new one. I found no walkthrough step that cannot run as written.

### [CONCERN] Data Flow says `prepare_round` is unchanged, but its two `read_change()` calls must change

D4 changes `Worktree.read_change()` to `read_change(tree)` (line 231). `src/review_agent/round/prepare_round.py:113` and `:130` call `worktree.read_change()` with no argument. The tree must come from the same `tree_id()` call the change is read against, or the commit at line 243 can hold a tree other than the one the report prints. `prepare_round.py` is not in the Component Structure table (lines 109-135). Slice 101 promised that slice 102 could add writes "without changing either" `open_worktree` or `prepare_round` (`project-documents/user/slices/101-slice.judge-and-fix-dry.md:487`). This design changes `open_worktree` (line 199) and must change `prepare_round`. Lines 151 and 441 need correcting and the file added to the table.

### [CONCERN] The rewrite list omits callers that the new constructor, `open_worktree` and `read_change` signatures break

Each of these fails once its contract changes, and none is on the list:
- `tests/support/round_setup.py:23` builds `Worktree` with the old five positional arguments. It is used by `tests/test_prepare_round.py` and `tests/test_round_commands.py`.
- `tests/test_process_worker.py:29` builds `Worktree` positionally.
- `tests/test_workspace_worktree.py` calls `open_worktree(pull_request(...))` at 13 sites (for example :41, :157) and `tree_id()` at :160.
- `tests/test_workspace_clone.py` calls `open_worktree` at :18, :28, :74 and :94.
- `tests/test_worktree.py:70` and `:79` call `read_change()` with no argument.

### [CONCERN] An existing test requires review-agent's own git calls to use the worktree's environment, which D4 forbids

`tests/test_round_commands.py:161-162` asserts `call.env == worktree.env` for every git call the round makes. D4 (line 232) gives review-agent's own calls the repository overlay, and Technical Requirements (line 460) requires it. Both cannot hold. Neither this test nor the environment change appears in the rewrite list (lines 466-474). The design should state the new expectation and add the file to the list.

### [CONCERN] The test seam does not say how the commit identity reaches `read_commit_identity`

`read_commit_identity` reads git's global configuration through the parent environment (line 242). The existing test helper builds `Workspace` over `dict(os.environ)` (`tests/support/workspace_setup.py:52-57`). The new tests would then depend on the developer's or CI's `~/.gitconfig`. The seam needs a fixture that points `GIT_CONFIG_GLOBAL` at a file with an identity, and the "no `user.email`" case at line 541 needs a file without one.

### [CONCERN] `BranchRuleNode` is not specified as having optional `parameters`

`BranchRuleNode` is `(type, parameters)` (line 272), and the parser (line 314) says only that unused keys are ignored. GitHub's ruleset documentation describes rule types that carry no parameters, such as `deletion` and `non_fast_forward`. If `parameters` is required, `read_rules_response` raises `HostError` (line 316). With `request_review` absent and the reviewer `@copilot`, every round on such a repository then becomes a hand-off before the worker starts. The design should make the field optional and add a test whose response includes such a rule.

### [CONCERN] The branch that decides "no request" for `@copilot` is never checked against a real response

The only real rule read so far (cli/cli, line 93) has `review_on_push` false, so the recorded fixture (line 459) exercises only the "request" result. The walkthrough's scratch repository has no rules (lines 94 and 511), so it cannot reach "no request" either. That result is the reason the rule read exists (row 7 at line 309; `100-slices.review-loop.md:33`). The design should name a repository whose ruleset has `review_on_push` true and record its response, or add a walkthrough step that sets one up.

### [CONCERN] The slice plan's ghe.com precondition is unmet, yet D9 is marked decided

The slice plan says the slice 102 design "must first confirm, on github.com and on the `ghe.com` host," that the rule is readable (`project-documents/user/architecture/100-slices.review-loop.md:33`). The design confirms only github.com (lines 93-95) and records the ghe.com check as not run (lines 99 and 342-348). A `ghe.com` section with `@copilot` and no `request_review` therefore hands off every round if the rules read is refused there (line 316). The design should run the check, or state that D9 is provisional until it is.

### [CONCERN] Failures before step 7 are never recorded, so a deterministic failure makes the watcher retry the same review

The architecture requires every failure to end as a recorded hand-off, so that "the watcher does not retry the same review, and the measure counts it" (`project-documents/user/architecture/100-arch.review-loop.md:68`). The slice plan repeats this (`100-slices.review-loop.md:20`). D8 records nothing before step 7 (line 298), and the watcher selects reviews only through the round record (architecture subsystem 8, line 40). Some errors before step 7 do not go away on retry. For example, `FindingError` for a thread with more than 100 comments (`src/review_agent/findings/select.py:48-51`) recurs on every poll. The watcher would then repeat the reads indefinitely, and the measure would never count the review. D11 (line 352) names this as an amendment but does not say how slice 103 avoids the loop. Either record deterministic failures from step 5 on, or state the back-off the watcher uses and the measure consequence.

### [CONCERN] With nothing to answer, a review that is already named is not recorded, which narrows the slice plan and the architecture

The slice plan (`100-slices.review-loop.md:20`) and architecture step 4 (`100-arch.review-loop.md:57`) both say that a round with nothing to answer is written as finished. D3 writes one only when the answered review differs from the last round's `review_id`. A repeat of an already named review leaves nothing on the host. The Measure (architecture line 81) says every round ends in a record, including one with nothing to do. The double-count fix is reasonable, but the design and its parents disagree until one of them changes. D11 lists the change.

### [CONCERN] The writer's record after a failed `update_comment`, or a failed read-back, is undefined, so a round can be numbered wrongly

D7 covers a create that raised and says the writer reads back before its next write (line 283). It says nothing about an `update_comment` that raised after the server applied it, or about the read-back itself failing. D8 then appends a hand-off after the started write fails (lines 292-293), and the new round's number is "one more than the number of rounds in the record" (line 284). If the in-memory record already holds the started round, the hand-off is numbered one too high. If it does not, the number repeats. `round_limit` counts rounds by list length (line 305). No failed-update case is in Test Cases (lines 517-550). The writer should treat the host's last confirmed state as its record and reread after any failed write.

### [CONCERN] A round killed after its push is closed with no `head_after`, although the branch has moved

D3 closes a crashed round with "its verdicts and heads stay as written" (line 210). `head_after` is set only at step 13 or in D8's replacement (lines 287 and 293). A kill between the push (11.4) and the finish (11.7) therefore leaves a record that says the round pushed nothing while the branch holds the commit. The architecture requires "the head before and after" (`100-arch.review-loop.md:39`). The next round and the measure both read this field. A laptop sleep during a round is enough to cause it. Write `head_after` as soon as the push is confirmed, before the replies. Alternatively, have the crash closer read the branch head and record it when it differs from `head_before`.

### [CONCERN] The hand-off reason is posted publicly and can carry the operator's local paths

The reason is the error's first line, and it is stored in the round record, which is a public PR comment. Several errors include local paths. `run_git` puts the working directory in every failure (`src/review_agent/workspace/run_git.py:53-55`), and the state directory is under the operator's home (`src/review_agent/workspace/state_dir.py:22`). A `WorkspaceError` from `commit_change` or `open_worktree` would therefore publish a path such as `/Users/<name>/.local/state/...` on the pull request. D8 and the escaping rule (line 338) do not address this. Build the reason from a path-free message, or strip the state directory before it is recorded.

### [CONCERN] `read_branch_head` as written splices the branch name into the GraphQL text

Interfaces Required (line 90) gives `ref(qualifiedName: "refs/heads/{branch}")` with the branch name spliced in. Every existing query takes its strings as `$variables` and sends them with `-f` (`src/review_agent/host/github_queries.py:7-15`, `build_argv` at `src/review_agent/host/github.py:118-127`). D6 requires `-f` for the writes (line 266). A branch name comes from the host and may contain characters such as `"`, which can break or alter the query. Declare `$qualifiedName: String!`, pass it with `-f`, and say so at line 257.

### [CONCERN] Write failures raise `HostError` with "reading" wording, not the `HostWriteError` the contract names

D6 says a GraphQL `errors` array or a non-zero exit "is a `HostWriteError` naming the write" (line 266). The existing `read_response` (`src/review_agent/host/github.py:135-158`) and `_exit_error` (`:195-200`) raise `HostError` with the text "gh failed reading {read_name}". Reusing them as written gives writes the wrong error type and the wrong verb, and line 296 copies that message into the record. The `run_round` raises-list (lines 372-377) names `HostWriteError` but omits the runner errors (`CommandTimedOutError`, `CommandStartError`) that `_call` passes through. Parameterize the error type and the verb, and list the runner errors.

### [CONCERN] `end_run` has no path to the administrative directory it now needs for HEAD

Line 131 says `end_run` gets the repository environment and that `capture_clone_snapshot` takes the administrative directory. `end_run(runner, paths, env, snapshot)` (`src/review_agent/workspace/end_run.py:22-27`) receives `WorkspacePaths`, which does not hold that directory (`src/review_agent/workspace/workspace_paths.py:15-63`), and the design never says where it comes from. The easy route is to read the worktree's `.git` file again at the end, which D4 forbids (lines 229 and 238). Name the argument (for example, the `Worktree`'s `admin_dir`) and say that `open_worktree` passes it.

### [CONCERN] The design is heavier than slice 102 needs in several places, and it duplicates logic it could share

Cuts and merges:
- D11 (lines 350-354) restates D3, D8 and D9 (lines 203-215, 289-298, 302-316). One line per amendment with a pointer would do.
- Special Considerations (line 574) restates D4's "What this does not close" (lines 235-237).
- `RoundContext` (line 196) and `ReviewState` (line 198) carry the same five fields. `ReviewState` is `RoundContext` plus `selection`, so keep one shape.
- `Worktree.commit_change` (line 243) repeats `snapshot_commit` (`src/review_agent/workspace/worktree.py:78-89`), which is the same `commit-tree` call with a different identity. Have `snapshot_commit` call `commit_change`. The design also does not say what happens to `changed` and `changed_paths` (`worktree.py:62-70`).
- The `HostPort` block in API Contracts (lines 394-404) repeats D6 (lines 254-265).

### [NOTE] Importing `gh_env` from `github.py` in `github_rules.py` creates an import cycle

`gh_env()` and `GH_TIMEOUT_SECONDS` live in `src/review_agent/host/github.py:40` and `:132`. If `github.py` imports `github_rules.py` for `pushes_bring_review`, and `github_rules.py` imports those names back, the cycle fails at import time, which `tests/test_imports.py:10` would catch. Move the shared names to a module both import.

### [NOTE] `tree_id()` now rehashes every file on each call, under a 60-second local timeout

The design accepts the cost (line 234), but not the timeout. `GIT_LOCAL_TIMEOUT_SECONDS` is 60 (`src/review_agent/workspace/constants.py:6`). A large repository could exceed it on one `add --all`, which would hand off the round. The count is also larger than "a few dozen": `run_round_command` calls `tree_id()` twice per command (`src/review_agent/round/run_command.py:35` and `:54`). State the expected size limit or a longer timeout for this call.

### [NOTE] After a push timeout the design does not say that `write_round` must catch the push's error before reading the head

Line 246 says the head is read "whatever it returned," but `push` raises `PushFailedError` on a runner error (line 245). The test for the timeout case (line 531) needs `write_round` to catch that error, read the head, then decide. `push` built on `run_git` would raise `WorkspaceError` on a non-zero exit (`src/review_agent/workspace/run_git.py:53-56`), so it must use `run_git_result` to raise `PushFailedError` as specified. Say both in lines 245-249.

### [NOTE] The read of the branch head after the push can lag behind the push

If the host's read returns the old head right after a successful push, the design records `PushFailedError` and hands the round off, while the commit is on the branch. The rule at lines 247-248 handles only a read that matches. A short re-read, or recording that the read was inconclusive, would avoid the false failure.

### [NOTE] `crashed_round_age_seconds` cannot be checked against the round's own limits, and the design says nothing checks it

Line 182 says "Nothing checks that." The inputs needed for a check are already in the configuration (`worker.timeout_seconds`, `command_timeout_seconds`, and the checks). Two machines are not excluded (line 193), so an age shorter than a live round would let another machine close it as crashed. A load-time check costs little.

### [NOTE] Closing a crashed round runs before the pull-request refusals

The crash close runs before the fork, permission and author refusals, so it can write to a pull request the operator is refused for. The write is only to the operator's own record comment, and D11 lists the change. Keep the close for closed pull requests, and keep the refusals for forks and permission.

### [NOTE] Verdicts are recorded at `started`, so a crashed round's summary can show counts for replies that were never posted

Architecture step 9 records "the head and the thread ids" at `started`, and the verdicts at finish. This design writes the worker's verdicts at `started` (line 286). `render.py:34-39` prints the counts in the summary line, so a crashed round reads "fixed 2" when nothing was replied to. Record the verdicts at `started` only if the summary is also accepted as "intended", or count them at finish.

### [NOTE] A reply over GitHub's comment length limit fails mid-round

Replies are posted as the model wrote them (line 575). A long reply fails with `HostWriteError` after the earlier replies were posted, so the round is handed off with some threads answered. This is a rare case, but there is no length limit or test for it.

### [NOTE] A failed rules read hands off a round whose outcome would be "no request" anyway

The rules are read before the worker starts (line 312), so the read cannot depend on whether a verdict needs a person (row 4) or nothing was pushed (row 5). A rules failure therefore becomes a hand-off even when no review would be requested either way. The ordering is inherent to reading before the worker, so the design should say this hand-off is accepted.

### [NOTE] `request_review_from` repeats the `reviewers` login check

Line 183 asks for "non-empty, no whitespace", which is the rule already in `RepositoryConfig._check_logins` (`src/review_agent/config/repository_config.py:28-36`). Reuse the validator.

### Run Digest

- Response length: 33826 chars
- Response is newline-free: no
- Tool calls made: 110
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 111
- Tokens — prompt / cached / cache write / completion / reasoning: 4902653 / 4630237 / 272346 / 191657 / not computed
- Duration: 834.4 s
- Cost: $0.84 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 28
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 28
- Finding-shaped matches — surviving validation: 28

## Resolution

Design revised in place on 20261130. One line per finding, in the order above.

- [pass] Layering and ownership follow the architecture: no change.
- [pass] Operator walkthrough, the first failure names the configuration key: no change.
- [concern] `prepare_round` and `read_change()`: changed. `round/prepare_round.py` is in the Component Structure table, D4 says its two calls become `read_change(worktree.tree_id())`, and Data Flow step 9, D2 and Consumes no longer call it unchanged.
- [concern] The rewrite list omits callers: changed. The list now names `tests/support/round_setup.py`, `tests/test_process_worker.py`, every `open_worktree` call in `tests/test_workspace_worktree.py` and `tests/test_workspace_clone.py`, and `read_change` in `tests/test_worktree.py`.
- [concern] `tests/test_round_commands.py` environment assertion: changed. It is on the list with its new expectation: `worktree.env` plus the worktree overlay of D4.
- [concern] The commit identity in the test seam: changed. The seam says the test `Workspace`'s parent environment sets `GIT_CONFIG_GLOBAL` to a file the test wrote, with an identity or without one.
- [concern] `BranchRuleNode.parameters`: changed. D6 makes it optional, and Test Cases has a response holding a rule with no `parameters`.
- [concern] The "no request" result is never read from a real response: changed. Walkthrough step 7 adds a ruleset with `review_on_push` true to the scratch repository, expects the "no request" line, and saves the response as a second fixture. Interfaces Required says no such response has been read yet, and Technical Requirements says how the true case is tested until the step is run. I did not create the ruleset now: it is a write to the scratch repository.
- [concern] The `ghe.com` precondition and D9's status: changed. D9 states that row 7 and the rules read are provisional until D11's check has a result. The check itself stays open in D11 (`pending-pm`): this machine has no sign-in for that host.
- [concern] Failures before step 7 are never recorded: changed. A `FindingError` at step 5 is now recorded as a hand-off (Data Flow 5, D8, the `run_round` contract, one Test Cases line). Host and runner errors before step 7 are still raised, because they may pass on a second run and a hand-off would use up a round.
- [concern] Nothing to answer narrows the slice plan and the architecture: no change to the design. The finding agrees with the rule and notes that D11 lists the amendment; the parents change when the Project Manager approves D11.
- [concern] The writer after a failed `update_comment` or read-back: changed. D7 is rewritten: one method `write(round)` that replaces the round with the same number or adds it; the number is fixed once at step 5; after any failed create or update the writer rereads the host and takes the record found there; a failed reread fails the next write. One Test Cases line added.
- [concern] No `head_after` on a round killed after its push: changed. Data Flow 11.5 writes the round again with `head_after` as soon as the push is done, before the replies. One Test Cases line added.
- [concern] Local paths in the public reason: changed. D8 replaces the state directory's path with `{state}` and the home directory with `~` in the reason. One Test Cases line added.
- [concern] `read_branch_head` splices the branch name: changed. D6 says the query declares `$qualifiedName: String!` and the name is passed with `-f`. Interfaces Required says the variable form was not run. One Test Cases line added.
- [concern] Write failures raise `HostError` with "reading" wording: changed. D6 says `read_response` and `_exit_error` take the error type and the verb, for mutations and for `gh pr edit`. The `run_round` contract lists the runner's errors.
- [concern] `end_run` has no path to the administrative directory: changed. `open_worktree` passes the `Worktree`'s `admin_dir` to `end_run`, and `capture_clone_snapshot` and `end_run` take it as an argument.
- [concern] Heavier than needed, duplicated logic: changed in four of the five places. D11's amendments are one line each with a pointer. The Special Considerations bullet that restated D4 is cut. `ReviewState` becomes `context` and `selection`, so the five fields exist once. `snapshot_commit` calls `commit_change`, and `changed` and `changed_paths` are said to keep their signatures. D6's lists of signatures are cut; the `HostPort` block in API Contracts is the one copy.
- [note] Import cycle through `gh_env`: no change. Where the shared names live is the implementer's choice, and `tests/test_imports.py` catches a cycle.
- [note] `tree_id()` cost and timeout: text removed. "A round calls it a few dozen times" was wrong and is cut. No size limit or longer timeout added.
- [note] `write_round` must catch the push's error: wording corrected. D5 now says the head is read "whether it returned or raised `PushFailedError`".
- [note] The head read can lag behind the push: no change. The read is of the branch ref, not of the pull request, and was current in the one check made; a stale read ends as a hand-off, which a person can see.
- [note] `crashed_round_age_seconds` is not checked: no change. D1 already says so.
- [note] The crash close runs before the pull-request refusals: no change. The write is to the operator's own comment, and D11 lists the amendment.
- [note] Verdicts recorded at `started`: no change.
- [note] A reply over the comment length limit: no change. Rare, and it ends as a recorded hand-off.
- [note] A failed rules read hands off a round that would not request a review: no change.
- [note] `request_review_from` repeats the login check: no change to the design; sharing the validator is left to implementation.

`cf validate design` still fails on the one `pending-pm` line, D11, which only the Project Manager can clear.
