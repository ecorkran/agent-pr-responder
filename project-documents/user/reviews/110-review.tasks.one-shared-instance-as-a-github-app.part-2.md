---
docType: review
layer: project
reviewType: tasks
slice: one-shared-instance-as-a-github-app
targetKind: slice
rulesSource: project
conventionsSource: none
projectRules: []
project: review-agent
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md
aiModel: claude-haiku-5-5
aiProfile: sdk
status: complete
dateCreated: 20261230
dateUpdated: 20261230
reviewedSha: 945340044da3c92c6a138845e3a79ebd53204e49
reviewedBlob: 05b1ccc6bef2e8de612c1d82c0be0e52ecdaafd7
reviewedBlobCurrent: true
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 41
injected:
  - key: input
    path: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md"
    chars: 27975
    sha256: 9c44eb8a7a5b2165e7274d7ca9eaf3cbd2c570f2a15c36531052eb94920a78bc
    whole: true
  - key: against
    path: "project-documents/user/slices/110-slice.one-shared-instance-as-a-github-app.md"
    chars: 51293
    sha256: ac327daaf3ab042091764ce07eb25827f733b414e0fe5def7e3fc31e5de6fc42
    whole: true
filesRead:
  - "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-1.md"
  - "src/agent_pr_responder/config/config.py"
  - "src/agent_pr_responder/settings_source.py"
  - "src/agent_pr_responder/worker/process_worker.py"
  - "tests/test_worker_imports.py"
  - "src/agent_pr_responder/watch/watcher.py"
  - "src/agent_pr_responder/host/github_authored_pull_requests.py"
  - "src/agent_pr_responder/measure.py"
  - "src/agent_pr_responder/instance.py"
searches:
  - "list_files **/pyproject.toml in ."
  - "list_files project-documents/user/tasks/110-tasks* in ."
  - "grep class (HostCredentials|CommandRunner|Participants|Operator|GitHubHost|Workspace|Worktree|ProcessWorker|Watcher|CommitIdentity|LineLabel)\\b in ."
  - "list_files src/agent_pr_responder/**/*.py in ."
  - "list_files tests/**/*.py in ."
  - "grep \\.repositories\\b|lookup_repository|load_config\\(|config_path in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep author \\{|author\\b.*login in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep name = \"(pyjwt|cryptography)\" in /Users/manta/source/repos/manta/agent-kit/uv.lock"
  - "grep ^(def |class |    def |async def )|^[A-Z_]+ = |sys.stdin|stdin|json\\.loads|model_env|allowed_tools|tools in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/worker"
  - "grep ^(def |class |[A-Z_]+ = )|viewer_permission|viewerPermission|author_is|login_in|operator in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/round/check_round_can_start.py"
  - "grep ^class |^    def __init__ in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/errors.py"
  - "grep ^class |^    def [a-z_]+\\(|^def  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/port/host_port.py"
  - "grep ^class |def read_pull_request|def list_open|def list_pull_requests|def identify_operator in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep ^class |^    def [a-z_]+\\(|^def |^[A-Z_]+ = |^    [A-Z_]+ =  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/watch"
  - "grep squadron in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep HOME|TMPDIR|CLAUDE_CODE_OAUTH_TOKEN|def |model_env in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/workspace/build_isolated_env.py"
  - "grep squadron|agent_pr_responder\\.worker in /Users/manta/source/repos/manta/agent-kit/tests/test_imports.py"
  - "grep ^    [a-z_]+: |^class |^[A-Z_]+ =  in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/config"
  - "grep Author\\(|author_login=|\"author\"|author: in /Users/manta/source/repos/manta/agent-kit/tests"
  - "grep class Author|class PullRequestComment|class PullRequest\\b|class SubmittedReview|class ThreadComment|class ReviewThread|author_login|author in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host"
  - "grep def test_|repositories|missing|Field required|no repository in /Users/manta/source/repos/manta/agent-kit/tests/test_config.py"
  - "grep def test_|pyjwt|cryptography|uv|lock|Dockerfile in /Users/manta/source/repos/manta/agent-kit/tests/test_dockerfile_pins.py"
  - "grep MAX_PAGES|oldest|ORDER|orderBy|first:|def |search|1000|limit|cap|bound in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/github_open_pull_requests.py"
  - "grep def |SEARCH|1000|limit|bound|days|since|search_query|incomplete|isIncomplete|90 in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host/github_authored_pull_requests.py"
  - "list_files {docs/**/*.md,CHANGELOG.md,DEVLOG.md,README.md,docs/*.toml} in ."
  - "grep ASC|DESC|orderBy|CREATED|MAX|limit|bound in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/host"
  - "grep @app\\.command|^def [a-z_]+\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/cli.py"
  - "grep def |class |Protocol in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/process/command_runner.py"
  - "grep def prepare_round|def answer_in_worktree|def run_round\\b|def read_round_context|def run_round_command|def check_isolation|def run\\( in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder"
  - "grep Instance\\(|open_instance|def test_ in /Users/manta/source/repos/manta/agent-kit/tests/test_instance.py"
  - "grep ignored|ignore in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/round_record"
  - "grep def find_round_record|class RoundRecordLookup|ignored|participants\\. in /Users/manta/source/repos/manta/agent-kit/src/agent_pr_responder/round_record/find.py"
sectionsInDocument: 26
sectionsCovered: 26
effort: xhigh
turns: 42
promptTokens: 1948833
cachedTokens: 1736392
cacheWriteTokens: 212411
completionTokens: 153014
durationSeconds: 609.8
costUsd: 0.518634
costBasis: provider
squadronVersion: 0.26.15
findings:
  - id: F001
    severity: concern
    category: proportionality
    summary: "Task 35 is too large and ships without tests of its own"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:239-251"
  - id: F002
    severity: concern
    category: coverage
    summary: "Behaviors the design names have no test task"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:246-248"
  - id: F003
    severity: concern
    category: existing-code
    summary: "Task 32 does not say which commands use `open_instance`, so `findings` and `report` could change for one person"
    location: "src/agent_pr_responder/instance.py:20-32"
  - id: F004
    severity: concern
    category: error-handling
    summary: "Key lines are never put in the redaction register"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:200-201"
  - id: F005
    severity: concern
    category: state
    summary: "A kill during the starts-file write leaves a temporary file that nothing removes"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:217"
  - id: F006
    severity: concern
    category: sequencing
    summary: "Task 30 leaves a merged branch on the scratch repository, which Task 42 forbids"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:175"
  - id: F007
    severity: note
    category: error-handling
    summary: "Task 22's register refusal has no defined outcome"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:78"
  - id: F008
    severity: note
    category: coverage
    summary: "Task 26 omits the message the walkthrough checks, and two rules have no test"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:127-128"
  - id: F009
    severity: note
    category: scope
    summary: "Task 37's live call does not say what to send"
    location: "src/agent_pr_responder/worker/child.py:164"
  - id: F010
    severity: note
    category: existing-code
    summary: "Re-recording the fixtures can change the values existing tests assert"
    location: "tests/fixtures/github/pull-request.json"
  - id: F011
    severity: note
    category: state
    summary: "Nothing says how a person recovers an unreadable starts file"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:321"
  - id: F012
    severity: note
    category: scope
    summary: "Task 20 does not define `AppCredentials`' constructor"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:57"
  - id: F013
    severity: note
    category: existing-code
    summary: "The owner-record skip needs more than the existing lookup gives"
    location: "src/agent_pr_responder/round_record/find.py:21"
  - id: F014
    severity: note
    category: proportionality
    summary: "Task 39 bundles a decision, a run and three hooks"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:290-301"
  - id: F015
    severity: note
    category: coverage
    summary: "\"Replies carry the app's name\" is proven only by the walkthrough step that may stay blocked"
    location: "project-documents/user/tasks/110-tasks.one-shared-instance-as-a-github-app-2.md:259-260"
  - id: F016
    severity: pass
    category: coverage
    summary: "Task 25 names every direct read of `config.repositories`"
    location: "src/agent_pr_responder/watch/watcher.py:93"
  - id: F017
    severity: pass
    category: coverage
    summary: "The Squadron-import rule is already tested"
    location: "tests/test_worker_imports.py:11"
  - id: F018
    severity: pass
    category: coverage
    summary: "Task 40's \"search matching more than it returns\" describes existing behavior"
    location: "src/agent_pr_responder/host/github_authored_pull_requests.py:58"
---

# Review: tasks — slice 110

**Verdict:** CONCERNS
**Model:** claude-haiku-5-5

## Findings

### [CONCERN] Task 35 is too large and ships without tests of its own

Task 35 is rated 4/5 and has seven bullets. They cover the shared watcher, the watch loop, `LineLabel`, the `findings`, `respond` and `end` commands, the refusal removal, and the reports, across at least six modules. It has no test item. Its commit is deferred to Task 36 (line 263), so the command and report changes are first tested in a commit that also contains the watcher. Split it into (a) the shared watcher, the watch loop and `LineLabel`, and (b) the three commands and the reports. Give each its own test item directly after it.

### [CONCERN] Behaviors the design names have no test task

Four items the design requires are not tested by any task:
1. `respond` refusing `off` (line 246). Success criterion "off does nothing, by the watcher, `respond` or `end`" (design line 396) is covered for the watcher and for `end` (Test Cases line 505 via Task 39), but no test names `respond`. `findings` for `off`, which says nothing is read (design line 267), is not named either.
2. The D11 lines: `run (fix, for {login})`, `list (for {login})`, `no round (for {login})`, `skipped (for {login})`, and the one line for a repository with no usable settings file, printed only when it changes (design lines 259-266).
3. The report naming the writer and the owner when they differ (line 248).
4. Integration requirement "`report` on a shared instance counts the app's round records on every author's pull requests" (design line 418). Task 40's tests (line 308) cover the day count, a listed pull request and the search bound, but not this count.

Add these to Task 36 or Task 40.

### [CONCERN] Task 32 does not say which commands use `open_instance`, so `findings` and `report` could change for one person

Part 1's `Instance` reads no file and starts no command, so each command fails where it first needs what is missing. `tests/test_instance.py:15-31` pins this: no `HOME`, no configuration file, and a runner that fails on any call. Task 32 adds `open_instance`, which "reads which kind the file is, in D10's order" (line 200): resolve the worker user first, then read the configuration, then check isolation. Task 35 then routes `findings`, `respond` and `end` through "the instance" (line 246). `findings` and `report` need no worker user today (`plain_workspace`, `instance.py:34-44`). Without a statement, a junior could route them through `open_instance` and refuse or re-read the file. Say which commands use `open_instance`, and that one-person `findings` and `report` keep building the lazy `Instance`.

### [CONCERN] Key lines are never put in the redaction register

Task 22 says "The instance puts the lines of the key and the values of `model_env` there when it starts (Task 32)" (line 79). Design D5 requires the key to be replaced in every command's output (design line 204). Task 32 reads the `model_env` names (line 200) and gives the workspace the values (line 201), but never says to read the key's lines and register them. Add that step to Task 32, and a test that a key line printed by a recording runner is replaced.

### [CONCERN] A kill during the starts-file write leaves a temporary file that nothing removes

Task 33 writes a temporary file and renames it over `work-starts.json`. A run killed between the two leaves the temporary file in the state directory. No task removes it, and the task does not say whether the temporary name is fixed. Require a fixed name such as `work-starts.json.tmp`, which the next write overwrites, and say it is removed at startup if present. Test line 219 covers the kill, but not the leftover.

### [CONCERN] Task 30 leaves a merged branch on the scratch repository, which Task 42 forbids

Task 30 opens a pull request on `{name}` that adds the settings file and merges it (line 175). No step deletes its branch. Task 42's final criterion requires that the scratch repository have no open pull request or branch left from this slice (line 338), but Task 42's cleanup covers only steps 4 to 8 (line 335). Add to Task 30: after the merge, run `gh pr merge <number> -R {name} --delete-branch`.

### [NOTE] Task 22's register refusal has no defined outcome

"The register refuses a value shorter than a named minimum (8 characters)" does not say whether that raises at startup or skips the value. If it skips, a `model_env` value under eight characters is printed unredacted. Say that the instance refuses to start on such a value.

### [NOTE] Task 26 omits the message the walkthrough checks, and two rules have no test

Walkthrough step 2 (design line 437) expects the error to name `defaults.respond` and its allowed values, and Task 28 tests that step (line 153). Task 26 says only "naming every wrong key", so a junior may leave out the allowed values. Also, "`reviewers` is always required" (design line 143) has no Test Cases line and no test. The success criterion "accepts ... a file with real values" (design line 403) is covered only by the example file.

### [NOTE] Task 37's live call does not say what to send

The child reads one JSON `WorkerRequest` from stdin (`child.py:164`). `ProcessWorker` builds it with `profile`, `model` and `prompt` (`process_worker.py:36-38`). Task 37 says "a request of kind `list`" but does not give the fields, the profile, or the model. A junior can find these in the code, but the task should name them.

### [NOTE] Re-recording the fixtures can change the values existing tests assert

Task 23 (line 91) says to record the responses again "from the pull requests they came from ... nothing else changed". Its success criterion (line 95) names the recorded responses as changed on purpose. If a source pull request has since moved on, a live recording changes its counts and bodies, and the tests that assert them then fail with no design decision behind the change. Say to add `__typename` by hand to the existing recordings, and to re-record only where the source is closed and unchanged.

### [NOTE] Nothing says how a person recovers an unreadable starts file

D9 (design line 242) stops every job until a person deletes an unreadable `work-starts.json`. That is a deliberate cost decision, but deletion is the only way out, so an operator has to be told. The `docs/shared-instance.md` contents in Task 41 (line 321) do not mention it. Add the file's path, that deleting it is safe, and that deleting it resets the day's count.

### [NOTE] Task 20 does not define `AppCredentials`' constructor

`environment()` must drop the `model_env` names (line 57), and Task 21 tests that (line 67). Task 22 has `AppCredentials` put each token into the register (line 79). No constructor input is named: the token request function (Task 20 item 4), the `model_env` names, the register, or the clock. Name them.

### [NOTE] The owner-record skip needs more than the existing lookup gives

`find_round_record` returns `ignored_count = len(marked) - len(own)` (`find.py:21`). That counts every round record that is not the writer's, including a third person's. Task 34 names the owner's own-record test (line 233) but not the check. The skip has to test `participants.is_owner` on the ignored records, so that a third person's record is not taken for the owner's.

### [NOTE] Task 39 bundles a decision, a run and three hooks

Task 39 is rated 4/5. It covers the pure decision (`decide_list`), the run with its started comment, put-back, check and failure path (`run_list`), the closure of a crashed round, and hooks into the poll, `respond` and `attend_shared`. It is cohesive, so this is optional. If it is split, the decision and the run go in one task and the hooks in another.

### [NOTE] "Replies carry the app's name" is proven only by the walkthrough step that may stay blocked

Design line 401 is a success criterion. It is checked live only by walkthrough step 6 (design line 449), which Task 42 may leave `BLOCKED`. No test asserts it offline. Task 36 could assert the offline proxy: that every reply, edit and merge call in a shared pass carries the app's `GH_TOKEN`, using the environment checks of Tasks 7 and 21.

### [PASS] Task 25 names every direct read of `config.repositories`

The direct reads are `config/load.py:57`, `watch/watcher.py:93` and `:210`, `watch/watch_loop.py:64`, and `measure.py:129` and `:168`. Task 25 (line 116) names exactly those four files, and no other module reads the field.

### [PASS] The Squadron-import rule is already tested

`test_only_the_child_imports_squadron` already enforces design line 410, so no task has to add that check.

### [PASS] Task 40's "search matching more than it returns" describes existing behavior

The authored-pull-request read already raises when the search matches more pull requests than it reads (lines 58-63). Task 40's test (line 308) pins that behavior, so no new code is needed for it.

### Run Digest

- Response length: 19106 chars
- Response is newline-free: no
- Tool calls made: 41
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: xhigh
- Turns: 42
- Tokens — prompt / cached / cache write / completion / reasoning: 1948833 / 1736392 / 212411 / 153014 / not computed
- Duration: 609.8 s
- Cost: $0.52 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 18
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 18
- Finding-shaped matches — surviving validation: 18

## Resolution

Revised on 20261230, now Tasks 19 to 43. Task 35 is split in two, each with its tests. The untested behaviors, the commands that build an instance without reading the file, the key in the register, the fixed name of the temporary file, the branch on the scratch repository and the notes on Tasks 20, 22, 33, 34 and 39 are each in their task. The other notes need no change.
