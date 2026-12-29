---
docType: review
layer: project
reviewType: arch
slice: review-loop
targetKind: arch
rulesSource: project
conventionsSource: none
projectRules: []
project: agent-kit
verdict: CONCERNS
verdictSource: stated
sourceDocument: project-documents/user/architecture/100-arch.review-loop.md
aiModel: claude-fable-5-2
aiProfile: sdk
status: complete
dateCreated: 20261122
dateUpdated: 20261122
reviewedSha: 2d3bc63a58b6cca887a7688e5ff24cc5d087fd58
reviewedBlob: 0cd0ede28ec3cb722cb40502c948aab1f17cc3b6
reviewedBlobCurrent: true
toolsGiven: [read_file, list_files, grep]
toolCallsMade: 6
injected:
  - key: input
    path: "project-documents/user/architecture/100-arch.review-loop.md"
    chars: 7815
    sha256: cb691a00a25020b24a974c1815e059b4c3745bf877d334f1062c3a20ad110880
    whole: true
filesRead:
  - "project-documents/user/project-guides/000-concept.agent-kit.md"
  - "project-documents/user/project-guides/001-initiative-plan.agent-kit.md"
  - "project-documents/user/architecture/100-slices.review-loop.md"
searches:
  - "list_files project-documents/user/**/*.md in ."
  - "list_files * in ."
  - "list_files {CLAUDE.md,AGENTS.md,pyproject.toml,.claude/**,src/**} in ."
sectionsInDocument: 9
sectionsCovered: 9
effort: medium
turns: 7
promptTokens: 47748
cachedTokens: 30489
cacheWriteTokens: 17253
completionTokens: 10281
durationSeconds: 118.5
costUsd: 0.693868
costBasis: provider
squadronVersion: 0.24.37
findings:
  - id: F001
    severity: concern
    category: abstraction
    summary: "The \"model never writes to the host\" split is stated but not enforced"
    location: "project-documents/user/architecture/100-arch.review-loop.md:41-49"
  - id: F002
    severity: concern
    category: completeness
    summary: "Steps 8–11 are not restartable, and the round count is written last"
    location: "project-documents/user/architecture/100-arch.review-loop.md:60-63"
  - id: F003
    severity: concern
    category: completeness
    summary: "Every abort path ends in \"stop\", with no outcome defined for the unattended case"
    location: "project-documents/user/architecture/100-arch.review-loop.md:59"
  - id: F004
    severity: concern
    category: consistency
    summary: "The second worker pass is outside the verification in step 6"
    location: "project-documents/user/architecture/100-arch.review-loop.md:57-59"
  - id: F005
    severity: concern
    category: completeness
    summary: "The end rule has no place in the data flow and no trigger"
    location: "project-documents/user/architecture/100-arch.review-loop.md:39"
  - id: F006
    severity: concern
    category: completeness
    summary: "Configuration is per person, but checks are per repository, and the watcher has no repository scope"
    location: "project-documents/user/architecture/100-arch.review-loop.md:72"
  - id: F007
    severity: concern
    category: consistency
    summary: "The project's measure is kept where the document says state does not survive"
    location: "project-documents/user/architecture/100-arch.review-loop.md:35-37"
  - id: F008
    severity: concern
    category: dependencies
    summary: "Squadron is reached through more than the two modules claimed, for calls that are trivial"
    location: "project-documents/user/architecture/100-arch.review-loop.md:70"
  - id: F009
    severity: concern
    category: completeness
    summary: "The watcher's notion of a \"new\" review has no stored state"
    location: "project-documents/user/architecture/100-arch.review-loop.md:38"
  - id: F010
    severity: note
    category: consistency
    summary: "\"Finding\" and \"thread\" are used interchangeably"
    location: "project-documents/user/architecture/100-arch.review-loop.md:33"
  - id: F011
    severity: note
    category: technology
    summary: "Concurrency model and the worker's answer mechanism are unstated"
    location: "project-documents/user/architecture/100-arch.review-loop.md:33"
  - id: F012
    severity: pass
    category: antipattern
    summary: "Scope matches the plan; nothing assigned is dropped"
    location: "project-documents/user/architecture/100-arch.review-loop.md"
---

# Review: arch — initiative 100

**Verdict:** CONCERNS
**Model:** claude-fable-5-2

## Findings

### [CONCERN] The "model never writes to the host" split is stated but not enforced

Line 22 says the model "never pushes, comments, resolves or merges", and line 43 says authority is "fixed in three places". None of the three places actually prevents a host write by the worker.

- **Code (line 45):** the worker is "told to edit files and nothing else". That is a prompt, not a control. The worker has a shell (line 33) in a process that holds the operator's `gh` sign-ins and git credentials (line 76).
- **Post-check (line 46):** it detects only a local commit or a moved PR branch. It does not detect `gh pr merge`, `gh pr comment`, a thread resolve through `gh api`, a push to another branch or repo, or a read of the token.
- **Container (lines 49, 91):** the container holds the same sign-ins (line 77), so it bounds nothing about host writes. Slices 100–102 run with no container at all (line 78).

The worker's input is review-comment text, which is untrusted. On a public github.com repo anyone can add a comment to a review thread, and "every comment and its author" (line 28) goes to the worker. Nothing restricts which authors' findings are acted on.

The fix belongs in the architecture: run the worker without host credentials. That means no `GH_TOKEN`, an empty `GH_CONFIG_DIR`, and no git credential helper or SSH agent in the worker's environment. The Worker section must state whether Squadron's provider layer lets agent-kit control the agent's environment; if it does not, the split cannot be claimed. Add a configured allowlist of reviewer authors whose threads are processed.

### [CONCERN] Steps 8–11 are not restartable, and the round count is written last

The marked comment is "the source of truth for the round count" (line 36) but is updated at step 11, after the push, replies, resolves and review request. The document covers failures before the push ("nothing written", lines 46, 59) and says nothing about failures after it.

- **Crash after the push:** a failure during step 9 or 10 leaves a pushed commit, some threads answered, and no round counted. The push triggers a re-review, the watcher starts another round, and the limit of two is exceeded.
- **Re-run after a partial step 9:** threads already answered but not resolved get a duplicate reply.
- **"Needs a person" threads:** step 9 leaves them open and step 3 reads "every unresolved review thread". Round two re-judges and re-answers them, with model spend and a duplicate reply on each.
- **Push race:** the "branch has not moved" check is at step 6, and the push is at step 8 after a review, a second worker pass and the checks. A rejected non-forced push has no stated outcome.
- **Single-round guarantee:** "one round runs per pull request at a time" (line 38) holds only inside one watcher process. A manual `respond` on a laptop while the container watcher runs is not excluded. When there is a commit the non-forced push acts as a lock; when all findings are rejected there is no commit and both runs reply.

Needed: write the round to the marked comment before or with the push, including the head SHA and the thread ids handled. Skip threads whose last comment is the operator's reply from a recorded round. Define the outcome of a rejected push.

### [CONCERN] Every abort path ends in "stop", with no outcome defined for the unattended case

Four conditions stop a run with nothing written: a malformed worker answer (line 33), a worker commit or moved branch (line 46), and a check failure (line 59). For a hand-run command that is fine. Under the watcher (line 38) the pull request has no round recorded, no comment and no hand-off. Either the watcher retries the same review on every poll, with unbounded model spend, or the pull request stalls silently. The document does not say which.

These stops are also invisible to the measure. The run record holds "whether the pull request reached a person and why" (line 37), and a stopped run is neither outcome, though a person will have to pick it up.

The check-failure rule works against the project's goal. The own review's output goes back to the worker once (line 34), but a check failure, which is objective and usually a lint or type error from the fix, gets no second pass and goes to a person.

Needed: one worker retry on check failure and on a malformed answer; a bounded retry count per review in the watcher; then a hand-off that is written to the marked comment and counted as "reached a person".

### [CONCERN] The second worker pass is outside the verification in step 6

Step 6 verifies the answer and the no-commit condition. Step 7 then calls the worker again with the review output. Line 46 describes "a check after the worker returns" as if there were one return. As written, the second pass can commit, push or revert a fix with no check after it. The verdicts and replies verified in step 6 may no longer describe the change that step 8 commits and step 9 posts. The document does not say whether the second pass returns a new answer or which answer is authoritative.

Two cases are also unspecified: all findings rejected, where there is no diff for the own review to review and nothing to commit at step 8; and a "fixed" verdict with an empty diff.

Needed: run the post-worker check after every worker call, and state that the last answer is the one posted. Skip the review and the commit when the diff is empty.

### [CONCERN] The end rule has no place in the data flow and no trigger

Subsystem 8 says the pull request is merged, marked ready or handed off "after the configured number of rounds". The only limit handling in the data flow is step 2, "Refuse if the limit is reached". Refusing is not the end rule. What "passes" means is correctly left to the PM (line 98). These are not the PM's, and are missing:

- **When the rule runs:** after the last round's push the host's checks and any requested re-review are still pending. Something must wait for them. Is it the watcher, on the next review or check-status event?
- **Whether the last round requests a re-review (step 10):** if it does, its findings are never handled, and "passes" has to be defined over a review nobody answers.
- **Whether a "needs a person" verdict in round one ends the loop** or lets round two proceed.
- **How a run by hand reaches the rule:** line 26 says every action is reachable as a command.

Slice 104 depends on this section and has only one sentence to work from.

### [CONCERN] Configuration is per person, but checks are per repository, and the watcher has no repository scope

Checks are "commands named in configuration" (line 34) and configuration lives in `~/.config/agent-kit/` (line 72). The watcher acts on "the operator's open pull requests" on each host (line 38), which means every repository the person has a pull request in. A single checks command cannot serve a Python repo and a TypeScript repo. With "a required value that is missing is an error", an unconfigured repo errors on every poll. There is no allowlist of repositories the agent may act on, so unattended pushes and thread resolution reach repos the person never opted in.

The workspace has related gaps:

- **Local repository:** a worktree (line 32) needs one. The document does not say whether the command must run inside a clone, or where the watcher in a container gets and refreshes clones.
- **Dependencies:** a fresh worktree has no installed dependencies, so checks other than `uv run` ones need a setup step.
- **Shared `.git`:** a worktree shares its `.git` with its source clone, so the worker's shell can reach the person's other branches, hooks and config.

Needed: per-repository configuration keyed by host/owner/repo and doubling as the allowlist; a setup command; a clone cache owned by agent-kit rather than a worktree off the person's working clone.

### [CONCERN] The project's measure is kept where the document says state does not survive

Line 36 puts the round count on the pull request because machine state does not survive "a different machine or container". Line 37 then puts the measure, which the concept calls the measure of the project, in the machine's state directory. The container (line 77) declares no volume for it, and runs split between a laptop and a container produce two partial files.

The record's shape also does not match the measure. The measure is a share of reviewed pull requests; the record is a line per run. A pull request whose review has no unresolved threads exits at step 3 before any record is written, so it is missing from the denominator. Aborted runs are missing as well.

Needed: put the outcome in the marked comment, which already exists per pull request, and derive the report from the host. Otherwise declare the state directory a required mounted volume and write a record at every exit, including step 3.

### [CONCERN] Squadron is reached through more than the two modules claimed, for calls that are trivial

Line 70 limits Squadron to "two modules only: the host port and the worker", and line 90 relies on that limit to mitigate the risk. Line 32 has the Workspace using "Squadron's worktree support", which is a third module unless the workspace sits inside one of the two. The document does not say.

What the host port takes from Squadron (line 31) is pull-request resolution, identity and marked comments. Each is one `gh` call. The port already makes its own `gh` calls for threads, replies, resolves, review requests and merge. Splitting one port across two backends buys three small calls at the price of a pinned internal interface. The concept also records Squadron's GitHub Enterprise path as untested, and line 31 asserts "every call names the pull request's host" without saying the Squadron calls accept a host. The worktree is likewise one `git worktree add`.

Cut: use Squadron only in the worker, where the provider layer has real value. Do the host port and workspace with `gh` and `git` directly. Then the claim on line 70 becomes one module and is true.

### [CONCERN] The watcher's notion of a "new" review has no stored state

The watcher "polls each configured host for new reviews". The only durable state defined is the round count in the marked comment and a run log. Neither says which review was last handled. After a restart or a container replacement the watcher cannot tell a handled review from a new one.

The filter is also unspecified. It should say whether the operator's own review activity is excluded and whether a review with no threads counts. It should also say whether a round starts while the reviewer is still posting comments; Copilot's review arrives as one submitted review, a person's may not.

Needed: record the last handled review id and head SHA in the marked comment, and trigger on submitted reviews newer than it.

### [NOTE] "Finding" and "thread" are used interchangeably

The worker returns one verdict "for every finding" (line 33); step 9 replies "on every thread". The host port reads only review threads (line 28), so findings in a review's summary body or in a plain pull-request comment are never seen. Say that a finding is one unresolved thread, key the worker's answer by thread id, and state that review bodies are out of scope or bring them in.

### [NOTE] Concurrency model and the worker's answer mechanism are unstated

"One round runs per pull request at a time" (line 38) implies rounds on different pull requests run concurrently. The document does not say whether the watcher is asyncio, threaded or sequential, or whether Squadron's provider layer is async against a synchronous command line and blocking `gh`/`git` subprocesses. Sequential rounds would be enough for one person and would remove the question.

The worker section does not say how a tool-using agent yields an answer that Pydantic can validate (line 69). Options are a final message parsed as JSON, a file written in the workspace, or the provider's structured output. I did not read Squadron's source, so the async point is a question rather than a known mismatch.

### [PASS] Scope matches the plan; nothing assigned is dropped

The eight subsystems map onto the concept's four steps and the slice plan's 100–105. One instance per person answers "run as the correct person" without a multi-tenant mechanism. The Amoeba room is deferred with no seam built for it, which is right. The host port has one implementation and serves as the test seam. Apart from the Squadron split above, nothing is overweight.

### Run Digest

- Response length: 14875 chars
- Response is newline-free: no
- Tool calls made: 6
- Tool calls failed: 0
- Stop reason: end_turn
- Output budget: backend default
- System prompt: preset+append
- Settings sources: none
- Reasoning characters: 0
- Effort: medium
- Turns: 7
- Tokens — prompt / cached / cache write / completion / reasoning: 47748 / 30489 / 17253 / 10281 / not computed
- Duration: 118.5 s
- Cost: $0.69 (provider)
- `## Summary` located: yes
- `## Findings` located: yes
- Finding-shaped matches — whole response: 12
- Finding-shaped matches — inside fences: 0
- Finding-shaped matches — in findings section: 12
- Finding-shaped matches — surviving validation: 12
