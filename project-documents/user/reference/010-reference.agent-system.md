---
docType: reference
layer: project
project: agent-pr-responder
audience: [human, ai]
description: How agent-pr-responder, agent-triage, squadron, Amoeba and the planned issue fixer fit together as one system, what exists and what is missing, and the path from one person to a team and an organization.
dependsOn: [100-arch.review-loop.md, 100-slices.review-loop.md]
dateCreated: 20261229
dateUpdated: 20261229
status: in_progress
---

# The agent system: how the pieces fit

Each agent does one job. They connect through GitHub: an issue leads to a pull request, a pull request gets a review, and a review gets an answer. No agent needs to know how another one works.

This document describes the whole. Each project's own documents describe its part, and they apply where this one differs from them. Anything marked **proposed** has not been approved by the Project Manager.

## The flow

```mermaid
flowchart TD
    I[Issue filed] --> T[agent-triage scores it]
    T -->|needs a person| P1[A person]
    T -->|AI can resolve it| F[Issue fixer: missing]
    F --> PR[Pull request opened]
    P1 --> PR
    PR --> R[Copilot or squadron reviews it]
    R --> A[agent-pr-responder judges the findings, fixes, replies]
    A -->|pushed a fix, rounds left| R
    A -->|all clear| M[Merged, or marked ready]
    A -->|anything else| P2[Handed to a person]
```

## Who does what

| Piece | Job | Changes code? | State on 20261229 |
|---|---|---|---|
| **agent-triage** | Scores open issues and splits them into `ai` and `human` | No | Skeleton, run once on a real repository |
| **Issue fixer** | Takes an `ai` issue, makes a branch, fixes it, opens a pull request | Yes | **Missing.** `sq run fix` and `sq pr create` do most of the work |
| **Reviewer** | Reviews a pull request | No | Copilot, or `sq review pr` run by hand |
| **agent-pr-responder** | Answers a review: judges each finding, fixes the real ones, replies, then merges, marks ready or hands over | Yes | Built. Proven only on scratch pull requests on github.com |
| **Amoeba** | Carries messages between agents | No | In use |
| **agent-fuzzy** | Will find bugs by fuzz testing and report them | No | Skeleton only |

**squadron** is a tool the agents call, not a long-running agent. It runs the models, reviews one pull request when asked, and fixes one issue when asked.

agent-pr-responder does not review pull requests. It answers reviews that something else wrote.

## Rules that keep it understandable

1. **One job each.** The reviewer never fixes. Triage never fixes. agent-pr-responder never writes the first review itself.
2. **Reviewing and fixing are separate choices for each repository** (planned, slices 109 and 110). In a shared instance each person also chooses for their own pull requests: `off`, `list` or `fix`, and whether to merge.
3. **A person can stop any step,** and anything an agent is unsure of goes to a person.
4. **An agent's approval never counts as a person's.** Agents comment. People approve.
5. **Whose pull requests, and which identity posts, are separate questions.** Today both answers are "the person running it".

## How agent-pr-responder handles one pull request

1. It polls for new reviews on open pull requests that its own login opened, in configured repositories.
2. For a new review it starts a round in a separate checkout. A model judges each finding and fixes the real ones.
3. The repository's checks run, with an optional extra review of the fix.
4. It pushes, replies on every thread, and resolves those it fixed or rejected.
5. If it pushed and rounds are left, it waits for the next review, with no time limit. It can ask Copilot for one (`request_review_from`).
6. If it pushed nothing, or that was the last round, it finishes. With green checks and nothing unresolved it merges (only if `merge_method` is set) or marks the pull request ready. Otherwise it hands over to a person.

The model is set per repository, in the `worker` table. The same model judges and fixes. Only Claude is supported for this.

## What is missing

| Gap | Why it matters | Where it belongs |
|---|---|---|
| Issue fixer | Without it triage leads nowhere | A small script that takes an issue number |
| Automatic reviews | Someone must run `sq review pr` by hand | agent-pr-responder, slice 109 |
| Other people's pull requests | agent-pr-responder handles only the ones its own login opened | agent-pr-responder: slice 110 answers reviews on everyone's, slice 109 starts reviews |
| An identity of its own | Everything is posted as the person running it | agent-pr-responder, slice 110; squadron for its reviews; see below |
| One place showing what waits for a person | Hand-offs appear only on the pull request | Not decided |
| Noticing stuck work | A re-review that never comes is not noticed | agent-pr-responder |
| A shared spending limit | Each tool has its own limits or none | Not decided |
| Whether triage was right | Nobody learns if an `ai` issue was really fixed | agent-triage, in its concept |

## Identity on GitHub

There are three ways to act. All were checked against GitHub's documentation on 20261229. None has been tried on GitHub Enterprise.

| | Signed in as you | App acting as you | App as itself |
|---|---|---|---|
| **How** | `gh auth login` | You authorize the app once, with a code in the browser | The app's own key |
| **Posts appear as** | You | You, with the app's badge | The app |
| **Can reach** | Everything you can | Only what the app, its installed repositories and you all allow | Only the app's permissions and repositories |
| **Token lasts** | Until revoked | 8 hours, renewable for 6 months | 1 hour, renewable |
| **Works with our tools today** | Yes | Should; the renewal helper is missing and it is untested | No |

- **Why the app as itself does not work yet.** squadron and agent-pr-responder both begin by asking GitHub which user they are. squadron's call (`GET /user`) is not open to an app's own token. agent-pr-responder also requires the pull request's author to be that same user. Slice 110 changes agent-pr-responder, and squadron#459 is squadron's part.
- **Why it is still the goal.** When the app posts, a colleague can tell its comments from yours. If it pushes a fix to a colleague's branch, you can still approve. Where a repository requires approval from someone other than the last person to push, a fix pushed as you would rule you out.

**Starting permissions for the app,** on selected repositories only. Checked on 20261229 on github.com with a workflow's token, which is the same kind as an app's. A real app has not been tried:

| Permission | Reviews and lists | Fixes and merging |
|---|---|---|
| Pull requests | Read and write | Read and write |
| Contents | Read | Read and write |
| Checks, commit statuses | Read | Read |
| Metadata | Read | Read |

## Model sign-in

- **For yourself:** your own Claude login works on a server, by `/login` or a one-year token from `claude setup-token`. `docs/container.md` has the steps. It uses your quota.
- **For a shared service:** an account of its own, not a person's login and not a seat. Anthropic's terms say developers building services, "including those using the Agent SDK, should use API key authentication through Claude Console or a supported cloud provider". A `claude setup-token` token is one person's login, and the Claude Enterprise documentation describes no seat for a machine. Checked on 20261229.
  - **Recommended start:** a service account key in its own workspace in Claude Console, with that workspace's spending limit. An administrator of the Claude organization has to make it.
  - **Later:** the same service account without a stored key (workload identity federation). Microsoft Entra ID is supported, and a virtual machine in Azure can use its managed identity. For a machine outside Azure no Entra way was found.
  - **Or the organization's cloud provider:** Amazon Bedrock, Google Vertex AI or Microsoft Foundry.
  - **Cost:** API use is billed separately from seats.
- **In between:** reviewing a colleague's pull requests on your own login, as part of your own reviewing, is a question for whoever manages the organization's Claude account.

## The path from one person to a team

The example is a repository with two developers, you and one other, and a virtual machine to run on.

| Stage | What happens | Runs as | Needs |
|---|---|---|---|
| **1. Prove it** | agent-pr-responder dry run, then one real round, on one of your own pull requests | You, on your computer | On GitHub Enterprise, `docs/first-day-ghe.md` |
| **2. Review your colleague's** | Run `sq review pr` by hand on their pull request, next to Copilot's review. You read it, then approve or not | You | Nothing |
| **3. Move to the server** | agent-pr-responder runs unattended on your own pull requests, merging off | You, in the container | Docker, your two sign-ins |
| **4. One shared copy for the team** | It answers the reviews on both developers' pull requests. Each chooses `off`, `list` or `fix`, and whether to merge | The app | Slice 110, the app installed on the repository by an owner of its organization, a model account for the service |
| **5. More teams, same machine** | Each job in its own container, several at once | The app | Slice 111, someone who owns the service |
| **6. Automatic reviews by squadron** | Pull requests are reviewed without Copilot | The app | Slice 109. Less urgent where Copilot already reviews |

Stages 1 to 3 need no new code. Stage 2 does not depend on stage 1.

**Notes on the server**
- It needs outgoing access to the GitHub host, Claude and the package sources. It needs nothing incoming, because agent-pr-responder polls.
- Reviewing only reads code. Fixing also runs the repository's checks and tests, so it belongs in the container, where the worker cannot read the GitHub sign-in.
- Linux 6.12 or later also stops the worker from ending processes it did not start.
- Issue triage can run on one machine without an Amoeba hub. For a team, GitHub labels (`ai`, `human`) are the hand-over (proposed).

## From one repository to a whole organization

**For a teammate, nothing to install.** One instance runs on the server. From stage 4 their pull requests are handled because the repository is covered, not because they run anything. Their choices are a few lines in the repository's `.github/agent-pr-responder.toml`. Asking for work with a label or a comment is slice 112.

**One machine for everyone.** A machine per person or per team is ruled out (Project Manager, 20261229). The model runs elsewhere, so the machine mostly downloads code and runs tests. When the queue is slow it gets more capacity.

**One app, not one per team** (Project Manager, 20261229). The app's identity is the tool's own, so the same name reviews everywhere.

- The organization owns the app, not a person or a team, so it survives people moving.
- It is installed on chosen repositories. Adding a team means adding its repositories.
- A private app can only be installed on the organization that owns it. When another organization needs it, ownership moves to the enterprise, existing installations stay, and that organization's owner installs it.
- The name should be neutral, not a team's or a person's.

**What organization-wide use needs that one team does not:**

| Need | One team | Organization-wide |
|---|---|---|
| Work at once | One pull request at a time | Several at once |
| Keeping code apart | The worker's second user, in one container | A container for each job |
| Model credential | In the worker's environment, with a spending limit | Out of reach of the code under test |
| Finding pull requests | Polling | GitHub notifies the service (webhooks) |
| Model cost | One account | An organization's account, with a limit per repository or team |
| Support | You | A named owner |

This is slice 111. The settings per repository and the token per repository come with slice 110 already.

## Order of work

1. Stages 1 and 2, which need no new code.
2. Slice 110: one shared copy for a first team. Its base first, so that nothing built or tested in stage 1 has to be redone.
3. Slice 111 before a second team joins.
4. Slice 109: automatic reviews, with the matching change in squadron, https://github.com/ecorkran/squadron/issues/459.
5. The issue fixer, tried on one repository (proposed).
6. Triage connected to the fixer, with a low daily limit (proposed).

## Not decided

- Labels or Amoeba for handing issues to the fixer in a team.
- Which account pays for the shared model use: Claude Console or a cloud provider.

## Sources

- GitHub: [acting on behalf of a user](https://docs.github.com/en/enterprise-cloud@latest/apps/creating-github-apps/authenticating-with-a-github-app/authenticating-with-a-github-app-on-behalf-of-a-user), [acting as an installation](https://docs.github.com/en/enterprise-cloud@latest/apps/creating-github-apps/authenticating-with-a-github-app/authenticating-as-a-github-app-installation), [endpoints open to installation tokens](https://docs.github.com/en/enterprise-cloud@latest/rest/authentication/endpoints-available-for-github-app-installation-access-tokens), [ruleset rules](https://docs.github.com/en/enterprise-cloud@latest/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
- Claude Code: [authentication](https://code.claude.com/docs/en/authentication), [legal and compliance](https://code.claude.com/docs/en/legal-and-compliance), [Claude Code on Team and Enterprise](https://support.claude.com/en/articles/9797531-using-claude-code-with-your-team-or-enterprise-plan)
- Claude Platform: [workspaces](https://platform.claude.com/docs/en/manage-claude/workspaces), [workload identity federation](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation)
- This project: `docs/first-day-ghe.md`, `docs/container.md`, `user/architecture/100-slices.review-loop.md`
- agent-triage: `user/project-guides/000-concept.agent-triage.md`
