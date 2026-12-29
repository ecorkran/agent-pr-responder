---
docType: review
layer: project
reviewType: code
slice: write-the-round
projectRules: [general.md, python.md, sql.md, testing.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/102-slice.write-the-round.md
aiModel: haiku-line-pass
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261130
dateUpdated: 20261130
reviewedSha: 99e2c23c314f9a60deef4d00a6dc270f4491dec6
reviewedBlob: 38373d27e8eb37a7275ba0a6a0db519622948a41
reviewedBlobCurrent: true
revision_number: 2
injected: []
filesRead:
  - "src/review_agent/round/write_round.py"
  - "src/review_agent/round/run_round.py"
  - "src/review_agent/workspace/worktree.py"
  - "src/review_agent/workspace/workspace.py"
  - "src/review_agent/round/answer_in_worktree.py"
  - "src/review_agent/round/prepare_round.py"
  - "src/review_agent/workspace/file_operations.py"
  - "src/review_agent/workspace/clone_snapshot.py"
  - "src/review_agent/workspace/end_run.py"
  - "src/review_agent/cli.py"
  - "src/review_agent/findings_report.py"
  - "src/review_agent/round_record/verdict.py"
  - "src/review_agent/round_record/round.py"
  - "src/review_agent/workspace/run_lock.py"
  - "src/review_agent/workspace/build_git_args.py"
  - "src/review_agent/round/round_commands.py"
  - "src/review_agent/host/github_responses/comment_node.py"
  - "src/review_agent/host/github_responses/graphql_response.py"
  - "src/review_agent/round_record/writer.py"
  - "tests/fixtures/github/rules-copilot-on.json"
  - "tests/fixtures/github/addComment.json"
  - "tests/fixtures/github/rules-copilot-off.json"
  - "tests/load/test_github_paging_load.py"
  - "src/review_agent/report_actions.py"
  - "src/review_agent/round/commit_message.py"
  - "src/review_agent/round_record/find.py"
  - "src/review_agent/round/review_request.py"
  - "src/review_agent/respond_report.py"
  - "src/review_agent/host/github.py"
  - "tests/test_github_queries.py"
searches:
  - "grep NotBuiltYetError|run_dry_round|DryRound|dry_round\\b|before_findings|paths\\.lock|\\.lock\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep \\bstate\\.(round_record|pull_request|operator|repository|ref)\\b in /Users/manta/source/repos/manta/agent-kit"
  - "grep from review_agent\\.host\\.github import .*(MAX_PAGES|GH_TIMEOUT_SECONDS|gh_env|build_argv|read_pages|read_response) in /Users/manta/source/repos/manta/agent-kit"
  - "grep run_git(_result)?\\(|capture_clone_snapshot\\(|end_run\\(|read_change\\(|\\.open_worktree\\(|check_round_can_start\\(|read_response\\( in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep LABEL_WIDTH|LIST_INDENT|_labelled|_would_do|_round_number in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep NotBuiltYetError|run_dry_round|DryRound|dry_round\\b|before_findings|paths\\.lock|read_review_state\\(.*,.*,.*, in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep NotBuiltYetError|run_dry_round|DryRound|dry_round\\b|before_findings|paths\\.lock in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep CommentNode|PullRequestNode|ThreadNode in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github.py"
  - "grep (add --all|untracked|gitignore|artifact|setup.*commit|commit.*setup) in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "list_files **/fixtures/{addPullRequestReviewThreadReply,resolveReviewThread,addComment,updateIssueComment,reviews,rules-copilot-off,rules-copilot-on,pull-request}.json in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files **/*.json in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def load_fixture in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep command_timeout_seconds in /Users/manta/source/repos/manta/agent-kit"
  - "grep COPILOT_REVIEWER|\"@copilot\"|login_in in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep . in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "list_files tests/load/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^ in /Users/manta/source/repos/manta/agent-kit/src/review_agent/host/github.py"
  - "grep ^ in /Users/manta/source/repos/manta/agent-kit/src/review_agent/round/write_round.py"
  - "grep (crash|closed round|before the pull request|refus) in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep force|--force|\\+refs|\"\\+\" in /Users/manta/source/repos/manta/agent-kit/src/review_agent/workspace"
turns: 54
promptTokens: 4758259
cachedTokens: 4306522
cacheWriteTokens: 451699
completionTokens: 165459
durationSeconds: 707.1
costUsd: 1.232816
runId: run-20261130-p6-b50d659d
squadronVersion: 0.24.43
findings:
  - id: F001
    severity: concern
    category: error-handling-observability
    summary: "Broad `ReviewAgentError` catch records the failure instead of re-raising it"
    location: "src/review_agent/round/answer_in_worktree.py#answer_in_worktree"
  - id: F002
    severity: concern
    category: security-hygiene
    summary: "Hand-off reason publishes raw error text to a public PR comment"
    location: "src/review_agent/round/hand_off_reason.py#hand_off_reason"
  - id: F003
    severity: concern
    category: consistency-rot
    summary: "`str.format()` used where the project requires f-strings"
    location: "src/review_agent/round/commit_message.py#commit_message"
  - id: F004
    severity: note
    category: consistency-rot
    summary: "Short runs write to the record without noting it in WrittenRound"
    location: "src/review_agent/round/run_round.py:85"
  - id: F005
    severity: note
    category: correctness
    summary: "The commit can include files left by setup, own review, or checks"
    location: "src/review_agent/workspace/worktree.py:79"
  - id: F006
    severity: note
    category: consistency-rot
    summary: "The commit message uses str.format, against the f-string rule"
    location: "src/review_agent/round/commit_message.py:25"
  - id: F007
    severity: note
    category: consistency-rot
    summary: "RoundRecordLookup is built with positional None arguments"
    location: "src/review_agent/round_record/find.py:23"
  - id: F008
    severity: note
    category: correctness
    summary: "The Copilot reviewer check is case-sensitive"
    location: "src/review_agent/round/review_request.py:38"
  - id: F009
    severity: note
    category: security-hygiene
    summary: "Hand-off reasons are published with only two paths redacted"
    location: "src/review_agent/round/hand_off_reason.py#hand_off_reason"
  - id: F010
    severity: note
    category: test-debt
    summary: "The query-count test is brittle"
    location: "tests/test_github_queries.py:17"
  - id: F011
    severity: pass
    category: correctness
    summary: "Push never forces, and the branch head is checked afterwards"
    location: "src/review_agent/workspace/worktree.py:122"
  - id: F012
    severity: pass
    category: correctness
    summary: "The clone is checked before any host write"
    location: "src/review_agent/round/write_round.py:72"
  - id: F013
    severity: note
    category: architectural-decay
    summary: "`NETWORK` constant appears to be left unused in the clone tests"
    location: "tests/test_workspace_clone.py"
---

# Review: code — slice 102

**Verdict:** CONCERNS
**Model:** haiku-line-pass

## Recipe

Recipe `haiku-line-pass`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh | review | haiku-xhigh | claude-haiku-5-5 | ok | 12 findings | $0.8852 |
| review haiku | review | haiku | claude-haiku-5-5 | ok | 4 findings | $0.3476 |

### Not gating

| Reviewer | Category | Severity | Location | Title |
|---|---|---|---|---|
| haiku-xhigh | architectural-decay | CONCERN | src/review_agent/findings_report.py:138 | Label layout is duplicated in findings_report |
| haiku-xhigh | architectural-decay | CONCERN | src/review_agent/report_actions.py:101 | Verdict rules are written in several places, so the dry-run preview can drift from the real run |
| haiku-xhigh | test-debt | CONCERN | tests/load/test_github_paging_load.py | New network and git paths have no load test |

## Findings

### [CONCERN] Broad `ReviewAgentError` catch records the failure instead of re-raising it

The new `except ReviewAgentError as error:` block logs the error, records a hand-off, and returns the error inside `RoundRun.failure` for the caller to raise. The project's exception rule requires each `try/except` to re-raise after logging, catch a specific exception with a justifying comment, or be a top-level process handler. The comment cites design D8 as a deliberate exception, but the rule has no such carve-out. The same pattern appears in `run_round.py` (the `FindingError` branch) and in `round/hand_off.py` (the `write_error` branch, which stores the error in `written.record_error`). Either the rule needs an explicit exemption for this flow, or these sites should re-raise.

Reviewer: haiku

### [CONCERN] Hand-off reason publishes raw error text to a public PR comment

`hand_off_reason` writes the first line of the error into the pull request's record comment. The only redaction is replacing the state directory and the home directory. Git and `gh` stderr can include remote URLs or other operator-side details, and those are not scrubbed. The reason is cut at 300 characters, which limits size but not content. Consider a stricter allow-list or a redaction step for URL credentials before the text leaves the process.

Reviewer: haiku

### [CONCERN] `str.format()` used where the project requires f-strings

`COMMIT_MESSAGE_TEMPLATE.format(number=number, urls=...)` violates the Python rule to prefer f-strings and avoid `.format()`. Building the message with an f-string would also remove the separate template constant.

Reviewer: haiku

### [NOTE] Short runs write to the record without noting it in WrittenRound

`close_crashed_round` (`run_round.py:85-88`) and `record_nothing_to_answer` (`run_round.py:107-109`) write the round record but never update `WrittenRound`, whose docstring says it holds the writes made. The report rebuilds their lines from run state (`report_actions._short_run_line`) instead. As a result, a real run that records nothing to answer prints no `Round record` URL, while every other real write prints one. The run object also understates what was written.

Reviewer: haiku-xhigh

### [NOTE] The commit can include files left by setup, own review, or checks

`tree_id` stages everything `git add --all` sees, so the commit that `write_round` makes (`write_round.py:81`) includes any non-ignored file that setup, the own review, or the checks create, not only the worker's edits. The design accepts this, and the archived 102 review left it as an open item to confirm. Confirm that the setup and check commands in use leave no untracked, non-ignored output, or document that expectation.

Reviewer: haiku-xhigh

### [NOTE] The commit message uses str.format, against the f-string rule

The Python rules say to prefer f-strings and avoid `.format()`. `COMMIT_MESSAGE_TEMPLATE.format(...)` (line 25), with the template at lines 11-13, is the one place this branch uses it. Building the message with an f-string in the function removes both the template and the rule break.

Reviewer: haiku-xhigh

### [NOTE] RoundRecordLookup is built with positional None arguments

`find.py` changed from keyword to positional construction (lines 23, 30, 35, 36), and the tests do the same. `RoundRecordLookup(None, None, 0, None)` no longer says which field is which, and the new fourth field (`comment`) is easy to misread. Restore keyword arguments so the field is named at every call site.

Reviewer: haiku-xhigh

### [NOTE] The Copilot reviewer check is case-sensitive

`reviewer == COPILOT_REVIEWER` (line 38, and again at line 49) compares the raw config value. Login comparisons elsewhere go through `login_in`, which ignores case. With `request_review_from = "@Copilot"`, the rules read is skipped and a review is requested even when the Copilot ruleset already reviews each push, which adds a review the ruleset would have brought anyway. Use a case-insensitive comparison, or normalize the value at config validation.

Reviewer: haiku-xhigh

### [NOTE] Hand-off reasons are published with only two paths redacted

The reason becomes the body of the pull request's record comment, which others can read. `hand_off_reason` redacts only the state directory and the home directory, and keeps the first line of whatever error caused the hand-off, including `gh` and git stderr. Nothing here shows that those first lines are free of tokens or other credentials. Confirm that no error reaching this path can carry credentials, or add a redaction step.

Reviewer: haiku-xhigh

### [NOTE] The query-count test is brittle

`test_both_modules_define_texts` asserts exact counts of 7 queries and 4 mutations, so adding a query fails the test for no real reason. The test only needs to show that discovery found something, so it should assert the list is non-empty.

Reviewer: haiku-xhigh

### [PASS] Push never forces, and the branch head is checked afterwards

`Worktree.push` runs `git push origin {commit}:refs/heads/{branch}` with no `+` and no `--force`. The only forced operations in the workspace are the leftover-worktree removal and the pull-request fetch refspec. `_push` in `write_round.py:132-139` then reads the branch head and accepts the push only if it equals the commit, so a push that timed out but landed is accepted, and a rejected one is reported.

Reviewer: haiku-xhigh

### [PASS] The clone is checked before any host write

`write_round` calls `_check_clone_unchanged` first, before the commit, the started record, the push, the replies, or the review request. Any change to refs, config, hooks, or the watched directories since the round's baseline raises a `WorkspaceError` before anything is written.

Reviewer: haiku-xhigh

### [NOTE] `NETWORK` constant appears to be left unused in the clone tests

The diff removes the only `if git_subcommand(call) in NETWORK:` check in `test_only_clone_and_fetch_get_the_parent_environment` and replaces it with explicit `clone`/`fetch` branches. The `NETWORK = {"clone", "fetch"}` definition in the same file looks unreferenced now. Confirm with a search, then delete it if so.

Reviewer: haiku

### Run Digest

- Response length: 7090 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 54
- Tokens — prompt / cached / cache write / completion / reasoning: 4758259 / 4306522 / 451699 / 165459 / not computed
- Duration: 707.1 s
- Cost: $1.23
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed
