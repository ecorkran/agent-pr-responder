---
docType: concept
layer: project
phase: 0
phaseName: concept
project: agent-kit
audience: [human, ai]
description: Concept for agent-kit, a small public Python package that turns one definition file into a long-running agent. The agent wakes when there is work, runs bounded under one named person's own logins, remembers what it learned and sleeps.
dependsOn: []
dateCreated: 20261122
dateUpdated: 20261122
status: deprecated
---

# agent-kit (scrapped concept)

**Scrapped by the PM on 20261122.** It described a scheduler, inbox and memory wrapped around a vendor's coding tool, which is not what the PM wants. The current concept is `user/project-guides/000-concept.agent-kit.md`. Kept for reference only.

## Overview

agent-kit is a small public package that turns one definition file into a long-running agent: it wakes when there is work, does a bounded piece of it with real tools under one person's own logins, remembers what it learned, and sleeps.

The User-Provided Concept below is the hand-off document written in the Amoeba project (created 20261120, updated 20261122), copied here on 20261122 at the PM's direction. The hand-off is kept in this repo at `user/notes/007-agent-kit-concept.amoeba.md`, with the same trim. Its text is unchanged apart from a small trim the PM asked for on 20261122. Its frontmatter is left out, and its headings sit two levels lower so that they nest under the section.

## User-Provided Concept

### Agent kit: hand-off concept

"Agent kit" is a working name. The PM names the project.

#### How to use this document

This is the input for a new project's concept stage, written to be handed to a session working in that project's own, empty repo. It stands alone: every fact the concept needs is here. The notes it was drawn from (`006` and `008` in the Amoeba repo) are background and are not required.

The PM's interest is the system, not the code: how AI is used to put this together so that it is easy to reuse, easy for other people to adopt, and easy for their AI agents to adopt. Treat that as the measure of the project, ahead of any single feature.

#### What it is

A small package that turns a definition file into a long-running agent. The agent wakes when there is work, does a bounded piece of it with real tools, remembers what it learned, and sleeps. Writing a new agent means writing one file and running one command.

The kit knows nothing about Amoeba, Squadron or Context Forge.

#### The pattern

The kit implements Anthropic's article "Building always-on agents" (https://claude.com/resources/articles/building-always-on-agents; read it before designing). The article has five parts: an event inbox, timers, memory, permissions, and an outbox. A long-running agent built this way needs:

1. **Triggers.** Something wakes it: a message, a timer, an outside event.
2. **A durable inbox.** Work survives the agent not running. Dedup ids and read cursors mean nothing is processed twice or lost.
3. **A bounded worker.** Each wake is one process with a time cap and a cost cap, and at most one runs per agent.
4. **Rules.** It reads how to behave from the repo's own rules files, not from a copy.
5. **Memory and curation.** It keeps what it learned across wakes. A scheduled pass replaces stale entries, so old memory does not steer new work wrong.
6. **Credentials.** It loads its own person's logins. Nothing leaks from whoever triggered it.
7. **Observability.** Logs per run, a status view, and a record of each run's outcome.
8. **An exit for every state.** Every run, limit and stored record ends on its own.

#### Why now

The PM needs long-running agents in use, and needs them now. Today there is no substrate to run one on, so the substrate is the project. Which agent runs on it first is decided when it exists.

The kit is built generically. The specifics of any one environment, including how AI access works there, are a separate matter and are not designed into it. Two facts about where it runs are known:

- **It runs in a Docker container and is reachable over the network** (decided 20261122). That lets the PM run it on his LAN now and is the same shape that works on a Linux VM.
- The PM uses it himself, with whichever provider he chooses.

#### Build order (decided 20261120, revised 20261122)

The kit is its own project. It does not wait for Amoeba to build an agent core and extract it.

1. **The substrate comes first.** The first build is done when a definition file becomes an agent that wakes, runs bounded, remembers and sleeps, unattended, on the PM's machine and in a Linux container. Nothing in it needs Amoeba.
2. **The PM names the first agent when the substrate runs.** It is probably review, otherwise issue triage. No design decision waits on this choice.
3. **Amoeba's persistent agent comes after that.** Amoeba's concept calls it the stand-in. On 20261122 the PM described it as the agent that lives in Amoeba's shared room and can see what is going on across projects; standing in for him is one of its functions. Putting it on the kit is what shows which parts are general. Expect rework in the kit when it lands.
4. **Amoeba does not build these parts itself.** Timers, memory curation, outgoing messages, runtime adapters and the cost cap are built in the kit and nowhere else.

The kit is not designed in the abstract: every part is proven by a real agent running on it, and a part that no agent listed below needs is not built.

#### What the PM requires

1. **It acts as the right person.** Each agent runs under one named person's own logins: their model account, their GitHub, their mail. That includes SSO where an organization requires it. No shared account and no shared quota.
2. **It never decides as its person.** An agent uses its person's logins; it does not speak for them. An action is either inside the authority its definition states, or it goes to the person through the approval path. It never composes an instruction or a decision in the person's name.
3. **It is not tied to one provider, and it knows which ones are usable.** The definition names the provider and the model. The desired state is what Squadron's provider layer does today (see "Squadron's provider layer" below): Anthropic by account login, Codex by OpenAI login, anything (Anthropic and OpenAI included) through OpenRouter, and a local model behind a compatible interface. At any moment the kit can say which of these are active. The first build may support one, Anthropic by account login, as long as the others are added without changing the kit's own code.
4. **It does things.** An agent labels and closes issues, pushes fixes, replies on review threads, filters and moves mail. It never hands a person instructions to paste.
5. **A new agent is quick.** One definition file, one command. No hand-written wrapper script per agent.
6. **It is easy to adopt, for people and for their AI agents.** A person installs it with one command. An AI agent given only the kit's published documentation can write a correct definition, install the agent and confirm it ran, with nobody explaining anything. This is tested: a fresh agent session with only the docs creates and runs a new agent.
7. **It runs in a container and is reachable over the network.** One image starts the whole kit. Its commands work against a kit on another machine, so the PM can list agents, read a run's log, cancel a run and answer an approval from anywhere on the network. Access is controlled; nothing is open by default.
8. **One install per machine.** Every command, hook and background process runs from the installed package. Nothing ever points at a source checkout or a virtualenv.
9. **Every run is bounded** by a time cap and a cost cap, and one run at a time per agent.
10. **Every state ends on its own:** completion, expiry or an explicit cancel.
11. **An agent can tell how well it is doing.** When an action can later be shown right or wrong (a finding it dismissed, a fix it pushed), the kit records the outcome when it arrives (a person overturned it, the checks failed, the pull request merged) and reports the rate per agent. The PM's words for reviews apply to every agent: it needs to know how good it is, and how to make itself better.
12. **Memory stays bounded.** Curation merges and replaces. Memory and instructions never grow by appending a rule after each incident; the definition sets a size limit and the curation pass keeps to it.

#### What already exists (checked 20261120)

Nothing found is worth adopting. Check again before designing; these move quickly.

- **OpenClaw** has hooks, a scheduler, and memory with a curation pass, but it is its own agent runtime. It does not start vendor tools under each person's login.
- **agentcron** has the right shape (one file per job, runs `claude` or `codex`, timeout, run ledger) but was three weeks old with no users, and has no event inbox, no curation and no outbox.
- **Workflow engines** (Temporal, DBOS) supply only plumbing and need a server or Postgres.
- **Claude Code scheduled cloud agents** run as the creator's claude.ai account, in the cloud, on Claude only, and stop at a permission prompt that waits for a person.
- **Claude Managed Agents** supply sessions, budgets, memory stores and a curation call, but credentials are scoped to a workspace, not a person, and it is Claude only.

What the runtimes supply, so the kit does not build it:

| Need | Claude Code headless | Codex headless | Kit's part |
|---|---|---|---|
| Agent loop and tools | yes | yes | none |
| Turn cap | flag | none found | pass it, or count turns from the output |
| Cost cap | budget flag (an estimate) | none | sum usage from the run's output and stop the run |
| Wall-clock cap | none | none | always the kit's: kill the process group |
| Resume a saved session | yes | yes | record the session id per item |
| Pause for a person and resume | a hook can defer a tool call; the run ends saved | not confirmed | store the pending item; resume when the answer arrives |
| Safety review of risky actions | auto mode | sandbox and approval modes | pick the mode in the definition |
| Run as a person, unattended | a token minted once by that person's login, or an API key; one config directory per person | login, API key, or a per-member access token on Enterprise | start the runtime in that person's environment |
| Memory curation | none locally | none | the kit's |

##### Squadron's provider layer (checked 20261122, Squadron commit fc009694)

The PM's other tool, Squadron, already has the provider code this kit needs, and it gives full agents with tools, not bare models.

- **Three provider types behind one interface** (`AgentProvider` creates an `Agent`; an agent takes a message and yields messages). `sdk` is the Claude Agent SDK, signed in by account login, with its own file and shell tools. `openai-oauth` is Codex by OpenAI login, with its own sandbox. `openai` is any OpenAI-compatible chat endpoint, and for that one Squadron runs the tool loop itself with its own file and shell tools, confined to a directory.
- **Profiles** name an endpoint and how to sign in: `openai`, `openrouter`, `local` (a compatible server on the machine), `gemini`, `sdk`, `openai-oauth`. A user file adds more.
- **It knows what is usable.** Each profile has a sign-in strategy that reports whether its credentials are valid, where they came from, and what to do if they are missing. `sq auth status` lists every profile this way; `sq auth login` and `logout` exist for the account logins.
- **Every call reports usage and cost**, which is what a cost cap sums.
- **Size and coupling:** about 3,900 lines in `src/squadron/providers`, plus about 2,500 in `src/squadron/tools` for the compatible-endpoint tool loop. It imports a small part of the rest of Squadron: the message and agent-config models, usage records, logging and config lookup.

Other runtimes (opencode, Goose) fit the same adapter shape. Gemini's tool is not a base to build on: its docs say it was replaced for some account types in June 2026.

#### What the kit builds

- **One store** (SQLite, in the state directory) with tables for events, timers, runs, outgoing messages and outcomes.
- **Intake.** Two ways in, both writing events with a dedup id: a small HTTP handler for webhooks, and polling sources run on a timer. Polling through the person's own tools needs no inbound network, which is what a locked-down machine usually allows.
- **One process that stays up.** Each pass turns due timers into events and starts a run for any agent with pending events. One run per agent at a time; events that arrive mid-run wait for the next.
- **A runner over the provider layer.** Each run is one child process that hosts one provider agent in the agent's working directory, with the caps from the definition. The runner enforces time and cost itself (cost from the usage each call reports), records the outcome and the session id, and kills the whole process group at the limit. The first build supports Anthropic by account login.
- **A provider status view.** Which providers are signed in and usable right now, and what to do about one that is not.
- **A network door.** The staying-up process serves its commands and its webhook intake over HTTP, behind access control, so the command line is a client that can point at another machine.
- **A container image** that starts the staying-up process, with the state directory and each person's sign-in kept outside the image.
- **Timers.** Follow-ups an agent sets for itself and schedules from the definition. Each has an expiry.
- **Memory.** A folder per agent: instructions, an index, notes, progress per ongoing item, and what has already been reported. The index and instructions load every run. A scheduled curation pass merges repeats, replaces stale entries and keeps to the size limit.
- **Outcomes.** A record per judged action, closed when later evidence says whether it held, and a per-agent rate in the status view.
- **Outgoing messages.** What the agent tells its person, written to the store and delivered by a dispatcher, so a failed send is retried and nothing is sent twice. It starts quiet.
- **Waiting on a person.** An action the definition marks as needing approval ends the run with the session saved. The answer comes back as an event and the run resumes. A waiting item expires after an age set in the definition and is closed and recorded.
- **One definition file per agent:** whose it is, runtime, model, caps, triggers, tools and connections, what needs approval, memory location and size limit, instructions.
- **Commands:** create an agent from a definition, list agents and their last runs, show a run's log, cancel a run, remove an agent.
- **Documentation an agent can act on:** the definition's keys and commands described so that an AI agent can use the kit from the docs alone (requirement 6).

**When a cap is hit:** the run ends and is recorded with what it did. The item is retried once on the next wake. A second failure closes the item as failed and tells the person once.

**Identity.** The definition names the person. The kit runs that agent as that person's OS user, with that person's config directory, and loads no credential of its own. A machine that hosts agents for several people runs each under its own user. In a container, the person's credential is given to that container alone, by the method its definition names (a login token or an API key). The kit never copies a credential between people.

**No self-triggering.** What an agent writes during a run never becomes an event for that same agent. A run ends, and only a new outside event, a due timer or a person's answer starts the next.

#### First agents

In no fixed order. The PM names the first (Build order, item 2).

1. **PR review responder.** Wakes when a review lands on the person's pull request, from Copilot or a human's AI review. It reads every finding, sorts real problems from noise (a rare edge case rated high is the usual noise), fixes the real ones on the branch, replies on each thread with what it did or why the finding does not hold, pushes, and asks for re-review. Its person hears about a finding that is a real design question and about a pull request that is ready to merge. Its outcome records are the calls people overturned, so its sorting improves. It uses whatever review-combing tools the person has installed.
2. **Amoeba's persistent agent.** See Build order, item 3.
3. **Reviewer.** Named by the PM on 20261122: one long-running agent handles reviewing, and a review must be measurable and trusted. It lives long enough to see what became of what it approved, which a one-shot reviewer cannot.
4. **Issue triage.** Labels and categorizes new issues, marks the ones an agent can resolve, resolves those through a pull request, and leaves the rest sorted for people.
5. **Tracker sync.** Keeps issues and a project tool such as ClickUp in step in both directions.

#### Out of scope

- **An agent loop of its own.** The provider layer has one for every provider type.
- **A safety classifier of its own.** The runtime has one.
- **A credential proxy.** Each agent runs as its person on a machine that person or their organization controls. A proxy is needed only for an agent running somewhere neither controls, which this kit does not do.
- **A hosted service.** The kit runs on machines the people using it control.
- **Agents talking to each other.** That is Amoeba's messaging.

#### Rules the new project inherits

These come from Amoeba's design rules and from what went wrong there.

- **Every state has an exit, and every limit says what happens when it is hit.** "Wait for a person who has no command to act with" is not an answer.
- **Config is config; state is state.** The definition file and user config live in the repo or `~/.config/<app>`. Stores, run records, memory, logs and caches live in `~/.local/state/<app>` (or `$XDG_STATE_HOME`).
- **No step waits on the PM** except the approval path, which expires on its own.
- **Values come from config,** never from a silent default in code.
- **The designer walks the design as its operator:** start, normal path, each failure, the end state, and how to clear or undo it.
- **Nothing is deferred.** In-scope behaviour is built in its slice or deleted from the design.

Three lessons from Amoeba's session hooks, observed 20261122:

- A model that wrote instructions in the PM's name issued orders he never gave. This is why requirement 2 exists.
- A hook that forced an extra turn after every message fed a second hook, and the pair looped. This is why a run never triggers itself.
- Hooks that ran from the source checkout changed behaviour in every session the moment a file was edited. This is why requirement 8 exists.

#### What can be taken from Amoeba

Optional, to save time; the kit must be buildable without it. Amoeba (`amoeba-ai` on PyPI) has working versions of several parts, and they are copied at the start, not imported: the dedup inbox with read cursors, the wake wrapper with a time cap and process-group kill, the cleaned environment for a started command (`src/amoeba/operations/wake_environment.py`), run rows and logs, and pruning by age. In Amoeba's repo, `project-documents/user/notes/008-code-sort.amoeba.md` lists the groups and `docs/cli-contract.md` ("The wake command") describes the wrapper.

Amoeba keeps its own copies until its persistent agent moves onto the kit. At that point Amoeba depends on the kit, deletes its copies, and keeps what only it does: the hub, programs, messages between repos, and the record of the PM's decisions.

#### For the architecture to settle

1. The definition file's exact keys, and how tools and connections are declared per runtime.
2. How the cost cap is computed for a runtime with no budget flag.
3. The polling sources in the first build (GitHub reviews and issues, mail) and the webhook handler's access control.
4. How the staying-up process starts and restarts, on macOS and in a Docker container on a Linux VM.
5. How approval requests reach a person and how the answer gets back as an event. The channel is an adapter, chosen in the definition.
6. Which surfaces make the kit adoptable by an AI agent (an `AGENTS.md`, an `llms.txt`, a skill, an MCP server with instructions), and the exact form of the adoption test in requirement 6.
7. For each first agent, which later evidence closes an outcome record, and how the kit learns of it.
8. **How the kit gets Squadron's provider layer (decided 20261122).** A separate installable package inside the kit's repo, started as a copy of Squadron's provider and tool code, with the kit using it through one adapter module. Squadron switches to that package later and deletes its copy. The kit never depends on Squadron. This does not touch Squadron now, and it leaves one copy at the end. What the architecture still settles is the package's name and which of Squadron's models, usage records and config lookups come across with it.
9. How an account login (Anthropic, OpenAI) is made, kept and refreshed for an agent running in a container.
10. What controls access to the network door, and what it exposes.
11. On the machine that runs Amoeba's hub, whether the hub and the kit's staying-up process are one process or two. This is settled when Amoeba's agent moves onto the kit and blocks nothing before then.

#### Only the PM can supply

1. **Where the project lives and what it is called.** Asked once, at the start.
2. **Which agent is first.** He says when the substrate runs.

---

## Refined Concept

> Written 20261122. The User-Provided Concept above stays the detailed reference. Its twelve requirements, its list of what the kit builds, its out-of-scope list and its inherited rules are not repeated here. This section records what the PM decided on 20261122, sorts the concept into the parts later phases plan from, and lists what is still open. Where this section differs from the User-Provided Concept, this section governs.

### Decided 20261122

The PM answered these when this document was written.

- **Name.** The project, the repo, the package and the command are all `agent-kit`. The name on PyPI is tried as `agent-kit` first (Open, below).
- **Public from the start.** The repo is open source, and the package and its documentation are public from the first release.
- **Licence.** MIT, the same as Squadron, the source of the copied provider code.
- **The first agent** is named by the time the substrate is ready for it. Nothing waits on that choice.
- **No safety classifier, the runtime's included.** The kit does not rely on Claude Code's auto mode or on Codex's approval modes, and builds no classifier of its own. This replaces the "A safety classifier of its own" item under "Out of scope" and the "Safety review of risky actions" row in the runtime table above. Requirement 2 already says how an action is decided: it is inside the authority the definition states, or it goes to the person through the approval path. The kit enforces that itself on every tool call, for every provider.
- **The hand-off is the concept.** It is the User-Provided Concept above, unchanged.
- **Development approach.** The AI project guide's process and rules govern, read together with Amoeba's concept (Development Approach, below).

### Problem & Motivation

The PM needs long-running agents, and needs them now. There is nothing to run one on. Each existing option checked on 20261120 fails at least one need: running each agent under its own person's logins, working with more than one provider, running on a machine that person controls, or supplying an inbox, memory curation and an outbox together. The agent runtimes (Claude Code and Codex, run headless) supply the agent loop and the tools. They do not supply waking, a wall-clock cap, a cost cap that works for every provider, memory curation, or an approval that resumes a saved run. That missing substrate is the project.

The measure of the project is reuse and adoption, by people and by their AI agents, ahead of any single feature.

**The pattern.** The kit implements Anthropic's article "Building always-on agents" (William Hu, 20261113), read in full on 20261122 for this document. The article's five parts (event inbox, timers, memory, permissions, outbox) match the eight needs under "The pattern" above. The kit departs from the article in four places, all on purpose:

| Article | Kit | Reason |
|---|---|---|
| Recommends a credential proxy outside the agent | Not built | Each agent runs as its person on a machine that person or their organization controls. The public documentation states this as a limit of the kit. |
| A send tool is enough for most agents; a formal outbox only for pacing or error recovery | Builds the outbox and a dispatcher | A failed send must be retried and nothing may be sent twice. |
| An event that arrives mid-run can wait, be folded in, or interrupt the run | It waits for the next run | One run per agent at a time. |
| Tune message volume with evals | Not built; the agent starts quiet | No agent in "First agents" needs it, and a part no listed agent needs is not built. |
| Auto mode: classifiers review higher-risk actions | Not used | Rejected by the PM on 20261122. Authority comes from the definition and the approval path. |

The kit adds what the article leaves to the builder: time and cost caps on every run, a named person per agent and the rule that the agent never decides as that person, outcome records, independence from any one provider, an expiry on every state, and adoption by an AI agent from the documentation alone.

### Target Users

- **The PM.** In a container on his LAN first, and the same image on a Linux VM.
- **Other people who install the public package.** Each runs agents under their own logins. One machine can host agents for several people, each under their own OS user.
- **Their AI agents.** A coding agent given only the published documentation writes a correct definition, installs the agent and confirms that it ran. This is tested (requirement 6).

They reach the kit through the `agent-kit` command, run on the same machine or pointed at a kit on another machine, and through the definition files they write. An approval reaches a person through the channel the definition names. There is no dashboard and no hosted service.

The audience widens in that order. Because the package is public from the first release, nothing in the repo may depend on any one person's machines, accounts or organization.

### Solution Approach

One package, installed once per machine. One process stays up. It turns due timers into events and starts one bounded run for each agent that has pending events. Each run is a child process hosting one provider agent, as the agent's person, in the agent's working directory. The kit builds no safety classifier and relies on none. Whose agent loop a run uses is open (Open, below).

It runs natively on macOS during development and in a Linux container in use. The command line is a network client of the staying-up process.

What makes it distinct: an agent is one definition file and one command, it acts under one person's own logins and never decides as that person, it is not tied to one provider, and an AI agent can adopt it from the documentation.

The capability areas, for the initiative plan to formalize:

1. **Provider package.** A separate installable package in this repo, started as a copy of Squadron's provider and tool code and used by the kit through one adapter module. Includes the view of which providers are signed in and usable.
2. **Store and intake.** The SQLite store, the dedup inbox with read cursors, the webhook handler, and polling sources.
3. **The staying-up process and timers.** The scheduler pass, follow-ups and schedules, and one run per agent.
4. **Runner.** The bounded child process: time and cost caps, process-group kill, run records and logs, session ids, and retry once then close.
5. **Definition and commands.** The definition file and its keys; create, list, show a log, cancel, remove.
6. **Identity and credentials.** Running each agent as its person, with that person's config directory, natively and in a container.
7. **Memory and curation.** The folder per agent, what loads on every run, and the scheduled curation pass held to a size limit.
8. **Approval and outgoing messages.** Ending a run on a pending approval, resuming on the answer, expiry, the outbox and dispatcher, and channel adapters.
9. **Outcomes.** A record per judged action, closed by later evidence, and the per-agent rate.
10. **Network door and container image.** The HTTP surface, its access control, and the image.
11. **Adoption surfaces.** Documentation an AI agent can act on, and the adoption test.
12. **First agents.** The PR review responder, the reviewer, issue triage and tracker sync, built on the kit. Amoeba's persistent agent is built in Amoeba, on the kit.

The build order is the one in the User-Provided Concept: the substrate first, then the agent the PM names, then Amoeba's agent.

### Initial Technical Direction

Directional. The architecture settles the detail.

- **Python 3.12 or later.** This follows from the decision that the provider package starts as a copy of Squadron's provider code, which is Python and requires 3.12, and from the guide's Python rules.
- **Tooling from the guide's Python rules:** `uv` for packaging, `ruff` with the required rule set, strict `pyright`, `pytest`, and Pydantic at every external boundary (the definition file, HTTP inputs, environment).
- **One repo, two installable packages:** the kit and the provider package. The layout and build backend are the architecture's choice. Squadron and Amoeba both build with hatchling.
- **SQLite** in the state directory. Config in the repo or `~/.config/agent-kit`; state in `~/.local/state/agent-kit` or `$XDG_STATE_HOME`.
- **HTTP** for the network door and for webhook intake. The framework is the architecture's choice.
- **A Docker image** on Linux, with the state directory and each person's sign-in kept outside the image.
- **Providers.** Anthropic by account login (the Claude Agent SDK) in the first build. Codex by OpenAI login and any OpenAI-compatible endpoint (OpenRouter, a local server) follow through the provider package, with no change to the kit's own code.
- **Published as a public package,** with CI on the public repo.
- **Agent-facing surfaces follow the project rules.** If the kit ships an MCP server, it sets `instructions`. If its documentation is served as a public website, the site serves `/llms.txt`.

### Development Approach

The AI project guide governs: initiatives, then an architecture per initiative, then vertical slices, each designed, broken into tasks, built on its own branch, reviewed and merged. The target is `main`; no integration branch is set.

From the guide's rules:

- **Tests are written with the code,** not after it and not necessarily before it. Test scaffolding comes first in a slice, each implementation task is followed by its test task, and a failing test stops forward work.
- **`ruff` and strict `pyright` with zero errors** are merge blockers, enforced in the pre-commit hook and in CI, not by the agent's care.
- **Load tests** are required for code on concurrency and network paths. In this project that is the staying-up process, intake and the runner.
- **A fix starts with a test that fails for the reported reason.**

From the User-Provided Concept:

- **Every part is proven by a real agent running on it.** A part that no listed agent needs is not built.
- **Nothing is deferred.** In-scope behaviour is built in its slice or deleted from the design.
- **The designer walks each design as its operator:** start, normal path, each failure, the end state, and how to clear or undo it.
- **No step waits on the PM** except the approval path, which expires on its own.

From Amoeba's concept:

- **Test with fixtures and live fixture runs.** Until the PM names the first agent, the substrate is proven by live runs of a fixture definition, on macOS and in the Linux container. No step waits on real use. Ship it, leave it on, and rework from what use shows.

Squadron has no concept document. Its repo holds only an archived generated one, marked as not its concept. What carries over from Squadron is its toolchain and the provider code.

The adoption test in requirement 6 is an acceptance gate for a release: a fresh agent session, given only the published documentation, creates and runs a new agent.

### Open

**Only the PM can supply:**

1. **Which agent is first.** He names it by the time the substrate is ready for it.
2. **Whose agent loop a run uses.** The User-Provided Concept puts an agent loop of the kit's own out of scope and leaves the loop to Claude Code and Codex. On 20261122 the PM said he is not convinced: it adds lock-in, and it is acceptable only if those runtimes can easily be run the way he wants. Read from Squadron's provider code on 20261122: the Claude provider is the Claude Agent SDK, the Codex provider is the Codex SDK with its own runtime and sandbox and refuses any tool list beyond reading files, and the provider for OpenAI-compatible endpoints already runs a loop of Squadron's own with its own tools. None of the three resumes a saved session. The choice is which loop the kit's guarantees (the tool gate, the caps, approval, memory) are defined against, and which loops are optional adapters.
3. **The name on PyPI, if `agent-kit` is refused.** Checked 20261122: no project named `agent-kit` exists there, but `agentkit` does, and PyPI refuses a new name that differs from an existing one only by a hyphen, underscore or dot. So the first upload of `agent-kit` is expected to be refused, and only an upload attempt confirms it. `agent-kit-ai`, which would match `squadron-ai` and `amoeba-ai`, is taken. `manta-agent-kit`, which would match `manta-trading`, is free. The project, repo and command names do not depend on this.

**For the architecture to settle,** beyond the eleven items under "For the architecture to settle" above:

1. The repo layout and build backend for the two packages.
2. Where the public documentation is served, which decides whether an `llms.txt` is required.
3. What the existing-tools check finds when it is repeated. The hand-off's check is dated 20261120 and says to check again before designing.
