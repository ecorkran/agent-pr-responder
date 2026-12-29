---
docType: concept
layer: project
phase: 0
phaseName: concept
project: review-agent
audience: [human, ai]
description: Concept for review-agent. It takes the person out of the loop between an AI reviewer and an AI coder on a pull request. It reads the review, fixes what is real, answers the rest and asks for re-review, for at most two rounds.
dependsOn: []
dateCreated: 20261122
dateUpdated: 20261207
status: in_progress
---

# review-agent

## Overview

review-agent takes the person out of the loop between an AI reviewer and an AI coder on a pull request: it reads the review, fixes what is real, answers the rest and asks for re-review, for at most two rounds.

The project was first called agent-kit. The PM renamed it on 20261122: it is one tool with one job, not a kit, and nothing called agent-kit exists unless a second agent later shows real shared parts. This concept replaces one scrapped on 20261122, kept at `user/archive/000-concept.agent-kit.md`. On 20261207 the PM renamed the repository, the package, the command and its configuration and state directories to `agent-review`, so that agents sort together by noun; documents written before that date say `review-agent`, and the Context Forge project keeps that name. On 20261229 the PM renamed the same things again, to `agent-pr-responder`, because the agent answers reviews and does not write them; documents written between those dates say `agent-review`. The User-Provided Concept below is the PM's own words from 20261122, with some references left out at his request.

## User-Provided Concept

we need this review thing.  it needs to:
* know when PRs land, and/or ideally when copilot autoreviews land
* examine findings, fix real ones, probably run its own (sq) review before commit
* request re-review (potentially)
* we were doing a limit of 2, because AI agents always find issues if asked to find issues.  after 2 ideally it either gets merged (if it passes) or could get sent to human, though I have a feeling that sends 85% of them to human.

ideally that should work:
* for me here, fom github (so I could use it if I want)
* from GHE
* it is going to need user-awareness, run as correct person, etc
* container is beneficial either way

I also really want the amoeba "room" and may be confusing which is part of this and which is part of that.

the limit of 2 was from copilot also.

we are using AI to write code.  it gets a copilot autoreview on PR.  that usually finds issues.  ideally the code has been pre-reviewed (sq, whatever someone uses, etc).

what happens next is the problem, and note that it's a perfectly normal process or close to one, from 2024(5, 6?) and any year before:
* human gets the changes requested thing
* human maybe looks at it (used to be always), might reject some issues
* human has AI look at it and fix the issues, likely to reject some issuesnow
* AI fixes the rest
* original person looks at the re-review of that
* process could continue but we short circuit it right about here

this process is nonsense now.  it's a bunch of "meat proxying" between AIs.  we should remove human from the loop when not needed, which is much of the time.  amoeba is an attempt at that from a diferent angle.  this is a concrete task loop to automate a particular thing.  potentially it can be built in simple concept first

## Refined Concept

### Problem & Motivation

AI writes the code. An AI reviewer (Copilot's automatic review) reviews the pull request and usually finds issues. A person then receives "changes requested", has an AI look at the findings, rejects some, has the AI fix the rest, and looks at the re-review. The person is carrying messages between two AIs. Most of the time no human judgment is used.

**The measure of the project is the share of reviewed pull requests that reach a person.** It is recorded from the first run. The PM expects a naive two-round rule to send about 85% to a person; the work is bringing that number down.

### Target Users

- **The PM,** on his own repos on github.com, running it on his own machine or one on his LAN, under his own login. It must be useful this way.
- **One person on GitHub Enterprise,** running it under their own login. This is the same thing as the line above on a different host.
- **People on a team that uses GitHub Enterprise.** The tool runs on a shared VM. Each person's pull requests are handled under that person's own login. One instance per person on that VM is not the design (PM, 20261124).

### Solution Approach

The loop, for one pull request:

1. **Notice.** A review lands on a pull request the agent is responsible for. Copilot's automatic review is the first case. Findings from any reviewer are handled the same way.
2. **Examine every finding** and decide whether it is real, with a reason.
3. **Fix the real ones** on the pull request's branch. Before committing, run its own review (Squadron's, or whatever the person uses) and the project's checks.
4. **Push, answer every thread** with what changed or why the finding does not hold, and request re-review.
5. **Stop after two rounds.** An AI reviewer asked to find issues always finds some. After the second round the pull request is merged if it passes, and otherwise goes to a person with a short account of what is left.

A person is needed for a finding that is a real design question, or one the agent could not fix. A finding the agent judged to be noise, and answered, does not send the pull request to a person.

**Simple first.** Each step is used on real pull requests before the next is built. The commands run by hand in steps 1 and 2 are the build and debugging path. The product is the watcher, which runs unattended (PM, 20261124).

1. One command, run by hand on one pull request, that does steps 2 to 4 for one round. The round count is kept on the pull request itself.
2. It notices reviews by itself.
3. The two-round rule, with merge or hand-off to a person.
4. It runs as the right person when it serves more than one, and in a container.

**Where it runs.** github.com and GitHub Enterprise. It runs unattended. One person can run it for themselves on their own or a LAN machine. For a team it runs on a shared VM.

**What is not this project:**

- **The Amoeba room.** That is Amoeba. The two meet at one point: where "this needs a person" is said. At first that is a comment on the pull request and GitHub's own notification. Later it can be the room.
- **A general kit for long-running agents.** That was the scrapped concept. If a second agent later shows parts worth sharing, they are taken out of this loop then.

### Initial Technical Direction

- **Python 3.12 or later,** with the guide's Python rules (`uv`, `ruff`, strict `pyright`, `pytest`).
- **Squadron is used as a library** (decided by the PM on 20261122). The scrapped concept said the kit never depends on Squadron; that no longer holds. After the architecture review, Squadron is used for the model providers and as a possible own-review command only. The GitHub access is plain `gh`: Squadron's part there was three small calls, and its thread listing cannot be used to answer a thread.
- **Squadron already has part of this** (read from its source on 20261122). It resolves a pull request from a number, URL or branch, on whichever host `gh` is signed in to. It knows who it is signed in as on a host, lists a pull request's unresolved review threads, posts and updates comments, and runs its own review of a pull request. Its thread listing returns only each thread's first comment and no thread id, so it cannot be used to answer a thread. It does not reply on a thread, resolve one, request re-review, push, or notice a review landing; this project makes those calls itself. By its own rule Squadron does not push. Its GitHub Enterprise path was not tested here.
- **Requesting a Copilot review.** `gh pr edit --add-reviewer @copilot` does it on github.com. `gh` 2.102.0 says this is not supported on GitHub Enterprise Server.
- **The model that judges and fixes is the person's choice.** No vendor's safety classifier decides anything. What the agent may do is stated in its configuration.
- **Public, MIT, named `review-agent`:** the project, the package and the command. The name was free on PyPI on 20261122. The repo folder is still `agent-kit`; renaming it is the PM's to do.

### Development Approach

The AI project guide governs. Tests are written with the code. Each step in "Simple first" is proven on real pull requests, and the share reaching a person is recorded from the first one.

### Open

**Only the PM can supply:**

1. **What "passes" means after round two,** and whether the agent merges or only marks the pull request ready.
2. **Which GitHub Enterprise:** answered on 20261124. Cloud, including `ghe.com` hosts.
