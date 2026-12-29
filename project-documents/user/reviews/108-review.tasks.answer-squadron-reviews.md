---
docType: review
layer: project
reviewType: tasks
slice: answer-squadron-reviews
projectRules: [general.md]
project: review-agent
verdict: CONCERNS
verdictSource: derived
sourceDocument: project-documents/user/tasks/108-tasks.answer-squadron-reviews.md
aiModel: haiku-xhigh-x2
aiRecipe: true
recipeComplete: true
status: complete
dateCreated: 20261222
dateUpdated: 20261222
reviewedSha: 3cdd62db8c06117235c00c7279e338ddb17c5883
reviewedBlob: 633030527945b3e76f04e2268b9c185fa0a2b146
reviewedBlobCurrent: false
injected:
  - key: input
    path: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md"
    chars: 21034
    sha256: 545ff426a42e8bc7ec257d441d5fb6b484c568d5cc93232315d1169f23de0717
    whole: true
  - key: against
    path: "project-documents/user/slices/108-slice.answer-squadron-reviews.md"
    chars: 26453
    sha256: f83ebcea72718b922824d85e7bc81e1956716ac407b66b83bb88d75d2893e665
    whole: true
filesRead:
  - "src/agent_review/findings/select.py"
  - "src/agent_review/findings/finding.py"
  - "src/agent_review/round/answered_review.py"
  - "src/agent_review/round/__init__.py"
  - "src/agent_review/host/github_queries.py"
  - "src/agent_review/host/github_responses/review_node.py"
  - "src/agent_review/host/github_responses/readiness_commits.py"
  - "src/agent_review/host/github_responses/connection.py"
  - "src/agent_review/host/github_responses/__init__.py"
  - "src/agent_review/host/github_mapping.py"
  - "src/agent_review/host/port/submitted_review.py"
  - "src/agent_review/config/repository_config.py"
  - "src/agent_review/config/config.py"
  - "src/agent_review/config/watch_config.py"
  - "src/agent_review/config/path.py"
  - "src/agent_review/findings_report.py"
  - "src/agent_review/watch/decide_watch.py"
  - "src/agent_review/worker/read_answer.py"
  - "src/agent_review/watch/watcher.py"
  - "src/agent_review/round/run_round.py"
  - "src/agent_review/review_state.py"
  - "src/agent_review/round/check_unattended_round.py"
  - "tests/test_worker_imports.py"
  - "tests/test_config.py"
  - "tests/test_findings.py"
  - "tests/test_answered_review.py"
  - "tests/test_findings_report.py"
  - "tests/test_worker_answer.py"
  - "tests/support/host_setup.py"
  - "tests/support/round_helpers.py"
  - "tests/support/replaying_runner.py"
  - "tests/test_github_queries.py"
  - "tests/support/config_text.py"
  - "tests/support/gh.py"
  - "tests/support/findings.py"
  - "tests/support/recording_host.py"
  - "src/agent_review/host/github.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_markers.py"
  - "src/agent_review/cli.py"
  - "tests/fixtures/github/reviews.json"
  - "tests/fixtures/github/threads.json"
  - "tests/test_decide_watch.py"
  - "src/agent_review/logins.py"
  - "project-documents/user/slices/102-slice.write-the-round.md"
  - "tests/test_imports.py"
  - ".venv/bin/sq"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr.py"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_post.py"
  - ".venv/lib/python3.12/site-packages/squadron/codehost/github_reviews.py"
  - ".venv/lib/python3.12/site-packages/squadron/review/pr_threads.py"
  - ".venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_inline.py"
  - "tests/test_cli_watch.py"
  - "tests/support/run_stage.py"
  - "tests/test_github_responses.py"
  - "tests/test_github_host.py"
  - "src/agent_review/end/decide_end.py"
  - "src/agent_review/target.py"
  - "project-documents/user/architecture/100-arch.review-loop.md"
searches:
  - "list_files src/agent_review/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "list_files tests/fixtures/**/* in ."
  - "grep answered_review\\(|select_findings\\(|unanswered_findings\\(|validate_answer\\(|check_unattended_round\\(|decide_watch\\(|render_findings_report\\(|to_submitted_reviews\\(|read_findings\\( in /Users/manta/source/repos/manta/agent-kit"
  - "grep REVIEWS_QUERY|reviews_argv|read_reviews|SubmittedReview\\(|ReviewNode\\(|\"reviews\" in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .venv/lib/*/site-packages/squadron/review/pr_markers*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep def thread_marker|def summary_marker|def reviewed_marker|squadron-finding in /Users/manta/source/repos/manta/agent-kit/.venv/lib"
  - "grep no round|would run|NO_ROUND|WOULD_RUN|\"run\"|\"would run\"|once|dry_run|dry-run in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep dry_run|dry-run|would run|def test_|Watcher\\( in /Users/manta/source/repos/manta/agent-kit/tests/test_watcher.py"
  - "grep def test_|unattended|RoundRefusedError|add_review|open_thread|Squadron|import in /Users/manta/source/repos/manta/agent-kit/tests/test_run_round_unattended.py"
  - "grep class PullRequestRef|def login_in|DELETED_ACCOUNT\\s*=|def parse_pull_request_url|^    (host|owner|repository|number): in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "list_files {CHANGELOG.md,DEVLOG.md,project-documents/user/architecture/100-arch.review-loop.md,project-documents/user/slices/102-slice.write-the-round.md} in /Users/manta/source/repos/manta/agent-kit"
  - "grep To run it again|calc\\.py|git clone|gh pr create|gh pr close in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep reviewers in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep ^## |Unreleased|^###  in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep no-save|\"--cwd\"|\"--inline\"|\"--post\"|\"--profile\"|\"--model\" in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep __all__|round\\.__all__|agent_review\\.round|agent_review\\.round import|api_surface|exports in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep squadron|watch\\]|poll_seconds in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep CHANGELOG|DEVLOG in /Users/manta/source/repos/manta/agent-kit/project-documents/user/tasks"
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/{cli,__main__,review/*}*.py in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .venv/bin/sq* in /Users/manta/source/repos/manta/agent-kit"
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/*cli*/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep no-save|--cwd|--inline|--post|--profile|--model|def review_pr|refuse|no remote|remote in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr.py"
  - "grep no-save|\"--cwd\"|\"--inline\"|\"--post\" in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli"
  - "list_files .venv/lib/python3.12/site-packages/squadron/codehost/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep create_review|/reviews|pull_request_review|PullRequestReview|comments=|event= in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_inline.py"
  - "grep create_review|/reviews|def post_review|def create_pull_request_review|thread_marker in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_post.py"
  - "grep reviews|pulls/|event|comments|thread_marker|def  in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/github_reviews.py"
  - "grep thread_marker\\(|def thread_drafts|def build_inline_plan|body= in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr_inline.py"
  - "grep thread_marker\\(|def thread_drafts|def build_inline_plan|def thread_body|ThreadDraft\\( in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_threads.py"
  - "grep thread_marker\\(|def thread_drafts|def build_inline_plan|ThreadDraft\\(|dedup|already in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_thread_placement.py"
  - "grep CHANGED_LINES_MARGIN\\s*=|def plan_threads|def plan_inline|resolved|is_resolved|existing in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_threads.py"
  - "grep CHANGED_LINES_MARGIN in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_thread_placement.py"
  - "grep CHANGED_LINES_MARGIN\\s*[:=]|CHANGED_LINES_MARGIN =  in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/rounds/changed_lines.py"
  - "grep def list_marked_threads|isResolved|is_resolved|resolved in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/github_cli.py"
  - "grep def key|return f\"\\{|#\\{ in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/codehost/models.py"
  - "grep author=(host\\.operator|OPERATOR|operator)|\\(OPERATOR\\.login|operator\\.login\\]|reviewers=\\[.*(operator|OPERATOR)|\\[OPERATOR\\.login|operator-login\"\\]|\"operator-login\"\\] in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep SubmittedReview\\(|add_review\\(|pull_request_page\\(\"reviews\"|\"reviews\" in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^\\s*(from|import) squadron|squadron in /Users/manta/source/repos/manta/agent-kit"
  - "grep addPullRequestReviewThreadReply|pullRequestReviewId|REPLY_MUTATION|def reply_to_thread in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "list_files project-documents/ai-project-guide/{project-guides/rules/python.md,tool-guides/*} in /Users/manta/source/repos/manta/agent-kit"
  - "grep ^#+ |Authority|Configuration|finding in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-arch.review-loop.md"
  - "list_files project-documents/ai-project-guide/**/*.md in /Users/manta/source/repos/manta/agent-kit"
  - "list_files **/{answered_review,select,read_answer,decide_watch,review_state,findings_report,squadron_marker,repository_config,github_queries}.py in ."
  - "list_files **/{run_round,watcher,finding,submitted_review,review_node,github_mapping,readiness_commits}.py in ."
  - "list_files **/{test_findings,test_findings_report,test_answered_review,test_run_round_unattended,test_watcher,test_decide_watch,test_decide_watch_after_run,test_worker_answer,test_config,test_github_host,test_github_responses,test_worker_imports,replaying_runner,host_setup,round_helpers}.py in ."
  - "list_files **/{pyproject.toml,CHANGELOG.md,DEVLOG.md,100-arch.review-loop.md,102-slice.write-the-round.md} in ."
  - "grep reviewers in /Users/manta/source/repos/manta/agent-kit/src"
  - "grep reviewers|empty reviewers|missing reviewers in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep REVIEWS_QUERY|REVIEW_THREADS_QUERY|squadron|reviews.json|threads.json in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep select_findings|answered_review|decide_watch\\(|validate_answer|Finding\\(|read_findings|render_findings_report|add_review|open_thread|FindingSelection\\( in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep def thread_marker|def summary_marker|def reviewed_marker|squadron-finding|squadron-summary|squadron-reviewed|def pr_key|PR-MARKERS in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep squadron|pytest|ruff|pyright in /Users/manta/source/repos/manta/agent-kit/pyproject.toml"
  - "grep def login_in|DELETED_ACCOUNT in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "list_files .venv/lib/python3.12/site-packages/squadron/**/*{marker,pr_,review}* in ."
  - "list_files .venv/lib/python3.12/site-packages/squadron*/**/*.py in /Users/manta/source/repos/manta/agent-kit"
  - "grep no-save|\"--cwd\"|\"--profile\"|\"--inline\"|\"--post\"|MARKER_PREFIX =|claude-sonnet-5 in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron"
  - "grep claude-sonnet-5|sonnet-5-|claude-sonnet in /Users/manta/source/repos/manta/agent-kit"
  - "grep no.save|cwd|profile|inline|--post|typer.Option in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/cli/commands/review_pr.py"
  - "grep sonnet-5|no-save|--cwd in /Users/manta/source/repos/manta/agent-kit/DEVLOG.md"
  - "grep started by|unresolved threads|would run: review|review \\d+ by|\"review \"|Findings:  in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^def |RunStage\\(|add_review|dry_run|reviewers|operator|answer_threads in /Users/manta/source/repos/manta/agent-kit/tests/test_run_round_unattended.py"
  - "grep ^def |^[A-Z_]+ = |dry_run=True|add_review|operator|REVIEWER in /Users/manta/source/repos/manta/agent-kit/tests/test_watcher.py"
  - "grep comments\\[-1\\]|\\.answered|answered_threads|def answered in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep poll_seconds|def require_watch|agent-review/config|config\\.toml\" in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep ^## |^### |Unreleased in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep To run it again|^## |^###  in /Users/manta/source/repos/manta/agent-kit/project-documents/user/slices/102-slice.write-the-round.md"
  - "grep def check_loop_ended|def end_pull_request|raise RoundRefusedError|decide_end\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_review/end"
  - "grep round_limit|no review is due|names review in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep \"--config\"|config_path.*Option|--config-file in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep default_config_path|config_path\\(|AGENT_REVIEW|typer.Option\\(.*config in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep ^#+ |definition of a finding|A finding|reviewers|Authority|subsystem|Configuration in /Users/manta/source/repos/manta/agent-kit/project-documents/user/architecture/100-arch.review-loop.md"
  - "grep squadron|Squadron|reviewers in /Users/manta/source/repos/manta/agent-kit/CHANGELOG.md"
  - "grep answered in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^MARKER_PREFIX|^def |MARKER_PREFIX in /Users/manta/source/repos/manta/agent-kit/.venv/lib/python3.12/site-packages/squadron/review/pr_comment.py"
  - "list_files .venv/bin/sq* in /Users/manta/source/repos/manta/agent-kit"
  - "grep \"--once\"|\"--dry-run\"|\"--cwd\" in /Users/manta/source/repos/manta/agent-kit/src/agent_review"
  - "grep repository_config\\(\\[|reviewers = \\[|OPERATOR = |Operator\\( in /Users/manta/source/repos/manta/agent-kit/tests"
turns: 172
promptTokens: 8737940
cachedTokens: 8286446
cacheWriteTokens: 451372
completionTokens: 264255
durationSeconds: 1060.5
costUsd: 1.226362
runId: agent-kit-108-p456
squadronVersion: 0.26.0
findings:
  - id: F001
    severity: concern
    category: sequencing
    summary: "Task 13 cannot be checked off on its own"
    location: "tests/test_config.py:120-124"
  - id: F002
    severity: concern
    category: recovery
    summary: "The live config is trimmed with no restore on an interrupted run"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:243-258"
  - id: F003
    severity: concern
    category: coverage
    summary: "Task 18 asks to confirm an architecture paragraph that was never updated"
    location: "project-documents/user/architecture/100-arch.review-loop.md:50"
  - id: F004
    severity: concern
    category: accuracy
    summary: "The `[watch]` step can make the live config unloadable"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:243"
  - id: F005
    severity: concern
    category: coverage
    summary: "The operator-reply fixture uses a path the agent does not use"
    location: "src/agent_review/host/github_mutations.py:3-8"
  - id: F006
    severity: concern
    category: recovery
    summary: "The retry rule for a missing review URL can loop on Squadron's dedupe"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:299"
  - id: F007
    severity: concern
    category: accuracy
    summary: "Task 15 misdescribes the test helper"
    location: "tests/test_findings_report.py:48-73"
  - id: F008
    severity: concern
    category: existing-tests
    summary: "A second test that D6 breaks is not named"
    location: "tests/test_config.py:166-170"
  - id: F009
    severity: concern
    category: specification
    summary: "Task 3 drops the marker-prefix check D1 requires"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:92-94"
  - id: F010
    severity: concern
    category: preconditions
    summary: "The walkthrough's Before step omits two values its steps rely on"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:243"
  - id: F011
    severity: note
    category: clarity
    summary: "Task 10's whole-round test needs more setup than the task says"
    location: "tests/support/run_stage.py:61-63"
  - id: F012
    severity: note
    category: clarity
    summary: "Task 8's \"give the helpers what they lack\" names nothing"
    location: "tests/test_findings.py:17-36"
  - id: F013
    severity: note
    category: clarity
    summary: "Task 6 asks for \"the marker line's body\""
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:125"
  - id: F014
    severity: note
    category: clarity
    summary: "`{pr1}` is never defined as a URL"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:244"
  - id: F015
    severity: note
    category: clarity
    summary: "Task 2 leaves two commands unspecified"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:72"
  - id: F016
    severity: note
    category: granularity
    summary: "Tasks 11 and 12 are too small to stand alone"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:183-198"
  - id: F017
    severity: note
    category: coverage
    summary: "The second-round path is checked only live"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:226"
  - id: F018
    severity: note
    category: scope
    summary: "On upgrade, the watcher starts rounds unprompted"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:105"
  - id: F019
    severity: note
    category: clarity
    summary: "The step-8 code block omits the command its result needs"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:296-299"
  - id: F020
    severity: pass
    category: coverage
    summary: "Every Test Cases line and requirement has a task"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:88-198"
  - id: F021
    severity: pass
    category: accuracy
    summary: "The Squadron APIs the tasks call exist in 0.26.0"
    location: ".venv/lib/python3.12/site-packages/squadron/review/pr_markers.py:62"
  - id: F022
    severity: pass
    category: accuracy
    summary: "Existing-code claims, defaults and commit markers hold"
    location: "src/agent_review/round/answered_review.py:11"
  - id: F023
    severity: note
    category: specification
    summary: "Task 4 has no test data for the summary and reviewed marker cases"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:102"
  - id: F024
    severity: note
    category: coverage
    summary: "Task 12 tests the marker only on the second line"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:194"
  - id: F025
    severity: note
    category: coverage
    summary: "No unit test covers the watcher's no-round path after a round"
    location: "tests/test_watcher.py"
  - id: F026
    severity: note
    category: specification
    summary: "Task 8's instruction names helper gaps that don't exist"
    location: "tests/test_findings.py:17-36"
  - id: F027
    severity: note
    category: granularity
    summary: "Tasks 11/12 and 15/16 are small enough to merge"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:191-198"
  - id: F028
    severity: note
    category: granularity
    summary: "Task 10 bundles four test areas into one task"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:170-181"
  - id: F029
    severity: note
    category: scope
    summary: "The CHANGELOG entries in Task 18 are not in the design"
    location: "CHANGELOG.md:12"
  - id: F030
    severity: pass
    category: coverage
    summary: "Test Cases coverage: every line maps to a task"
    location: "project-documents/user/slices/108-slice.answer-squadron-reviews.md:305-343"
  - id: F031
    severity: pass
    category: existing-code
    summary: "Squadron's `thread_marker` matches what Task 4 imports"
    location: ".venv/lib/python3.12/site-packages/squadron/review/pr_markers.py:62"
  - id: F032
    severity: pass
    category: sequencing
    summary: "Commit markers sit at tested points"
    location: "project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:86"
  - id: F033
    severity: pass
    category: existing-code
    summary: "Named code, symbols and signatures exist as described"
    location: "src/agent_review/round/run_round.py:97"
---

# Review: tasks — slice 108

**Verdict:** CONCERNS
**Model:** haiku-xhigh-x2

## Recipe

Recipe `haiku-xhigh-x2`; complete: yes.

| Stage | Kind | Alias | Answering model | Outcome | Findings | Cost |
|---|---|---|---|---|---|---|
| review haiku-xhigh, 1 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 19 findings | $0.7742 |
| review haiku-xhigh, 2 of 2 | review | haiku-xhigh | claude-haiku-5-5 | ok | 17 findings | $0.4510 |
| dedupe haiku | dedupe | haiku | claude-haiku-5-5 | ok | 13 → 10 findings | $0.0012 |

## Findings

### [CONCERN] Task 13 cannot be checked off on its own

Task 13 (lines 200-207) drops `min_length=1` from `reviewers` (`src/agent_review/config/repository_config.py:28`). The existing "empty reviewers" entry in `ERROR_CASES` (`tests/test_config.py:120-124`) expects `reviewers = []` to fail, so the suite fails as soon as Task 13 lands. Line 207 admits the checks pass only after Task 14. That breaks "all must pass before a task is checked off" (line 51) and the rule that each task be independently completable. Fix: move the `ERROR_CASES` removal and the loads-as-empty test into Task 13, or merge 13 and 14. The commit marker is already at Task 14 (line 217).

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 13 cannot pass its checks until Task 14 runs" (project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:206-207)

Task 13's success criterion says the four checks pass "once Task 14's change to `tests/test_config.py` is made". Line 51 requires all four to pass before any task is checked off. So Task 13 can't be checked off as written, and the first green point is the commit at line 217. The change Task 13 forces (the `ERROR_CASES` "empty reviewers" entry at `tests/test_config.py:120-124` now loads) is a mechanical update, which line 52 puts in the task that makes the change. Fix: move Task 14's test edits into Task 13, or merge the two tasks under one commit.

### [CONCERN] The live config is trimmed with no restore on an interrupted run

The "Before" step (243) deletes every other repository's table from `~/.config/agent-review/config.toml`. The only restore is Step 9 (253), which runs only if the run reaches it. A run killed partway, or one handed off at Steps 6 or 8 (258) and started again, leaves other repositories unconfigured in the live file. Nothing in the plan undoes that. Fix: at the start of Task 17, if the copy exists, copy it back over the live file first and then trim; keep the copy as the original, and restore from it on every exit path.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "The live configuration has no restore path if the run stops early" (project-documents/user/tasks/108-tasks.answer-squadron-reviews.md:243-253)

The CLI has no option to choose another file: `config_path()` always returns `~/.config/agent-review/config.toml` (`src/agent_review/config/path.py:8-10`). So Task 17 edits the user's real configuration. The Before step deletes every other repository's table, and step 9 (line 253) is the only place that restores it. If the run is killed, or stops on a failure, that state stays until someone reruns the task and it reaches step 9. Fix: make the restore an exit path for any stop, and have the Before step restore the working file first if it already differs from the copy.

### [CONCERN] Task 18 asks to confirm an architecture paragraph that was never updated

Task 18 (line 265) asks to confirm that the Configuration paragraph says what was built. Line 50 reads "**Configuration** fixes which repositories, which reviewers, which commands, the round limit and whether the agent may merge." It does not say `reviewers` may be empty (D6, design lines 149-153). The Overview (line 27) and Data Flow step 4 (line 57) were updated, but this paragraph was not, and design line 240 expects it. Fix: have Task 18 add the D6 sentence rather than confirm it.

Reviewer: haiku-xhigh, run 1

Also raised in run 2: "Task 18 confirms an architecture paragraph that no task edits" (project-documents/user/architecture/100-arch.review-loop.md:50)

The design's Integration Requirements (design line 240) say the architecture's Configuration paragraph says what this slice built. The definition of a finding (line 27) and Data Flow step 4 (line 57) were already edited. The Configuration paragraph still reads "fixes which repositories, which reviewers, ..." and does not say `reviewers` may now be empty (D6). Task 18 (line 265) only asks the agent to confirm, and no task edits the paragraph. Fix: have Task 18 edit the paragraph to say `reviewers` may be `[]`.

### [CONCERN] The `[watch]` step can make the live config unloadable

Line 243 says to "add a `[watch]` table". `watch` already requires one (`src/agent_review/config/config.py:32`; the required-table tests are at `tests/test_config.py:412-422`), so an operator who has run `watch` probably has it. TOML rejects a table defined twice, so the step would stop the real config from loading. Fix: set `poll_seconds = 60` in the existing `[watch]` table, and add the table only when none exists.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The operator-reply fixture uses a path the agent does not use

Task 2 records the operator's reply with REST (line 72). The agent's own replies go through `addPullRequestReviewThreadReply` with only `pullRequestReviewThreadId` and `body` (`github_mutations.py:3-8`, sent from `src/agent_review/host/github.py:179-181`). D4 (design line 137, "checked on a scratch pull request") and walkthrough step 7 depend on the review shape the agent's path creates, and only the REST shape is recorded. A GraphQL reply may create a pending review (dropped by `to_submitted_reviews`, since `submittedAt` is None) or a COMMENTED one, and the plan does not check which. Fix: in Task 2, add one reply through the same mutation, record the review it produces, and assert its shape in Task 6 or Task 10.

Reviewer: haiku-xhigh, run 1

### [CONCERN] The retry rule for a missing review URL can loop on Squadron's dedupe

Design line 299 (step 8), and Task 2 line 84, say to rerun `sq` with another `--model` when no review URL prints. Squadron also posts no review when every planned thread matches one already on the pull request. `_matching_threads` (`.venv/lib/python3.12/site-packages/squadron/review/pr_threads.py:123-139`) matches on the same finding id, or on the same path, not outdated, within `CHANGED_LINES_MARGIN = 3` (`squadron/review/rounds/changed_lines.py:20`). `list_marked_threads` returns resolved threads too (`squadron/codehost/github_cli.py:447-448`). If a Squadron thread from step 2 is still on the same file within three lines of the step-8 defect, the new thread is "already on the pull request", and another model will not change that. Fix: tell the walkthrough to read Squadron's `Threads:` counts line first (`counts_text`, `squadron/cli/commands/review_pr_inline.py:120-125`). Place the second defect more than three lines from any open Squadron thread, or name this outcome as a failed step.

Reviewer: haiku-xhigh, run 1

### [CONCERN] Task 15 misdescribes the test helper

Task 15 (line 224) says the file's `state` helper "takes the thread's marker from `pull_request_key(REF)`". The helper takes `threads`, `lookup` and `author` and passes the threads to `select_findings` (line 73). It has no marker parameter. The marker belongs in each test's comment body, built from `pull_request_key(REF)`. Fix the sentence.

Reviewer: haiku-xhigh, run 1

### [CONCERN] A second test that D6 breaks is not named

`test_error_names_key_as_written` writes `reviewers = []` and expects a `ConfigError` naming `.reviewers`. D6 (design line 152) reverses that behaviour, so the test fails once Task 13 lands. Task 14 (lines 212-213) names only the `ERROR_CASES` entry. Line 52 says a test whose assertion D reverses must be noted under the task with its decision. This one is not, so the four checks stay red after Task 14. Fix: add a bullet to Task 14 that replaces this test with one that asserts `reviewers = []` loads, noted against D6.

Reviewer: haiku-xhigh, run 2

### [CONCERN] Task 3 drops the marker-prefix check D1 requires

Task 3 says to read the first line, strip whitespace, `\r` and `-->`, split "the rest" on whitespace, and require the first token to equal the key. It never says the line must start with `THREAD_MARKER_PREFIX`. D1 (design line 115) requires that, and Squadron's parser checks it (`.venv/lib/python3.12/site-packages/squadron/review/pr_markers.py:77-79`). Without the check, a first line that has the key and `sha`/`id` fields but no prefix would count, and D1 says it must not. The task also doesn't say to strip the closing `-->` before splitting, as Squadron does (`pr_markers.py:81-82`). Otherwise `id=abc-->` is read as a non-empty id. Fix: state the prefix check and the strip-then-split order.

Reviewer: haiku-xhigh, run 2

### [CONCERN] The walkthrough's Before step omits two values its steps rely on

Line 243 removes `request_review_from` and `request_review` and adds `[watch]`. The design's walkthrough (design line 245) also sets `reviewers = ["github-actions"]`, which step 3's expected output and step 4's "Set reviewers back" assume. It also needs `round_limit` of at least 2. Step 8 starts round 2, and `check_round_can_start` refuses once the record holds `round_limit` rounds (`src/agent_review/round/check_round_can_start.py:63`). If the user's scratch section has another reviewer or `round_limit = 1`, steps 3 and 8 fail for a reason the walkthrough never mentions, and line 241 would make the agent read that as a slice bug. Fix: have the Before step set both values.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 10's whole-round test needs more setup than the task says

`RunStage.review` takes no first-comment body, and `answer_threads` (`tests/support/host_setup.py:30-37`) opens reviewer-authored threads only. Line 175 names changes to `add_review` and `open_thread` but not how the test puts an operator thread with a marker into `host.threads` and scripts the worker's `fixed` answer. Say so, or add the optional body to `RunStage.review`.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 8's "give the helpers what they lack" names nothing

The `comment` and `thread` helpers already take author, body, url, id, resolution, outdated and truncation. Line 150 should name what is missing, such as a ref at the call sites or a marker body, or drop the instruction.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 6 asks for "the marker line's body"

`first_comment_body` is the whole first comment's body (design line 87), not one line. Say "the body whose first line is the marker".

Reviewer: haiku-xhigh, run 1

### [NOTE] `{pr1}` is never defined as a URL

The design's Names paragraph (design line 245) defines `{clone}`, `{branch}` and `{number}`, not `{pr1}`. `findings`, `watch` and `respond` take a URL (`src/agent_review/review_state.py:32`), so `{pr1}` must be the URL from Task 2's `{url}`. Say so.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 2 leaves two commands unspecified

Line 72 needs the REST id of the Squadron thread's first comment, and the task does not say where to read it (`gh api repos/{name}/pulls/{number}/comments`). Line 75 says to send `REVIEWS_QUERY` "from a temporary file" without the `gh api graphql` form (for example `-F query=@file`) or the variables (`owner`, `name`, `number`, `pageSize`, with `cursor` omitted). `tests/support/gh.py:70-80` shows the argument pattern.

Reviewer: haiku-xhigh, run 1

### [NOTE] Tasks 11 and 12 are too small to stand alone

Task 12 adds one case to the existing parametrized `test_each_validation_reason` (`tests/test_worker_answer.py:102-122`). Merging it into Task 11 would leave the commit marker at line 198 unchanged.

Reviewer: haiku-xhigh, run 1

### [NOTE] The second-round path is checked only live

Success criterion line 226 (a second Squadron review starts one more round) is not a Test Cases line, so it is not a gap. It is covered only by live step 8 in Task 17. `check_unattended_round` already has tests for a newer review, so one unit test in Task 10 would cover the watcher's side.

Reviewer: haiku-xhigh, run 1

### [NOTE] On upgrade, the watcher starts rounds unprompted

A Squadron review posted before this slice, on an open pull request with no round record, is due at the next poll. `watch` then runs an unattended round, with model spend, pushes and resolved threads. The design calls this intended (line 105), and Test Cases line 336 covers it. Task 17 does not exercise it, and the task file does not tell the operator to expect it.

Reviewer: haiku-xhigh, run 1

### [NOTE] The step-8 code block omits the command its result needs

The block ends at `respond`. Line 299 expects `agent-review findings {pr1}` to show round 2 naming `{id2}`, but that command is not in the block. Add it.

Reviewer: haiku-xhigh, run 1

### [PASS] Every Test Cases line and requirement has a task

Each line of design Test Cases (design lines 307-343) maps to a task: Task 4 (marker), Task 8 (findings), Task 10 (answered review, watch and round), Task 12 (validation), Task 14 (config and summary) and Task 16 (`decide_watch`). Each Technical Requirement and Integration Requirement is also covered.

Reviewer: haiku-xhigh, run 1

### [PASS] The Squadron APIs the tasks call exist in 0.26.0

`thread_marker(pr_key, sha, finding_id)` (`pr_markers.py:62-64`) matches Task 4's call. Its parser requires `sha` and `id` (`pr_markers.py:105-107`), as D1 says. `sq review pr` takes `--cwd`, `--no-save`, `--post`, `--inline`, `--profile` and `--model` (`squadron/cli/commands/review_pr.py:224-307`), and `--inline` requires `--post`. Record keys are `host/owner/repository#number` (`squadron/codehost/models.py:38`), as D1 assumes.

Reviewer: haiku-xhigh, run 1

### [PASS] Existing-code claims, defaults and commit markers hold

The Context Summary's existing code is present with the signatures the tasks change. `answered_review` has two callers (`run_round.py:97`, `watcher.py:173`). `decide_watch` already receives `context`, so `context.operator` and `context.ref` are available. No `reviewers` consumer indexes into the list, so an empty list is safe outside the config check. The new fields have defaults, so existing constructions (`tests/test_github_host.py:219`) keep working. Each commit marker (lines 86, 108, 131, 155, 181, 198, 217, 237, 271) follows a point where the four checks pass.

Reviewer: haiku-xhigh, run 1

### [NOTE] Task 4 has no test data for the summary and reviewed marker cases

The design case "The summary marker or the reviewed marker at the start → false" (design line 315) needs concrete strings. Squadron provides them: `squadron.review.pr_markers.reviewed_marker(pr_key, sha)` (`pr_markers.py:67`) and `squadron.review.pr_comment.MARKER_PREFIX` (`<!-- squadron-review:`, `pr_comment.py:18`). The task is completable without them, but naming the sources would stop a junior agent from inventing strings.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 12 tests the marker only on the second line

D5's reason is a reply that begins with the marker (design line 145). The check is an `in` test, so the second-line case meets the design's "containing" wording and covers the code path. A first-line case would also test the reason D5 gives. Consider adding one.

Reviewer: haiku-xhigh, run 2

### [NOTE] No unit test covers the watcher's no-round path after a round

Success criterion 5 (design line 225) says the watcher starts no round after the agent's replies. The design's answered-review cases (line 334) cover `answered_review` and `check_unattended_round`. Task 10 tests only the dry-run `would run:` line (task line 177). The watcher's own path (`Watcher._examine`, `src/agent_review/watch/watcher.py:169-174`) is checked only by live step 7. Add a watcher test where the record names the Squadron review and a reply review follows it, expecting a `no round:` line.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 8's instruction names helper gaps that don't exist

Task 8 (line 150) says to "give the file's `thread` and `comment` helpers what they lack". `comment(author, body, url)` already takes the body that the marker cases need, and `thread(...)` already takes `is_resolved`, `is_outdated` and `comments_truncated`. The design's findings cases need nothing more. Say what to add, or drop the sentence.

Reviewer: haiku-xhigh, run 2

### [NOTE] Tasks 11/12 and 15/16 are small enough to merge

Task 12 is one test bullet, and Tasks 15 and 16 each change one line of output. Merging 11 with 12 and 15 with 16 keeps the test-with pattern and the commit points. This is optional.

Reviewer: haiku-xhigh, run 2

### [NOTE] Task 10 bundles four test areas into one task

It covers seven answered-review cases, the support helper changes, a two-run whole round and a watcher test, all at effort 2/5. Splitting out the whole-round test would give a clearer stopping point. This is optional.

Reviewer: haiku-xhigh, run 2

### [NOTE] The CHANGELOG entries in Task 18 are not in the design

The design never mentions CHANGELOG.md. The `[Unreleased]` section with Added and Changed headings exists (lines 12-34), so the entry follows the project's practice. It is not a design requirement, so keep it only if the project wants it.

Reviewer: haiku-xhigh, run 2

### [PASS] Test Cases coverage: every line maps to a task

Marker cases map to Task 4, Findings to Task 8, Answered review to Task 10, the reply case to Task 12, `decide_watch` to Task 16, the reviews response to Task 6, and the `reviewers` and `findings` summary cases to Task 14. Functional criteria 1 to 9 map to tasks or to the live walkthrough in Task 17.

Reviewer: haiku-xhigh, run 2

### [PASS] Squadron's `thread_marker` matches what Task 4 imports

`thread_marker(pr_key, sha, finding_id)` exists with the signature Task 4 uses. `THREAD_MARKER_PREFIX` is `<!-- squadron-finding:` (line 16), as D1 and Task 3 assume. The pin is `squadron-ai==0.26.0` (`pyproject.toml:12`).

Reviewer: haiku-xhigh, run 2

### [PASS] Commit markers sit at tested points

The markers are at lines 86, 108, 131, 155, 181, 198, 217, 237 and 271. Each follows a task whose four checks are listed, and none sits after a task with no tests. Task 17 has no marker, and its changes are committed under Task 18's marker at line 271.

Reviewer: haiku-xhigh, run 2

### [PASS] Named code, symbols and signatures exist as described

The `answered_review` callers are at `run_round.py:97` and `watcher.py:173`. `select_findings` is called only from `review_state.py:53`. The `REVIEWS_QUERY` node is at `host/github_queries.py:59`. `SubmittedReview` has the three fields Task 5 assumes (`submitted_review.py:10-15`). `reviewers` has `min_length=1` at `repository_config.py:28`. `MARK_OUTDATED` is at `findings_report.py:18`. The `would run` explanation is built at `decide_watch.py:44`. `validate_answer` is at `worker/read_answer.py:42`. `open_thread` takes only `thread_id` today, as Task 10 assumes.

Reviewer: haiku-xhigh, run 2

### Run Digest

- Response length: 19027 chars
- Response is newline-free: no
- Tool calls made: not offered
- Tool calls failed: not computed
- Stop reason: not computed
- Output budget: backend default
- System prompt: not computed
- Settings sources: not computed
- Reasoning characters: not computed
- Effort: backend default
- Turns: 172
- Tokens — prompt / cached / cache write / completion / reasoning: 8737940 / 8286446 / 451372 / 264255 / not computed
- Duration: 1060.5 s
- Cost: $1.23
- `## Summary` located: not computed
- `## Findings` located: not computed
- Finding-shaped matches — whole response: not computed
- Finding-shaped matches — inside fences: not computed
- Finding-shaped matches — in findings section: not computed
- Finding-shaped matches — surviving validation: not computed

## Resolution

- Finding 1: fixed. The two `tests/test_config.py` changes that D6 forces moved into Task 13, so its four checks pass on their own; Task 14 holds only the new tests.
- Finding 2: fixed. Task 17's Before step first copies an earlier attempt's copy back over the live file. Step 9 restores, compares and deletes the copy, and also runs when the walkthrough ends unfinished.
- Finding 3: rejected, not true. The paragraph meant is component 2, **Configuration**, which commit `3cdd62d` edited to say the list may be empty (D6). The reviewer read the one-line Configuration bullet under Authority, which is still correct.
- Finding 4: fixed. Task 17 sets `poll_seconds` in the existing `[watch]` table and adds the table only when there is none.
- Finding 5: fixed. Task 2 replies through `REPLY_TO_THREAD_MUTATION`, and its success criteria require that the reply's review has `submittedAt` set. Task 6 already asserts that `read_reviews` returns that review. The design's Development Approach says the same.
- Finding 6: fixed in the design. Step 8 puts the second defect in a new file, so no existing thread is near it and a missing review URL means only that the model did not flag it. Task 2 and step 2 run on a pull request with no Squadron thread, so nothing can be matched there.
- Finding 7: fixed. Task 15 says the marker line is built in the test, in the body of the thread's first comment.
- Finding 8: fixed. Task 13 names `test_error_names_key_as_written`. It is kept with `[""]` as its invalid value, because it pins how the key is written, not that an empty list fails. The design's list of affected tests names it too.
- Finding 9: fixed. Task 3 requires the prefix and gives the order: strip, check the prefix, remove the prefix and `-->`, split.
- Finding 10: fixed. Task 17's Before step sets `reviewers` and a `round_limit` of at least 2; the design's Names paragraph gives the limit.
- Finding 11: no change (note). Task 10 already gives `add_review` and `open_thread` the arguments the test needs; the rest is the implementer's.
- Finding 12: fixed. The sentence is replaced by "Use the file's `thread` and `comment` helpers."
- Finding 13: fixed. Task 6 says "the body that starts with the marker".
- Finding 14: no change (note). `{pr1}` is used as the URL in every command of the walkthrough.
- Finding 15: no change for the query's arguments (note); `tests/support/gh.py` shows them. The REST comment id is no longer needed after finding 5.
- Finding 16: rejected (note). The implementation and its test stay separate tasks, as the test-with pattern has them.
- Finding 17: no change (note). `check_unattended_round` has tests for a newer review, and step 8 covers the whole path.
- Finding 18: no change (note). Intended, and stated in the design under Data Flow.
- Finding 19: no change (note). The text under the block names the command.
- Finding 20: no change (pass).
- Finding 21: no change (pass).
- Finding 22: no change (pass).
- Finding 23: no change (note). The task can be completed without it.
- Finding 24: no change (note). The check is for the prefix anywhere, so the second-line case covers it.
- Finding 25: no change (note). The refusal is tested in Task 10 and the watcher's line in live step 7.
- Finding 26: fixed with finding 12.
- Finding 27: rejected (note), as finding 16.
- Finding 28: rejected (note). The four areas test one change and share one commit.
- Finding 29: no change (note). The CHANGELOG entry is the project's practice for every slice.
- Finding 30: no change (pass).
- Finding 31: no change (pass).
- Finding 32: no change (pass).
- Finding 33: no change (pass).
