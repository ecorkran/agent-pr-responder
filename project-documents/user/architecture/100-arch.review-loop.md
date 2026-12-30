---
docType: architecture
layer: project
project: review-agent
archIndex: 100
component: review-loop
relatedSlices: []
riskLevel: medium
dateCreated: 20261122
dateUpdated: 20261229
status: in_progress
---

# Architecture: Pull-Request Review Loop

This is the architecture for initiative 100 and, with one initiative, the project's high-level design. Source: `user/project-guides/000-concept.review-agent.md`. Revised 20261122 after the architecture review `user/reviews/100-review.arch.review-loop.md`; all nine concerns were accepted.

## Overview

review-agent is an unattended service, built and debugged through its command line (PM, 20261124). A watcher starts rounds without a person, and a rule ends the loop after two. A run by hand is the way the loop is built and debugged, not the way it is used. Given a pull request with review findings, a round works like this: a model examines every finding and fixes the real ones in a private copy of the branch, review-agent runs the project's checks and its own review, then review-agent itself pushes, answers every thread and requests re-review. A watcher later starts rounds without a person, and a rule ends the loop after two.

Two rules govern the design:

- **The model judges and edits files. review-agent's own code performs every write to the code host.** The model runs in a process that holds no credential for the host. This is the rule for rounds. A review the watcher starts is Squadron's own run, which holds a credential and posts (slice 109, D12).
- **The pull request is the record.** What round it is, what was done and how it ended is kept on the pull request, so it survives any machine and anyone can read it.

**A finding** is one unresolved review thread started by a reviewer the configuration allows, or started with Squadron's thread marker for that pull request by the operator's login (slice 108, D2) or by the login that posts the repository's reviews (slice 109, D7). A review's summary text and plain comments on the pull request are not findings.

**Two kinds of instance** (slice 110). An instance for one person acts as that person, on their pull requests. A shared instance acts as a GitHub App, on everyone's pull requests in the repositories it serves. This document says "the operator" for the one login of the first kind. In a shared instance that login is two: the **writer**, which is the app, and the **owner**, who opened the pull request. The round record, the pushes, the replies and the merge are the writer's. An answer to a thread, a Squadron mark and a trusted comment can be either's.

## Subsystems

1. **Command line.** The entry point for the watcher, and for building and debugging. Every action the loop takes is reachable as a command, so a round can be run by hand to see why it went wrong. Day to day the watcher runs the rounds, not a person at a terminal.
2. **Configuration.** One file per person, with a section per repository keyed by host, owner and name. A repository with no section is never touched, so the file is also the list of repositories the agent may act on. Each section names the reviewers whose threads count (the list may be empty where only Squadron reviews; slice 108, D6), the setup command, the checks, the own-review command, whether a re-review is requested and from whom, the round limit, the age after which a started round counts as crashed, whether the agent may merge, and the worker's provider profile and model. A required value that is missing is an error naming the key. A top-level `merge_method` applies to every section that does not set its own, and a section sets `"none"` to refuse it (PM, 20261202: the repositories a person controls all merge the same way). With a top-level value, adding a section also lets the agent merge there. **For a shared instance** (slice 110, D1 to D3) the file on the server holds only what protects the service and costs money: the repositories, the models on offer, the daily limit, the timeouts, the own-review command and the app. The rest is in a settings file in each repository, read from its default branch: the team's part, with the reviewers, the checks and whether and how the agent may merge, and each person's part, with `off`, `list` or `fix`, merging, a model and instructions. Reviewing and fixing are separate: a `review` table turns on starting Squadron reviews and says whose pull requests, who posts them and how many a day, and `fix = false` turns rounds off (slice 109, D1 and D2).
3. **Host port.** What the loop needs from a code host, behind one interface with one implementation, for GitHub. It calls `gh` directly and names the pull request's host on every call, so github.com and GitHub Enterprise take the same path. The one exception is getting a GitHub App's token, with the lookup of its installation, which goes over HTTPS directly (slice 110, D5).
   - Reads: the pull request, who the operator is signed in as, submitted reviews, every review thread in full (thread id, resolved or not, each comment and its author), check status, the round record, the head of a branch, and the branch's rules (whether a push already brings a Copilot review). For a shared instance also a repository's settings file, its open pull requests and its recent ones, by any author (slice 110). Whether an author is a bot is read with every author.
   - Writes: reply on a thread, resolve a thread, request a review, write the round record, merge.
4. **Workspace.** A review uses a throwaway clone of agent-pr-responder's clone at the base branch, made for that review and removed after it (slice 109, D6). The rest of this paragraph is about rounds. review-agent keeps its own clone of each configured repository in its state directory and refreshes it at the start of a run. A run works in a fresh worktree of that clone at the pull request's head and removes it at the end. The person's own working clone is never used. The setup command runs in the worktree before the checks. Commits are pushed to the pull request's branch and a push is never forced.
5. **Worker.** The only part that imports Squadron. The review pass runs its command line (slice 109). It runs as a separate child process with an environment review-agent builds: the model credentials the provider profile needs, and no credential for the host (no token variables, an empty `gh` configuration directory, no git credential helper, no SSH agent). Inside it, one module creates an agent from the configured profile through Squadron's provider layer, with file and shell tools in the worktree, sends the prompt and returns the final message. The final message must contain one JSON document giving exactly one verdict per finding, keyed by thread id: fixed, rejected, or needs a person, each with the reply to post. Only comments by allowed reviewers, by the operator and by the login that posts the repository's reviews (slice 109, D7) are given to the worker.
6. **Checks and own review.** Commands from the repository's configuration, run in the worktree before anything is committed. The own review runs only when the worker changed something, and its output goes back to the worker once. The checks must pass.
7. **Round record.** One marked comment on the pull request, owned by the operator, holding a machine-readable record and a short readable summary: the round number, its state (started, finished, handed to a person), the review it answered, the head before and after, the verdict per thread, and how the pull request ended. It is the source of truth for the round count, for which review was last handled, and for the project's measure. There is no other record of a round; a shared instance's daily count of starts is a counter only (slice 110, D9). In a shared instance a pull request in `list` mode has a list comment instead: the judged findings, for the person or their agent to act on (slice 110, D7). Review starts that failed, and the daily count, are kept in a local file (slice 109, D4).
8. **Watcher.** A process that polls for submitted reviews, by allowed reviewers, on the operator's open pull requests in the configured repositories, newer than the review named in the round record. A Squadron review posted under the operator's login (slice 108), or by the login that posts the repository's reviews (slice 109), also counts. It lists the operator's open pull requests once per host and keeps those in configured repositories (slice 103, D1). It runs rounds one at a time, at an interval set in the configuration. It starts no round on a pull request whose last round was handed to a person; a person's own `respond` that ends finished puts the pull request back in the loop (slice 103, D2). Before the rounds of each poll it starts at most one Squadron review, of a covered pull request whose head has none, which can be someone else's (slice 109). An instance for one person fixes only the operator's own. A shared instance goes through each repository's open pull requests and does what the owner's settings say, except that it leaves alone one the owner's own instance has written a record on, until that record is deleted (slice 110, D4).
9. **End rule.** Decides how a pull request leaves the loop: merged or marked ready, or handed to a person. What "passes" means is under Open, item 1, below.

## Authority

No model and no classifier decides what the agent may do.

- **The worker cannot write to the host,** because its process has no credential for it. Run as a plain command under one OS user, the worker's isolation is its environment: a keychain or key file the same user can read is still reachable. That is one person's own risk on their own sign-ins. The same holds for the configuration file: on a plain machine the worker can change it, by hand or with `review-agent config set`, and so change what the agent may do. In the container the worker runs as a second OS user that cannot read the sign-ins, and that is where the rule is enforced. A shared service must have that boundary, and a shared instance refuses to start without it. One exception stands until slice 111: in a shared instance the model credential is in the environment of the worker and of the own review, where code from a pull request can read it. It is acceptable only for one team whose members trust each other, with a spending limit on that credential (slice 110, D10). Setup and check commands do not get it.
- **Review text is untrusted input.** Only threads started by allowed reviewers are findings, and only the comments of allowed reviewers, the operator and the login that posts the repository's reviews reach the worker. One addition (slice 108): a thread the operator's own login started is a finding when its first comment starts with Squadron's thread marker for that pull request, because Squadron posts its reviews under the operator's login. A marker from any other login counts for nothing, since anyone who can comment can write one.
- **A check after every worker call** confirms the worker made no commit. A commit by the worker is a failure of the run.
- **A review runs with as little as it needs** (slice 109, D8 and D10). As an app it gets a one-hour token for one repository that can comment and cannot push or merge. In the container it runs as the worker's user, and a review posted under a person's own sign-in is refused there.
- **Configuration** fixes which repositories, which reviewers, which commands, the round limit and whether the agent may merge. In a shared instance a pull request cannot change it, because the repository's part is read from the default branch.

## Data Flow: One Round

1. Load the repository's configuration. No section: refuse.
2. Resolve the pull request and the operator, and read the round record. A started round older than the configured age is a crashed round: it is closed as handed to a person and the run ends. This comes before the refusals, so it is closed even when the pull request has since closed. In a shared instance a pull request whose owner has set `off` is not read, so a round that crashed there is closed only once the setting changes again (slice 110).
3. Refuse a closed pull request, one whose branch is in a fork (decided 20261124: forks are out until a real pull request needs them), and one whose branch the operator cannot push to. Refuse when a round is marked started, and when the limit is reached.
4. Read the findings, leaving out any thread the operator has answered: one with a reply, whose last comment is the operator's (slice 108, D3). With none: when the latest review by an allowed reviewer, or Squadron review by the operator (slice 108, D4) or the login that posts the repository's reviews (slice 109, D7), is not yet named in the record, write a round as finished with nothing to do; otherwise write nothing. Stop. Squadron's summary of the current head counts as such a review when it opened no thread, and when it is not a pass the round is written as handed to a person instead (slice 109, D5).
5. Refresh the clone, create the worktree at the head, run the setup command.
6. The worker judges every finding and fixes the real ones. Validate its answer. A malformed answer gets one retry.
7. When the worktree changed: run the own review and give its output to the worker once, then validate the new answer. The last valid answer is the one used.
8. Run the checks. A failure goes back to the worker once, then the checks run again.
9. Write the round record as started, with the head and the verdicts.
10. When the worktree changed: commit, push without force, confirm the branch's head on the host, and write the record again with the head after.
11. Reply on every thread. Resolve the threads that were fixed or rejected. Leave open the ones that need a person.
12. Request a review only when something was pushed, no verdict needs a person, and this is not the last round. For Copilot, unless the configuration says explicitly, only when the branch's rules show a push does not already bring a review.
13. Write the round record as finished, or as handed to a person when any verdict needs one.

**When a step fails:** from step 5 on, the round is written as handed to a person with the reason, keeping what was already posted and the head after any push, and the run ends. A run killed before it can write that leaves the started record, and a later run closes it (step 2). Before step 5, only a failure to read the findings is recorded, because it recurs on every run. A host or runner error there may pass on a second run and is raised without a record, since a hand-off would use up a round. The watcher therefore does not retry a failing review forever, and the measure counts every round that failed.

**A dry run** does steps 1 to 8 and prints what steps 9 to 13 would do. It writes nothing to the host.

## The End Rule

- A verdict of "needs a person" ends the loop for that pull request at the end of that round.
- The last round does not request another review. Neither does a round with a verdict that needs a person, or one that pushed nothing.
- The loop is over after the last round, and after any finished round that pushed nothing, since no review follows it (slice 104, D1). The pull request then waits for the host's checks. The watcher applies the rule on a later poll, and a person can apply it with a command.
- Passing leads to a merge or to marking the pull request ready, as the repository's configuration allows. Not passing is a hand-off with a short account in the round record.

## The Measure

The share of reviewed pull requests that reached a person, read from the round records on the host. A pull request that passed and was recorded as ready is a success of the loop and does not count as reaching a person, though a person presses the merge button (PM, 20261201; slice 104, D9). Every round ends in a record, including one that failed, and a review with nothing left to answer is recorded once, so the count is complete and does not depend on any machine's files. A pull request in `list` mode has no round. A person was meant to do the work there, so it is counted on its own line and not in the share. A shared instance measures the last 90 days, because a repository's whole history can be more than the host's search returns (slice 110, D11).

## Technology

- **Python 3.12 or later,** `uv`, `ruff`, strict `pyright`, `pytest`, Pydantic at every boundary: configuration, host responses, the round record, the worker's answer.
- **`gh` and `git`** for everything on the host and in the workspace, except getting a GitHub App's token (slice 110, D5), which uses `pyjwt`, `cryptography` and Python's `urllib`.
- **Squadron (`squadron-ai`),** pinned to a version, imported by the worker module only. Its provider layer is asynchronous; the worker process runs it to completion and exits.
- **Rounds run one at a time.** Nothing in review-agent is concurrent.
- **Files.** Configuration in `~/.config/agent-pr-responder/`. The clones in `~/.local/state/agent-pr-responder/` or under `$XDG_STATE_HOME`; they can be deleted and are made again.

## Identity and Deployment

- **An instance for one person** holds that person's sign-ins: `gh` for each host, the git identity, the model credentials. It handles that person's pull requests only, except that it can review other people's in a configured repository, as that person or as a GitHub App (slice 109). It covers one person on their own or a LAN machine, against github.com or GitHub Enterprise, under their own login. The two differ only in the host and the configuration.
- **A shared instance** serves everyone in its repositories from one machine, as a GitHub App (slice 110). Nobody signs in to it: GitHub says who opened a pull request, and people sign in there as they already do. An instance or a machine per person or per team was rejected (PM, 20261124 and 20261229). It serves one team until slice 111 gives each job its own container and runs several at once. Its model account belongs to the service and not to a person.
- **The round is the same in both.** What differs is where the settings come from, whose credential is used, and who the writer and the owner are.
- **A container image** runs the watcher, with the configuration and sign-ins supplied from outside the image and the worker run as a second user. Inside the container review-agent runs as root with a reduced set of capabilities and the host sign-ins are in root's home; the model sign-in is in the unprivileged user's home, or for a shared instance in the environment of the calls that need it; everything run in the worktree runs as an unprivileged user (slice 105, D1).
- The first slices run as a plain command under one person's sign-in.

## Integration Points

- **GitHub,** github.com and GitHub Enterprise, through `gh`.
- **Squadron,** for the model providers, as one possible own-review command, and as the reviewer the watcher starts (slice 109).
- **Amoeba's room,** later, as one more place a hand-off can be said. No seam is built for it now.

## Risks

- **GitHub Enterprise Server.** `gh` cannot request a Copilot review there. Where Copilot reviews new pushes automatically, no request is needed. Otherwise re-review on Server needs another route, not yet found. Nothing here has been run against GitHub Enterprise.
- **Squadron's provider interface is internal.** Mitigated by the version pin and by one importing module.
- **The worker before slice 105** can still reach credentials stored for the same OS user. Stated above; closed by the second user in the container.
- **A run by hand while the watcher runs.** The started record stops the second run when it is read in time. Two runs that both read before either writes are not excluded; when there is a commit, the unforced push stops one of them.

## Open

**Only the PM can supply:**

1. What "passes" means after the last round, and whether the agent merges or only marks the pull request ready.
   - **Answered (PM, 20261130; built in slice 104, D2 and D3).** It passes when nobody pushed after the last round, it is not a draft, every thread a round answered is resolved, the host's checks are green (a head with no check state does not pass) and the merge state is clean. Unresolved threads from a later review do not block it. A passing pull request is merged where `merge_method` is set, and otherwise recorded as ready. Anything else is handed to a person.
2. Which GitHub Enterprise: Server or Cloud.
   - **Answered (PM, 20261124): Cloud,** including `ghe.com` hosts. The Server risk below does not apply. Not yet checked on a `ghe.com` host: whether `gh` can request a Copilot review, and whether Copilot reviews a new push by itself.
