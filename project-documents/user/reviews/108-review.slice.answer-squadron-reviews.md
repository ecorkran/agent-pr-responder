---
docType: review
layer: project
reviewType: slice
slice: answer-squadron-reviews
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/slices/108-slice.answer-squadron-reviews.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261222
dateUpdated: 20261222
reviewedSha: 9af4696cc64f7a5080161b6a973a342b02459488
reviewedBlob: aa1daf4fcde20259902651cb25f77698b457f68d
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/slices/108-slice.answer-squadron-reviews.md"
    chars: 24196
    sha256: b50bc752706d3564291017a08f96595442fcaea52e352c3feda5d1b9c00d2f40
    whole: true
  - key: against
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 15812
    sha256: 314018166021055bc6876f319b1047bcfeab3aaf9738cd4c78a1c6f0cf3fc202
    whole: true
filesRead:
  - "src/agent_review/host/github_queries.py"
  - "src/agent_review/host/github_responses/review_node.py"
  - "src/agent_review/host/github_mapping.py"
  - "src/agent_review/host/port/submitted_review.py"
  - "src/agent_review/findings/select.py"
  - "src/agent_review/findings/finding.py"
  - "src/agent_review/round/answered_review.py"
  - "src/agent_review/review_state.py"
  - "src/agent_review/round/run_round.py"
  - "src/agent_review/watch/watcher.py"
  - "src/agent_review/watch/decide_watch.py"
  - "src/agent_review/worker/read_answer.py"
  - "src/agent_review/host/github.py"
  - "tests/support/recording_host.py"
  - "tests/test_github_host.py"
  - "tests/support/findings.py"
  - "tests/support/host_setup.py"
  - "tests/support/replaying_runner.py"
  - "tests/support/gh.py"
  - "src/agent_review/host/gh_calls.py"
  - "src/agent_review/host/github_responses/__init__.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_markers.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_threads.py"
  - "src/agent_review/findings_report.py"
  - "src/agent_review/config/repository_config.py"
  - "src/agent_review/logins.py"
  - "src/agent_review/round/check_unattended_round.py"
  - "src/agent_review/end/check_loop_ended.py"
  - "src/agent_review/round/prepare_round.py"
  - "src/agent_review/round/answer_in_worktree.py"
  - "src/agent_review/config/load.py"
  - "src/agent_review/config/path.py"
  - "tests/test_config.py"
  - "tests/test_findings.py"
  - "project-documents/user/architecture/100-slices.review-loop.md"
  - "tests/test_answered_review.py"
  - "tests/test_decide_watch_after_run.py"
  - "src/agent_review/host/github_responses/connection.py"
  - "src/agent_review/host/github_responses/reviews_pull_request.py"
  - "src/agent_review/host/github_responses/comment_node.py"
  - "src/agent_review/end/end_pull_request.py"
  - "src/agent_review/worker/prompt.py"
  - "src/agent_review/host/github_mutations.py"
  - "src/agent_review/host/port/host_port.py"
  - "tests/test_worker_imports.py"
  - ".venv/lib/python3.12/site-packages/squadron/codehost/github_reviews.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_comment.py"
  - ".venv/lib/python3.12/site-packages/squadron/codehost/models.py"
  - ".venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_post.py"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_inline.py"
  - "tests/test_github_responses.py"
  - "src/agent_review/round/short_runs.py"
  - "src/agent_review/round/review_request.py"
  - "src/agent_review/round/check_round_can_start.py"
  - "pyproject.toml"
searches:
  - "list_files **/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/review-agent*/**/pyproject.toml in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/agent_review/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/squadron*/** in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "list_files project-documents/user/slices/10*.md in /Users/manta/source/repos/manta/agent-kit"
  - "grep answered_review|select_findings|read_findings|read_reviews|validate_answer|read_answer\\(|SubmittedReview\\(|decide_watch\\(|read_review_state|ReviewState\\(|Finding\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep answered_review|select_findings|read_findings|read_reviews|validate_answer|SubmittedReview\\(|decide_watch\\(|ReviewState\\(|FindingSelection\\(|Finding\\(|check_unattended_round\\(|check_loop_ended\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep squadron in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep squadron-finding|thread_marker|PR-MARKERS|pr_markers in /Users/manta/source/repos/manta/agent-kit/.venv/lib"
  - "list_files **/PR-MARKERS.md in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .venv/lib/python3.12/site-packages/squadron*/** in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .venv/lib/python3.12/site-packages/*squadron* in /Users/manta/source/repos/manta/agent-kit"
  - "grep squadron in /Users/manta/source/repos/manta/agent-kit/src"
  - "list_files .venv/lib/python3.12/site-packages/squadron/review/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep squadron-finding|squadron-summary|squadron-reviewed|def thread_marker|def parse_thread in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep pr_key|thread_marker\\( in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review"
  - "grep pr_markers|thread_marker in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages"
  - "grep plan_threads\\(|pr_key\\s*=|def pr_key|f\"\\{.*\\}#\\{ in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep plan_threads|pr_key in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages"
  - "grep plan_threads in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_threads.py"
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep pr_key|#\\{|plan_threads|thread_marker|reviewed_marker in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/review_client.py"
  - "grep pr_key|#\\{|plan_threads|thread_marker|reviewed_marker in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/postable_review.py"
  - "grep pr_key|#\\{|plan_threads|thread_marker|reviewed_marker in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_comment.py"
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/{pr_*,*pull*,*codehost*,*thread*}.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep (?i)key|owner|host/ in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_comment.py"
  - "grep (?i)reviewed|summary_marker|reviewed_marker|MARKER_PREFIX in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_comment.py"
  - "grep reviewers|min_length|at least one reviewer in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep reviewers|min_length|at least in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep Findings: |Left out|started by|unresolved threads in /Users/manta/source/repos/manta/agent-kit/tests"
  - "list_files project-documents/user/architecture/* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files project-documents/user/slices/102* in /Users/manta/source/repos/manta/agent-kit"
  - "grep comments|submittedAt in /Users/manta/source/repos/manta/agent-kit/tests/fixtures/github/reviews.json"
  - "grep submittedAt|SubmittedReview in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep \"comments\" in /Users/manta/source/repos/manta/agent-kit/tests/fixtures/github/reviews.json"
  - "grep 108|Squadron|squadron|slice 106|106 in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-slices.review-loop.md"
  - "grep To run it again in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep claude-sonnet-5-5|sonnet-5-5|--profile sdk|profile = \"sdk\"|profile = \\\"sdk\\\" in /Users/manta/source/repos/manta/agent-kit/project-documents"
  - "grep claude-sonnet-5-5|--profile sdk in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/101-slice.judge-and-fix-dry.md"
  - "list_files .venv/bin/sq* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .venv/lib/python3.12/site-packages/squadron/cli* in /Users/manta/source/repos/manta/agent-kit"
  - "grep reviewer|finding|Finding|thread in /Users/manta/source/repos/manta/agent-kit/src/agent_review/worker/prompt.py"
  - "grep reviewer|operator|login|answered|verdicts in /Users/manta/source/repos/manta/agent-kit/src/agent_review/end/decide_end.py"
  - "grep --once|--dry-run|add_parser\\(|\"findings\"|\"respond\"|\"watch\" in /Users/manta/source/repos/manta/agent-kit/src/agent_review/cli.py"
  - "grep name = |agent-review|review-agent|scripts|squadron in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "list_files .venv/lib/python3.12/site-packages/squadron_ai-*.dist-info/METADATA in /Users/manta/source/repos/manta/agent-kit"
  - "grep def (findings|respond|watch)\\b|command\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_review/cli.py"
  - "grep def |Finding|reply|render_respond in /Users/manta/source/repos/manta/agent-kit/src/agent_review/round/write_round.py"
  - "list_files **/agent_review/**/*.py in ."
  - "grep squadron in ."
  - "list_files **/pyproject.toml in ."
  - "grep 108|squadron-finding|answer-squadron|Squadron review in project-documents/user/architecture/100-slices.review-loop.md"
  - "grep squadron in pyproject.toml"
  - "grep select_findings|answered_review|read_reviews|read_review_threads|unanswered_findings|\\.answered\\b|check_unattended_round|decide_watch\\(|validate_answer\\( in src"
  - "grep select_findings|answered_review|read_reviews|read_review_threads|unanswered_findings|validate_answer|decide_watch|check_unattended_round|SubmittedReview\\(|ReviewNode\\(|Finding\\( in tests"
  - "list_files **/PR-MARKERS.md in ."
  - "list_files **/squadron/review/pr_markers.py in ."
  - "grep SubmittedReview\\(|Finding\\(|ReviewNode\\(|ThreadNode\\(|ReviewThread\\( in ."
  - "grep reviewers|min_length|empty in tests"
  - "grep squadron-finding|PR-MARKERS|thread_marker in .venv/lib/python3.12/site-packages/squadron"
  - "grep pr_key\\s*=|def .*pr_key|f\"\\{.*\\}#\\{|thread_marker\\( in .venv/lib/python3.12/site-packages/squadron"
  - "grep MARKER|thread_marker|reviewed_marker|DRAFT|pulls/.*comments|create_review|event= in .venv/lib/python3.12/site-packages/squadron"
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/*.py in ."
  - "list_files .venv/lib/python3.12/site-packages/squadron/{review,codehost,pr_comment}*/**/*.py in ."
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/pr_comment*.py in ."
  - "list_files .venv/lib/python3.12/site-packages/squadron/codehost/{github_cli,models}.py in ."
  - "list_files .venv/lib/python3.12/site-packages/squadron/{review,codehost,cli,commands}/**/*post*.py in ."
  - "list_files .venv/lib/python3.12/site-packages/squadron/review/review_client.py in ."
  - "grep reviewed_marker|summary_body|def review_body in .venv/lib/python3.12/site-packages/squadron"
  - "grep claude-sonnet-5-5|claude-sonnet-5-6|sdk in ."
  - "grep @app\\.command|@watch|def (findings|respond|watch|config)|--once|--dry-run|typer\\.Option\\( in src/agent_review/cli.py"
  - "list_files tests/fixtures/github/**/* in ."
  - "grep calc\\.py|To run it again|scratch|clone in project-documents/user/slices/102-slice.write-the-round.md"
  - "grep reviews\\.json|threads\\.json|threads-page|reviews_pull|\"reviews\"|\"threads\" in tests"
  - "grep claude-sonnet-5-5 in ."
  - "grep def review\\(|def pull_request_page|submittedAt in tests"
  - "grep reviewers in src/agent_review"
  - "grep def decide_end|threads|answered|resolved in src/agent_review/end/decide_end.py"
  - "grep Findings: |started by|review \\{|would run|by [a-z]+, submitted|review \\w+ by |submitted 20 in tests"
  - "grep github-actions in project-documents/user/slices/102-slice.write-the-round.md"
  - "grep class Finding\\(|Finding\\(|squadron|MARK_ in tests/support/findings.py"
  - "grep reviewers|copilot|workflow in project-documents/user/slices/102-slice.write-the-round.md"
  - "list_files tests/fixtures/github/addPullRequestReviewThreadReply.json in ."
  - "grep def reviews_argv|def threads_argv|REVIEWS_QUERY in tests"
  - "list_files .venv/bin/sq* in ."
  - "grep \\[answered by the operator\\]|\\[outdated\\]|heading|\\[1\\]  in tests/test_findings_report.py"
  - "grep THREAD_COMMENTS_LIMIT\\s*=|PAGE_SIZE\\s*=|DEFAULT_PAGE in src/agent_review"
  - "grep WOULD_RUN|NO_ROUND|RUN\\s*= in src/agent_review/watch/line_labels.py"
turns: 173
promptTokens: 8178016
cachedTokens: 7760865
cacheWriteTokens: 417013
completionTokens: 266066
durationSeconds: 1116.4
costUsd: 1.196351
runId: agent-kit-108-p456
squadronVersion: 0.26.0
findings:
  - id: F001
    severity: concern
    category: existing-code
    summary: "The reviews response model cannot validate the recorded fixture or the hand-built review nodes"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:87"
  - id: F002
    severity: concern
    category: tests
    summary: "`reviewers = []` inverts an existing test case, and the Test Cases list has no line for D6 or the D7 printing"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:234"
  - id: F003
    severity: concern
    category: walkthrough
    summary: "The walkthrough's expected counts assume one Squadron thread, but step 2 allows any number"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:264-285"
  - id: F004
    severity: concern
    category: architecture
    summary: "The architecture still defines a finding as reviewer-only, and the design's integration requirement does not name that line"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:245"
    conflictsWith: "project-documents/user/architecture/100-arch.review-loop.md"
  - id: F005
    severity: concern
    category: sequence
    summary: "On upgrade, existing operator Squadron reviews make the watcher run rounds unattended"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:100-103"
  - id: F006
    severity: concern
    category: process
    summary: "D8 is handed to the PM, though the plan's option needs no decision and the other option is scope the plan does not give"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:159-167"
  - id: F007
    severity: concern
    category: test-impact
    summary: "The success criterion to add Squadron data to the existing reviews and threads fixtures breaks pinned counts and per-thread assertions"
    location: "tests/test_github_responses.py:33"
  - id: F008
    severity: concern
    category: under-specification
    summary: "Data Flow states the candidate and finding rules without the operator-login exclusion, so with the operator in `reviewers` the agent's replies start rounds"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:100-101"
  - id: F009
    severity: concern
    category: walkthrough
    summary: "Walkthrough preconditions are missing, so steps 3, 6, 7 and 8 cannot produce their stated output from the stated start"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:250"
  - id: F010
    severity: concern
    category: walkthrough
    summary: "The walkthrough uses undefined names and an unnamed clone"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:293-296"
  - id: F011
    severity: concern
    category: under-specification
    summary: "The marker-contract doc is not in the installed package, so the example-line test has no source"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:240"
  - id: F012
    severity: note
    category: walkthrough
    summary: "The `{number}` placeholder is used but never defined"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:261"
  - id: F013
    severity: note
    category: architecture
    summary: "The configuration path in the architecture is stale"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:250"
  - id: F014
    severity: note
    category: proportionality
    summary: "Some scope could be cut from the design"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:184-187"
  - id: F015
    severity: note
    category: spec
    summary: "Two names for the same function"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:86"
  - id: F016
    severity: note
    category: tests
    summary: "The parser duplicates Squadron's rules, and the parity test covers one line"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:116-117"
  - id: F017
    severity: note
    category: trust
    summary: "\"No new trust is given\" overstates what the design does"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:44"
  - id: F018
    severity: note
    category: tests
    summary: "The after-run regression test cannot catch a reply becoming a review"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:230"
  - id: F019
    severity: note
    category: tests
    summary: "No recorded reply-review fixture guards D4 against real host output"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:241"
  - id: F020
    severity: note
    category: spec
    summary: "`docs/PR-MARKERS.md` is not installed, so the example line must be copied in"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:240"
  - id: F021
    severity: note
    category: scope
    summary: "Slice 106 is given a README expectation its plan entry does not contain"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:214"
  - id: F022
    severity: pass
    category: spec
    summary: "The marker parsing rules match Squadron 0.26.0's parser"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:113-114"
  - id: F023
    severity: pass
    category: architecture
    summary: "Only the worker module imports Squadron in `src/`, and the design keeps it that way"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:239"
  - id: F024
    severity: pass
    category: existing-code
    summary: "The reply mutation gives a reply no review id, so the D4 guard has a basis"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:135"
  - id: F025
    severity: pass
    category: existing-code
    summary: "The end rule needs no change for Squadron threads"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md#data-flow"
  - id: F026
    severity: note
    category: error-handling
    summary: "Operator-started threads can now raise `FindingError`, which the design does not list"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:119-124"
  - id: F027
    severity: note
    category: under-specification
    summary: "D5 rejects hiding the marker, but the marker is the first line of every Squadron finding the worker reads"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:140-145"
  - id: F028
    severity: note
    category: alignment
    summary: "\"No new trust is given\" overstates the change"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:44"
  - id: F029
    severity: note
    category: under-specification
    summary: "`decide_watch`'s wiring is not specified"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:91"
  - id: F030
    severity: note
    category: test-impact
    summary: "D4's premise that a reply appears as a separate operator review is not recorded in any fixture"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:135"
  - id: F031
    severity: note
    category: test-impact
    summary: "Test Cases omit D7's printed summary and the `[squadron]` mark"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:339-342"
  - id: F032
    severity: note
    category: alignment
    summary: "Squadron's listing and its parser disagree on some threads"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:113-115"
  - id: F033
    severity: note
    category: proportionality
    summary: "Some fields have no consumer"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:88"
  - id: F034
    severity: note
    category: walkthrough
    summary: "The walkthrough's model ID is not in the current model list"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:260"
  - id: F035
    severity: pass
    category: boundary
    summary: "Squadron stays out of the parent process"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:116-117"
  - id: F036
    severity: pass
    category: alignment
    summary: "D1 and the review-posting premise match Squadron's code"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:111-117"
  - id: F037
    severity: pass
    category: alignment
    summary: "The round record, end rule and measure are untouched"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:64"
---

# Review: slice — slice 108

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 20 findings | $0.6293 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 22 findings | $0.5641 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 16 → 11 findings | $0.0030 |

## Findings

### [CONCERN] The reviews response model cannot validate the recorded fixture or the hand-built review nodes

Line 87 adds `first_comment_body` to the reviews path and line 208 gives the query, but it never says how `ReviewNode` (`src/agent_review/host/github_responses/review_node.py:10-15`) validates the new `comments` connection, or whether that field is required.
- `tests/fixtures/github/reviews.json` has no `comments` key. With a required field, `read_call` → `_validate` (`src/agent_review/host/gh_calls.py:146-157`) raises `HostError`, so `test_read_reviews_from_the_recording` (`tests/test_github_host.py:209-223`) fails.
- The hand-built nodes break the same way: `review()` and `reviews_page()` (`tests/test_github_host.py:195-206`), `test_two_pages_of_reviews_join_without_pending_ones` (`:226-248`), and the pending-review JSON in `tests/test_answered_review.py:43-55`.
- Reusing the existing `Connection` (`src/agent_review/host/github_responses/connection.py:10-14`) will fail, because it requires `pageInfo` and the query asks only for `nodes`. The design should name a model without `pageInfo`.
- Line 241 says the fixtures "include" Squadron responses without naming files. The design should say whether `reviews.json` is re-recorded (which changes the expected authors at `test_github_host.py:214-218`) or a second fixture is added, and which tests change with it.

Reviewer: haiku-xhigh, run 1

Also raised in run 1: "Two new fields and two new parameters break constructions and call sites the design does not list; the claim at line 246 is false" (project-documents/user/slices/108-slice.answer-squadron-reviews.md:246)

Line 246 says the existing tests "pass with no change other than the new arguments." Concretely:
- `SubmittedReview.first_comment_body` (line 87) has no default. Positional constructions break at `tests/support/host_setup.py:27`, `tests/test_answered_review.py:16`, `tests/test_check_unattended_round.py:47`, `tests/test_decide_watch.py:68`, `tests/test_respond_report.py:401`, and the equality at `tests/test_github_host.py:219`.
- `Finding.squadron_finding_id` (line 88) has no default. `tests/support/findings.py:28` builds `Finding` without it, so every test that uses the `finding()` helper fails.
- `answered_review` gains two parameters. Its callers are `src/agent_review/round/run_round.py:97`, `src/agent_review/watch/watcher.py:173`, `tests/test_answered_review.py:25,30,35,39,40,54`, `tests/test_decide_watch.py:155`, and `tests/test_decide_watch_after_run.py:55`.
- `select_findings` gains a parameter. Its callers are `src/agent_review/review_state.py:53`, `tests/test_findings.py` (lines 40, 47, 58, 64, 73, 79, 89, 96, 102), and `tests/test_findings_report.py:73`.
The design should say the new fields default to `None`, and list the test files and helpers it updates, in place of the sentence at line 246.

Also raised in run 2: ""No change to existing tests" is false: the new required fields and the `comments` node break constructors, helpers and the reviews fixture" (tests/support/host_setup.py:27)

The design adds `SubmittedReview.first_comment_body` (line 87), `Finding.squadron_finding_id` (line 88) and `ReviewNode.comments` (line 208) with no defaults. Line 246 says existing tests pass "with no change other than the new arguments". They do not:
- Positional three-argument `SubmittedReview(...)`: tests/support/host_setup.py:27, tests/test_answered_review.py:16, tests/test_check_unattended_round.py:47, tests/test_decide_watch.py:68, tests/test_respond_report.py:401. Equality at tests/test_github_host.py:219.
- `Finding(...)`: tests/support/findings.py:28.
- Review nodes with no `comments` key: the helper at tests/test_github_host.py:195-197, tests/test_answered_review.py:46-47, tests/test_cli_watch.py:76, and tests/fixtures/github/reviews.json. That fixture is also the reviews response of the dry-round setup (tests/support/dry_round_setup.py:68) and is parsed at tests/test_github_responses.py:89.

Fix: list these updates in Integration Requirements. Either re-record the reviews fixture with `comments` on each node, or give `ReviewNode.comments` a default and say so.

### [CONCERN] `reviewers = []` inverts an existing test case, and the Test Cases list has no line for D6 or the D7 printing

Removing `min_length=1` from `reviewers` (`src/agent_review/config/repository_config.py:28`, named at line 93) makes the existing ERROR_CASES entry "empty reviewers" (`tests/test_config.py:120-124`) fail, because it expects a `ConfigError`. Line 234 states the new behavior as a success criterion, but the Test Cases list (lines 307-342) has no line for it. The D7 change for empty reviewers (`started by: nobody`, `src/agent_review/findings_report.py:99-101`) has no test line either. Since a Squadron-only repository is normal use, the fix is these lines: "`reviewers = []` loads; a section without the key fails naming `reviewers`" and "with `reviewers = []`, the summary reads `started by: nobody`." Invert the existing case.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "`reviewers = []` contradicts the existing "empty reviewers" config test" (tests/test_config.py:121-124)

`RepositoryConfig.reviewers` is `Field(min_length=1)` (src/agent_review/config/repository_config.py:28). The case "empty reviewers" expects a load error naming the key. D6 (lines 147-151) makes that load succeed, and the design does not list the change. Fix: name this test in D6, and turn the case into "`reviewers = []` loads" in Test Cases.

### [CONCERN] The walkthrough's expected counts assume one Squadron thread, but step 2 allows any number

Step 2 accepts "at least one" marker line (line 264). Step 3 then expects `Findings: 2` (line 270), step 4 expects `Findings: 1` (line 272), and step 6 expects "two replies" (line 285). Those values hold only if the model opens exactly one thread and the scratch workflow opens exactly one thread. Step 4's `github-actions` login is also an assumption about the scratch configuration. Step 2 is the one place the thread count is known, so the expected values should be written from it: `Findings: N+1` at step 3, `Findings: N` at step 4, and N+1 replies at step 6.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Expected counts and "two replies" assume Squadron posts exactly one thread, and step 8 has no retry" (project-documents/user/slices/108-slice.answer-squadron-reviews.md:270-272)

Squadron's thread count is model output. Step 3 expects `Findings: 2` (one workflow thread and one Squadron thread), step 4 expects `Findings: 1`, and step 6 expects "two replies" (line 285). Two Squadron threads break all three. Step 8 (line 301) needs a new thread from a second Squadron run, and a run that finds nothing new posts no review (`review_pr_post.py:154`). Step 8 has no retry, though step 2 has one (line 264). Squadron's counts line prints `Threads: K posted` (`review_pr_inline.py:120-129`). Fix: derive the expected counts from K (Findings = workflow threads + K, replies = workflow threads + K), and in step 8 rerun with another model when K is 0.

### [CONCERN] The architecture still defines a finding as reviewer-only, and the design's integration requirement does not name that line

The architecture's Overview (line 27) says a finding is a thread "started by a reviewer the configuration allows." The Authority section (line 48) and D2 add the operator's marked thread. The architecture contradicts itself. Line 245 lists only Data Flow step 4 and the Configuration paragraph for editing. Add the "A finding" definition at architecture line 27 to that list, so the architecture reads one way.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Architecture line 27 still defines a finding as reviewer-started only, and the design's integration list misses it" (project-documents/user/slices/108-slice.answer-squadron-reviews.md:245)

The architecture's Overview (line 27) defines a finding as "one unresolved review thread started by a reviewer the configuration allows". Its Authority section (line 48), added for this slice, adds the operator's marked threads, so the architecture contradicts itself. Line 245 asks for edits to Data Flow step 4 and the Configuration paragraph only. Fix: add the definition at line 27 to line 245's list. Reverting the design to line 27 would remove the slice's feature, which is why this departure is tagged.

### [CONCERN] On upgrade, existing operator Squadron reviews make the watcher run rounds unattended

Any Squadron review the operator posted before this slice carries the marker in its first comment, so `answered_review` returns it on the first poll. With no round record, `check_unattended_round` (`src/agent_review/round/check_unattended_round.py:42-48`) treats it as due. The watcher then does one of two things:
- If unresolved threads remain, it runs a round and pushes to the operator's branch.
- If none remain, `run_round` writes a "finished, nothing to do" record (`src/agent_review/round/run_round.py:114-119`), which counts toward `round_limit` (`src/agent_review/end/check_loop_ended.py:55-56`).
The design does not mention this. Copilot reviews already trigger rounds on existing PRs, which is precedent. Recommended fix: state that this upgrade behavior is intended, and add a Test Case line: "a Squadron review posted before this slice, on a PR with no round record, is due."

Reviewer: haiku-xhigh, run 1

### [CONCERN] D8 is handed to the PM, though the plan's option needs no decision and the other option is scope the plan does not give

The status "pending-pm" (line 160) holds the whole slice. Going on does not need a PM answer. The plan entry (project-documents/user/architecture/100-slices.review-loop.md:24) covers "a review that ... posted", and Squadron posts no review when it plans no thread (`.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_post.py:154`, `if inline.plan.planned:`). So "no" (line 165) is the plan's scope. "Yes" (line 164) adds a read of the reviewed marker (written as the summary's last line, `review_pr_inline.py:61-67`), a host field for the comment's edit time, and a settle delay. The plan assigns none of that. Fix: decide "no" now, move "yes" to a follow-up, delete the pending status, and drop the conditional exclusion at line 63. This is also the proportionality cut: the heaviest option where the plan's lighter option meets the requirement.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The success criterion to add Squadron data to the existing reviews and threads fixtures breaks pinned counts and per-thread assertions

Line 241 asks for the existing `threads.json` and `reviews.json` to "include responses recorded from a pull request Squadron reviewed". The current pins are:
- `threads.json` has 6 threads (tests/test_github_responses.py:33, tests/test_github_host.py:67).
- Every thread's first author is asserted to be copilot (tests/test_github_host.py:75-76).
- `reviews.json` has 6 reviews (tests/test_github_responses.py:93) and a fixed author list (tests/test_github_host.py:213-218).

Both files are also the default responses of the round tests (tests/support/gh.py:99, tests/support/dry_round_setup.py:55-70). Fix: add separate fixture files (for example `squadron-threads.json` and `squadron-reviews.json`), leave the two existing files unchanged, and name the new files in Technical Requirements.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Data Flow states the candidate and finding rules without the operator-login exclusion, so with the operator in `reviewers` the agent's replies start rounds

Step 1 (line 100) makes the candidates "the reviews by allowed reviewers" plus the operator's Squadron reviews. Step 2 (line 101) makes an allowed reviewer's thread a finding. The operator's login can be in `reviewers`, and D2 and D4 say the marker still decides in that case (lines 121, 136). But the first clause of step 1 admits every reply review the agent posts (each is a COMMENTED operator review, line 135), and the first clause of step 2 admits unmarked operator threads. The exclusion appears only in D2, D4 and the tests at lines 327 and 335. The `answered_review` contract (lines 196-199) does not carry it. Read from the Data Flow, `watch` starts a round for each reply until the round limit. Fix: state in both steps, and in the contract's docstring, that for the operator's login only the marker counts, whatever `reviewers` holds.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Walkthrough preconditions are missing, so steps 3, 6, 7 and 8 cannot produce their stated output from the stated start

- Step 3 expects the workflow's thread to be a finding, with no `Left out` line. That needs the workflow's login (`github-actions`, as step 4 shows) in the scratch section's `reviewers`. The walkthrough never says so, and slice 102's walkthrough does not set `reviewers` either.
- If the scratch section has `request_review_from` set (slice 102's step 7 sets `@copilot`), each round that pushes asks for a review (`src/agent_review/round/review_request.py:26-43`). Where GitHub does not record that request, the round ends handed to a person (project-documents/user/slices/102-slice.write-the-round.md, lines 574-578). Then step 6 does not print `round 1  finished`, and step 7 prints a different line.

Fix: add to line 250 that the scratch section's `reviewers` includes `github-actions` (restored after step 4) and that `request_review_from` is unset.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The walkthrough uses undefined names and an unnamed clone

`{number}` (lines 261-262) is never defined; the design defines only `{pr1}`, `{name}` and `{operator}`. Step 8 says "In the clone" (line 293) without naming one, and `{branch}` (line 296) is not defined. Slice 102's "To run it again" makes its clone in a new temporary directory (project-documents/user/slices/102-slice.write-the-round.md, lines 472-475). Fix: define `{number}` as the number of `{pr1}`, define `{branch}` as the branch those commands create, and say which clone step 8 uses.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The marker-contract doc is not in the installed package, so the example-line test has no source

Lines 240 and 310 require "the example line from `docs/PR-MARKERS.md`". That file is not in the project tree (including `.venv`) and not in `.venv/lib/python3.12/site-packages/squadron/`. `squadron/review/pr_markers.py` names it as the contract, and the section numbers the design cites (line 35: section 2; line 63: sections 1 and 4) cannot be checked here. Fix: name where the file comes from (Squadron's repository at 0.26.0), or drop the doc-line case and keep the `thread_marker` case at line 311, which already covers the format.

Reviewer: haiku-xhigh, run 2

### [NOTE] The `{number}` placeholder is used but never defined

Step 2 uses `{number}` in `repos/{name}/pulls/{number}/comments`. The Names paragraph (line 250) defines `{pr1}` as a URL and nothing for the number. Define it, or derive it from `{pr1}`.

Reviewer: haiku-xhigh, run 1

### [NOTE] The configuration path in the architecture is stale

The walkthrough uses `~/.config/agent-review/config.toml`, which matches the code (`src/agent_review/config/path.py:10`). The architecture's Technology section (`100-arch.review-loop.md:89`) still says `~/.config/review-agent/`. This is an architecture edit, not a design defect. Fix the architecture text when the design is committed.

Reviewer: haiku-xhigh, run 1

### [NOTE] Some scope could be cut from the design

The overall size fits the 3/5 effort, but several pieces carry no weight:
- `SquadronThreadMarker.sha` (line 186) and `key` (line 185) are parsed, but no caller reads them. The parser needs only a presence check on `sha`.
- `Finding.squadron_finding_id` (line 88) is used only as a flag for the `[squadron]` mark and the summary. A `from_squadron: bool` does the same job.
- The sentence at line 215 ("`squadron_marker.py` is where a later reader ... would go") speculates about a consumer that does not exist.
- The Patterns section (lines 171-173) restates D1 and `login_in`.
- The "Yes" branch of D8 (lines 162-167) could be shortened to a pointer, since D8 is pending.

Reviewer: haiku-xhigh, run 1

### [NOTE] Two names for the same function

The component table (line 86) names `is_squadron_comment(body, ref)`. The API contract (line 191) and the Test Cases (line 309) name `squadron_marker_for(body, ref)`. Use one name.

Reviewer: haiku-xhigh, run 1

### [NOTE] The parser duplicates Squadron's rules, and the parity test covers one line

Importing Squadron's parser is rejected for the architecture's boundary reason, which is sound. But the one parity test (line 117) builds one line. Drift in edge cases would not be caught. Run the Test Cases' inputs through Squadron's `parse_thread_marker` inside the test, so the two parsers are compared on each case.

Reviewer: haiku-xhigh, run 1

### [NOTE] "No new trust is given" overstates what the design does

Line 360 says Squadron's first-comment text reaches the worker as the operator's comment. That text is model output over the PR diff, and the operator's login is what makes it trusted. The worker already reads the diff, so the added exposure is small. Change line 44 to say what trust is given, rather than "no new trust."

Reviewer: haiku-xhigh, run 1

### [NOTE] The after-run regression test cannot catch a reply becoming a review

`RecordingHost.reply_to_thread` (`tests/support/recording_host.py:212-220`) adds a comment to the thread but no review. So `tests/test_decide_watch_after_run.py` cannot detect a regression of D4. Success criterion 230 is covered only by the hand-built unit case at line 336 and by walkthrough step 7. Make `reply_to_thread` add an operator review whose first comment is the reply, and add a Squadron-review case to the after-run parametrization.

Reviewer: haiku-xhigh, run 1

### [NOTE] No recorded reply-review fixture guards D4 against real host output

The reply mutation sends no `pullRequestReviewId` (`src/agent_review/host/github_mutations.py:3-10`), which matches D4's claim that each reply becomes its own review. That claim is checked only by hand on a scratch PR. Add one recorded reply-review response to the fixtures named at line 241, so the guard is tested against real output.

Reviewer: haiku-xhigh, run 1

### [NOTE] `docs/PR-MARKERS.md` is not installed, so the example line must be copied in

The contract file is not in the installed Squadron 0.26.0 package. `pr_markers.py:5` names it. The test inputs at lines 240 and 310 that come from it need the literal line copied into the test. Using `thread_marker` output as the fallback is fine. The `pr_key` format (`PullRequestRecord.key`) also has no installed producer, so walkthrough step 2's output is the only check on it.

Reviewer: haiku-xhigh, run 1

### [NOTE] Slice 106 is given a README expectation its plan entry does not contain

The plan entry for 106 (`project-documents/user/architecture/100-slices.review-loop.md:27`) covers the README generally, with no Squadron content. Either add this expectation to the plan entry for 106, or drop it from this design.

Reviewer: haiku-xhigh, run 1

### [PASS] The marker parsing rules match Squadron 0.26.0's parser

D1's rules match `squadron/review/pr_markers.py:94-108` and `_fields` at lines 72-91. The checks are: first line after leading whitespace, key as the next token, `sha` and `id` required and non-empty, trailing `-->` and `\r` stripped, unknown fields ignored. The summary and reviewed prefixes differ from the thread prefix, so the Test Cases at line 317 hold.

Reviewer: haiku-xhigh, run 1

### [PASS] Only the worker module imports Squadron in `src/`, and the design keeps it that way

The current imports are in `src/agent_review/worker/child.py:29-86` only. The design adds the parser in a module with no Squadron import, and the test may import Squadron.

Reviewer: haiku-xhigh, run 1

### [PASS] The reply mutation gives a reply no review id, so the D4 guard has a basis

The mutation at `src/agent_review/host/github_mutations.py:3-10` sends no `pullRequestReviewId`. A reply therefore cannot join a Squadron review, which is what D4 relies on.

Reviewer: haiku-xhigh, run 1

### [PASS] The end rule needs no change for Squadron threads

`answered_threads` in `src/agent_review/end/decide_end.py:78-86` matches threads by the round records' verdict ids, not by reviewer login. Squadron threads that a round answered are therefore handled without change.

Reviewer: haiku-xhigh, run 1

### [NOTE] Operator-started threads can now raise `FindingError`, which the design does not list

Operator-started marked threads now become findings, and `_to_finding` raises `FindingError` on a truncated thread (`src/agent_review/findings/select.py:48-51`; limit 100 at `src/agent_review/host/port/limits.py:3`). Before this slice those threads were excluded without that check. A Squadron thread with more than 100 comments would now fail the round and `findings` for the whole pull request. That is unlikely. Add a Test Cases line: "operator's marked thread with comments truncated → FindingError naming the URL, as for a reviewer's".

Reviewer: haiku-xhigh, run 2

### [NOTE] D5 rejects hiding the marker, but the marker is the first line of every Squadron finding the worker reads

The worker receives each Squadron thread's first comment (trusted, line 360), and that comment's first line is the marker. A worker that quotes the thread in its reply fails `validate_answer` twice, and the round is handed to a person. The rejection at line 145 says hiding "does not stop a worker from writing one", which ignores that hiding would reduce the echo. Consider giving the worker the comment without its marker line, and add a test line for a reply that echoes the marker.

Reviewer: haiku-xhigh, run 2

### [NOTE] "No new trust is given" overstates the change

Line 44 says no new trust is given, and line 360 says the text reaches the worker "like anything else the operator writes". Squadron's text is model output over the diff, and it now reaches the worker with the operator's trust. Copilot's model-written text already reaches the worker on the same terms as an allowed reviewer's, so the trust is not new in kind. Say that, and drop "no new trust".

Reviewer: haiku-xhigh, run 2

### [NOTE] `decide_watch`'s wiring is not specified

The component table says `decide_watch` prints "Squadron review" for a Squadron review. The list of functions that take the operator and ref (line 90) leaves it out, and the contract (lines 191-199) does not cover it. The `RoundContext` it already receives has `operator` and `ref`, which is enough. Say that `decide_watch` calls `is_squadron_review(due, context.operator, context.ref)`.

Reviewer: haiku-xhigh, run 2

### [NOTE] D4's premise that a reply appears as a separate operator review is not recorded in any fixture

D4 says the reply behavior was "checked on a scratch pull request". The repository's reviews fixture has no operator reply review. The reply mutation omits `pullRequestReviewId` (`src/agent_review/host/github_mutations.py:5-6`), which is consistent with that behavior. Development Approach step 1 saves raw responses, so include one reply review in the saved fixture; then the premise is tested without a live run. Walkthrough step 7 is the only live check.

Reviewer: haiku-xhigh, run 2

### [NOTE] Test Cases omit D7's printed summary and the `[squadron]` mark

No Test Cases line covers the summary with `reviewers = []` ("started by: nobody") or the `Squadron threads by {operator}` part, nor the `[squadron]` heading mark. The walkthrough covers them, and a line for each is cheap. The existing pins at `tests/test_findings_report.py:179-180` and `tests/test_cli_watch.py:120` still pass, because they match substrings and non-Squadron text.

Reviewer: haiku-xhigh, run 2

### [NOTE] Squadron's listing and its parser disagree on some threads

D1 says the two tools "then agree on which threads are Squadron's" (line 115). Squadron's `parse_thread_marker` strips leading whitespace, but its listing (`squadron/codehost/github_reviews.py:65-69`, `marked_threads`) uses `body.startswith(marker)` and is case-sensitive on the key. The design's parser is more lenient, so the two can disagree on a thread with leading spaces or a key in another case. Narrow the claim to the parse, or accept the disagreement and say so.

Reviewer: haiku-xhigh, run 2

### [NOTE] Some fields have no consumer

`SquadronThreadMarker.sha` (lines 184-187) is parsed and only checked for presence (D1, line 115); nothing reads it. `Finding.squadron_finding_id` (line 88) is read only for the `[squadron]` mark, which a boolean would carry. Keep only what a consumer reads, or say which later slice reads these.

Reviewer: haiku-xhigh, run 2

### [NOTE] The walkthrough's model ID is not in the current model list

Steps 2 and 8 pass `--model claude-sonnet-5-5`. The same ID appears in the project's config tests (`tests/support/config_text.py`), so it may be intended. It is not among the current model IDs listed for this environment (Sonnet is `claude-sonnet-5-6`). Confirm it resolves on the `sdk` profile before step 2 spends.

Reviewer: haiku-xhigh, run 2

### [PASS] Squadron stays out of the parent process

`squadron_marker.py` imports no Squadron. Rejecting `squadron.review.pr_markers` is consistent with `tests/test_worker_imports.py:11-17` (only `worker/child.py` may import Squadron) and `:20-29` (the worker package loads neither Squadron nor typer). The duplicated parser is the price of those tests.

Reviewer: haiku-xhigh, run 2

### [PASS] D1 and the review-posting premise match Squadron's code

Squadron's `parse_thread_marker` (`squadron/review/pr_markers.py:94-108`) reads the first line only, strips whitespace and `\r`, ignores unknown fields, and requires non-empty `sha` and `id`. The key format `host/owner/repo#number` matches `pr_key` (`squadron/codehost/models.py:33-38`). Squadron posts all its threads in one review, from one call per run (`review_pr_post.py:156-160`), and each thread's first line is the marker (`squadron/review/pr_threads.py:103`). That is D4's premise.

Reviewer: haiku-xhigh, run 2

### [PASS] The round record, end rule and measure are untouched

The end rule reads only verdict thread ids (`src/agent_review/end/decide_end.py:78-86`, `107`), so D3's change to "answered" does not reach it. Line 64's exclusion matches the code.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 27005 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 173
- Tokens — prompt / cached / cache write / completion / reasoning: 8178016 / 7760865 / 417013 / 266066 / not computed
- Duration: 1116.4 s
- Cost: $1.20
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

- Finding 1: fixed. `ReviewNode.comments` is a new model holding only `nodes`, defaulting to None; `SubmittedReview.first_comment_body` and the `Finding` field default too. The integration requirement now lists the test files that gain arguments in place of the "no change" sentence.
- Finding 2: fixed. D6 names the inverted "empty reviewers" case; Test Cases gained the `reviewers = []` load line and the `started by: nobody` line.
- Finding 3: fixed. Step 2 defines K; steps 3, 4 and 6 state their counts from K; step 8 has the retry.
- Finding 4: fixed. The architecture's definition of a finding now includes the operator's marked thread, and the integration requirement names it.
- Finding 5: fixed. Data Flow says the upgrade behavior is intended, and Test Cases has the line.
- Finding 6: fixed. D8 is decided: a review that opened no thread does not count. The other option is deferred to https://github.com/ecorkran/agent-review/issues/1. The conditional exclusion is gone.
- Finding 7: fixed. Two new fixture files, `squadron-reviews.json` and `squadron-threads.json`; the existing two are not changed.
- Finding 8: fixed. Data Flow steps 1 and 2 and the `answered_review` docstring say the operator's login is checked first and only the marker counts for it.
- Finding 9: fixed. The walkthrough states `reviewers = ["github-actions"]` and that `request_review_from` and `request_review` are not set.
- Finding 10: fixed. `{number}`, `{branch}` and `{clone}` are defined, and step 8 says where each command runs.
- Finding 11: fixed. The Overview says where the contract file is (Squadron's repository, `v0.26.0`), and the example line is written out in Test Cases to be copied into the test.
- Finding 12: fixed with finding 10.
- Finding 13: fixed. The architecture's Files line now says `agent-review`.
- Finding 14: applied in part. The marker dataclass is cut, `Finding` carries `from_squadron: bool`, the speculative line under Provides and the `login_in` bullet are removed, and D8 is short.
- Finding 15: fixed. One name, `is_squadron_comment`.
- Finding 16: no change (note).
- Finding 17: fixed. The Value bullet says what trust is given.
- Finding 18: no change (note).
- Finding 19: no change (note).
- Finding 20: resolved with finding 11.
- Finding 21: fixed. The slice 106 expectation is removed.
- Finding 22: pass, no change.
- Finding 23: pass, no change.
- Finding 24: pass, no change.
- Finding 25: pass, no change.
- Finding 26: no change (note; the truncation check applies to every finding as it does now).
- Finding 27: no change (note; D5's check is the guard, and hiding was rejected).
- Finding 28: fixed with finding 17.
- Finding 29: no change (note).
- Finding 30: no change (note).
- Finding 31: the `nobody` line was added for finding 2; nothing more.
- Finding 32: fixed. D1 no longer claims the two tools agree on every thread.
- Finding 33: fixed with finding 14.
- Finding 34: no change (note; the ID is the one the project's own-review configuration uses).
- Finding 35: pass, no change.
- Finding 36: pass, no change.
- Finding 37: pass, no change.
