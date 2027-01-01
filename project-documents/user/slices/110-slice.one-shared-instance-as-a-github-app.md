---
docType: slice-design
slice: one-shared-instance-as-a-github-app
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies: [103, 104, 105, 108]
interfaces: [109, 111]
dateCreated: 20261229
dateUpdated: 20261231
status: in_progress
---

# Slice Design: one-shared-instance-as-a-github-app

## Overview

Today an instance is one person: it writes as them, handles only the pull requests they opened, and holds their sign-ins. Everyone else would have to run a copy of their own.

This slice adds a second way to run it. One instance signs in as a GitHub App and answers the reviews on everyone's pull requests in the repositories it serves. Each repository has a settings file, and in it each person chooses what happens to the pull requests they open: nothing, a list of the real findings, or fixes, with or without merging.

An instance for one person keeps working exactly as it does.

Strategic context: `user/architecture/100-arch.review-loop.md` and `user/reference/010-reference.agent-system.md`.

## Value

- **Nobody else runs a copy.** A teammate's whole setup is a few lines in their repository's settings file, or none when the team's defaults suit them.
- **Each person decides how far it goes.** Some want fixes, some want only the list for their own agent, and some do not want it to merge (PM, 20261229).
- **One machine serves the team,** and with slice 111 every team. A machine per person or per team is ruled out (PM, 20261229).
- **Its comments and commits carry its own name,** so they are not mistaken for a colleague's, and a commit under its name does not stop that colleague from approving.
- **The base for many teams is laid now,** so that slice 111 adds to it instead of taking it apart (D13).

## Technical Scope

**Included:**

- A `[shared]` configuration for the instance, and an `[app]` table with the GitHub App's sign-in.
- The settings file in each repository, with the team's part and each person's part, and a command with which a team or the administrator can check one.
- The app's tokens, used for every read, write, fetch and push.
- Separating three things that are one login today: who writes, whose pull request it is, and whose comments are trusted.
- Rounds and the end rule on other people's pull requests, merging included.
- The `list` mode: judging without editing, and one comment with the result.
- Standing instructions and a choice of model for each person.
- A limit on the work started per repository per day.
- Running this in the container with the worker's second user, a fresh home directory for each job, and the model credential kept from the setup and check commands.

**Excluded:**

- A second team: a container per job, several jobs at once, and limits in money. Slice 111.
- Starting reviews. Slice 109. Until then something else reviews, such as Copilot's automatic review.
- Asking for work from the pull request with a comment or a label, for example to start again after a hand-off. It is slice 112 in the plan's future work. Until then a hand-off is final, and the person finishes the pull request.
- Pull requests from forks.
- A web page or a sign-in for people. GitHub already knows who opened a pull request.
- Notifications from GitHub. The instance polls, as today.

## Dependencies

### Prerequisites

- Slices 103, 104, 105 and 108, all complete.
- `pyjwt` and `cryptography`, to sign the app's key. Both are already in `uv.lock` through Squadron. They become direct dependencies, pinned to the versions the lock file has.
- For use by a team, supplied by whoever installs it: a GitHub App installed on the repository, and a model account for a service (D12). The code and its tests need neither.

### Interfaces Required

- `HostPort`, `GitHubHost`, `Workspace`, `Worktree`, `ProcessWorker`, `Watcher`, `run_round`, `end_pull_request`, `collect_measure`.
- `RepositoryConfig`, which stays the shape the round and the end rule read for `fix` (D3).

## Architecture

### Component Structure

| Module | Change |
|---|---|
| `config/app_config.py`, `config/shared_config.py` (both new), `config/config.py`, `config/load.py`, `pyproject.toml` | The `[app]` and `[shared]` tables. A file has `repositories` or `shared`, never both (D1). |
| `team_settings/` (new package) | `team_file.py` (the settings file's models), `parse_team_file.py`, `resolve_settings.py` (no I/O) (D2, D3). |
| `settings_source.py` (new) | The one question "what are the settings of this pull request?", with an answer for one person and one for a shared instance (D3). |
| `instance.py`, `shared_instance.py`, `repository_access.py` (all new), `cli.py` | Builds, from the configuration, what every command needs: hosts, credentials, settings source, workspace. `cli.py` stops building them in five places. The refusal of a shared instance without a worker user, and the key file among the paths the isolation check must find hidden (D10). `check-settings`. |
| `participants.py` (new), `round_context.py`, `review_state.py` | `Participants` replaces the operator (D4). What is read of a pull request for each mode (D3). |
| `findings/select.py`, `round/answered_review.py`, `round/check_round_can_start.py`, `round/run_round.py`, `round/record_writer.py`, `round_record/find.py`, `round_record/writer.py`, `end/check_loop_ended.py`, `end/end_pull_request.py`, `watch/decide_watch.py`, `findings_report.py`, `respond_report.py` | Ask `Participants` instead of comparing with the operator (D4). |
| `host/app_key.py`, `host/app_token.py`, `host/app_credentials.py`, `host/app_identity.py`, `host/credentials.py`, `host/gh_runner.py` (all new), `host/gh_calls.py`, `host/github.py` and every module in `host/` that calls `gh` | `GitHubHost` is given its credentials. `GhRunner` holds them with the command runner, and every `gh` call goes through it. The parameter defaults to the process's environment (D5). |
| `process/redacting_runner.py` (new) | Replaces the values of secrets in what a command printed (D5). |
| `host/github_queries.py`, `host/github_mapping.py`, the response models, `host/port/` | Two new reads: `read_repository_pull_requests`, a repository's open pull requests with its settings file, and `read_settings_file`, the file alone. `list_pull_requests`, which `report` uses, can leave out the author and take a first day. Whether an author is a bot, on pull requests, comments, reviews and thread comments. |
| `work_limit.py` (new) | The starts of the last 24 hours per repository, and a worker that counts itself on its first call (D9). |
| `errors.py` | `SettingsError` for a team's file and `WorkLimitError` for the starts file, both `AgentPrResponderError`. |
| `listing/` (new package), `list_report.py`, `comment_marker.py` (both new) | The `list` mode: `list_prompt.py`, `list_answer.py`, `list_record.py` (the JSON), `render_list.py`, `list_comment.py` (find and parse), `list_writer.py`, `list_context.py` (the reads), `decide_list.py`, `run_list.py` (D7). |
| `worker/worker.py`, `worker/worker_request.py`, `worker/child.py`, `worker/process_worker.py`, `worker/prompt.py` | `Worker.call` and the request to the child get a kind, `fix` or `list`, which chooses the instructions and the tools (D7). The person's instructions (D8). |
| `workspace/workspace_paths.py`, `workspace/workspace.py`, `workspace/worktree.py`, `workspace/build_isolated_env.py`, `workspace/refresh_clone.py`, `workspace/read_commit_identity.py` | One directory per job (D10), credentials for the network calls, the commit identity from outside, and the model credential only where it is needed (D5, D10, D13). |
| `watch/attend_shared.py`, `watch/attend_fix.py`, `watch/attended.py`, `watch/shared_watcher.py`, `watch/printed_lines.py` (all new), `watch/watcher.py`, `watch/watch_loop.py`, `watch/line_labels.py` | The shared pass. `attend_shared.py` holds the one function that does all the work for one pull request. |
| `shared_measure.py` (new), `measure.py`, `measure_report.py` | The measure over every author (D11). |

New fields on the host port's values have defaults, so existing constructions stay valid. The response models require theirs. The host doubles in `tests/support/recording_host.py` and `tests/support/pull_request_hosts.py` gain the new reads.

### Data Flow

One poll of a shared instance, for each repository in `[shared.repositories]`, in key order:

1. Get a token for the repository. Read, in one query, the settings file on the default branch and the first page of open pull requests, oldest first: URL, author, whether it is a bot, draft, from a fork, head. More pages are read as today, up to the same bound.
2. No settings file: the repository is not set up yet. Print one line and go on. An invalid one: say so in the log, mark the poll failed, and go on.
3. For each pull request, resolve its settings from the author (D3). `off`, a fork, or a bot nobody named: print one line and skip it, with no further read.
4. Read the pull request, its comments and its reviews, and decide:
   - `fix`: a crashed round to close, a round that is due, the end rule, or nothing.
   - `list`: a crashed round to close, a list that is due, or nothing (D7). Never the end rule.
   Slice 109 puts its start of a review here, before the rounds.
5. Do it under the run lock, reading again first, as a round does today, the settings file included. So a change made while the poll was busy is seen before anything is done. A job gets its token, makes its worktree, and is counted at its first call of the model (D9). One job at a time.

A failed read or write fails that pull request for this poll, or the repository when it was the listing. It is logged, the rest goes on, and the next poll tries again. Whatever `urllib`, `pydantic`, `tomllib` or `cryptography` raises becomes one of the package's errors where it happens: `HostError` for the app's calls, `ConfigError` for the key and the service's file, and the two new ones. So nothing one repository does ends the watcher.

A round in `fix` is the architecture's data flow unchanged, with the app as the account that writes: it commits, pushes, replies, resolves, and merges when the settings allow it.

A command for one pull request (`findings`, `respond`, `end`) reads the settings file through the same settings source and then does the same.

### State Management

The pull request stays the record: the round record for `fix`, the list comment for `list`. Settings are read fresh on every poll, so a change on the default branch applies from the next one.

| Path in the state directory | Holds | If it is lost |
|---|---|---|
| `work-starts.json` | Starts of the last 24 hours (D9) | The day's count starts again |
| `jobs/{host}/{owner}/{name}/{number}/` | One job's index and isolated `gh` and git configuration, and in a shared instance its home (D10) | Nothing. It is removed before and after each job |

The clone stays one per repository and the worktree one per pull request, where they are. Tokens are kept in memory only.

## Technical Decisions

### D1 — One person or shared, chosen by the file
Status: decided
- The configuration file has either `[repositories]`, which is an instance for one person as today, or `[shared]`. With both, or neither, it is an error.
- `[shared]` needs `[app]`: `host`, `slug`, `client_id`, `private_key_file`. An instance serves one host.
- `[shared]` holds what protects the service and what costs money: the repositories, the models on offer and the default one, each repository's daily limit, the timeouts, and the own-review command. A team cannot change these. `merge_method` at the top of the file belongs to one person's instance, and is an error here.
- A repository's key has three parts, as today, and its host must be the app's.
- A repository that is not listed there is never touched, even where the app is installed.
- `[app]` and `model_env` are read at startup, because the key and the environment are too. The instance keeps what it started with, and a poll that reads something else fails and says to restart. Everything else in the file is read again on every poll, as today.
- Rejected: mixing both kinds in one instance. Every check would then depend on which kind a repository is, and the person's sign-in would sit beside other people's code.

### D2 — The repository's settings file
Status: decided
- It is `.github/agent-pr-responder.toml`, read from the **default branch** through the API. A pull request that edits it changes nothing until it is merged, so nobody can widen the rules for the pull request at hand.
- The top level is the team's. `[defaults]` is what a person gets who set nothing. `[people.<LOGIN>]` is one person's, and login case does not matter.
- `respond`, `merge`, `model` and `instructions` can stand in `[defaults]` and in a person's table. The person's value wins, key by key.
- Where neither says, `respond` is `"list"`, `merge` is `false`, there are no instructions, and the model is the service's `default_model`.
- `merge_method` is the team's. Without it nothing is merged in that repository, whoever asks. With it, a passing pull request is merged, to the default branch too, where `merge` is true for its author. So a team can turn merging on for everyone, and one person can still turn it off (PM, 20261229).
- `reviewers` is always required, and may be empty where only Squadron reviews. `checks` and `round_limit` are required as soon as some `respond` in the file is `"fix"`, and may stand there without one.
- `merge = true` without `merge_method` is an error, because the person would wait for a merge that never comes. So is an unknown key. Errors name the key, as the configuration's do.
- **A login may be written with or without `[bot]`,** in `reviewers` and in `[people]`. The suffix is removed when the file is read, since GraphQL names authors without it.
- `own_review = true` runs the service's own-review command. Where the service has none, that fails the repository like an invalid file.
- `agent-pr-responder check-settings <file>` checks a file without a host call or a configuration, for the administrator or for a team's own CI. It cannot check a model's name against the service's list, and says so.
- Rejected: settings on the server (every change would need its administrator), and one file per person (a team could not see its own rules in one place).

### D3 — From settings to what a job reads
Status: decided
- `resolve_settings` takes the service's configuration, the team's file and the author, and returns one of three types, so that nothing has to be invented for a mode that does not use it:

| Type | Holds |
|---|---|
| `OffSettings` | Why: the author's setting, a bot nobody named, or no author |
| `ListSettings` | Reviewers, worker, instructions, the age of a crashed run |
| `FixSettings` | A complete `RepositoryConfig`, instructions |

- The round, the checks and the end rule take the `RepositoryConfig` of `FixSettings`, as today. Its `merge_method` is the team's when `merge` is true for the author, and off otherwise.
- **`SettingsSource` is the only way to get settings.** For one person it looks the repository up in the configuration, as `lookup_repository` does now, and always answers `FixSettings`. For a shared instance it reads the team's file and resolves it. `read_round_context` takes a source instead of the configuration's path.
- **It answers in two steps.** `for_repository(ref)` refuses a repository that is not configured, before any host call. What it returns names the writer, and gives `for_pull_request(...)`, the participants (D4) and the settings, once the author is known.
- **What each mode carries.** `RoundContext` keeps a `RepositoryConfig` and exists for `fix` only: `read_round_context` refuses a pull request whose settings are another kind, so `run_round` and `end_pull_request` can never act on one, also when the file changed since the poll decided. `list` has its own `ListContext`: the pull request, the participants, `ListSettings` and the list comment. `off` is decided before anything is read.
- `model` is a name from `[shared.models]`, not a provider's model id. The service maps it to a profile, a model and a timeout. So the service can move to another provider without any team changing its file, and nobody can pick a model that is not offered.
- A name that is not offered fails that author's pull requests only. The log names the offered ones.
- A bot's pull request is `off` unless `[people]` names the bot. Dependency updates can arrive in bulk. One by a deleted account is `off`.

### D4 — Three roles instead of one operator
Status: decided

`Participants` holds the **writer** (the account the agent writes as) and the **owner** (who opened the pull request). In an instance for one person both are the signed-in login, which gives today's behavior.

| Question | Today | Now |
|---|---|---|
| Whose round record and list comment count? | The operator's | The writer's |
| Whose pull requests are handled? | The operator's | One person: the writer's. Shared: any author whose `respond` is not `off` |
| Which comments reach the worker? | Reviewers and the operator | Reviewers, the writer and the owner |
| When is a thread answered? | The operator replied last | The writer or the owner replied last |
| Whose Squadron marks count? | The operator's | The writer's or the owner's |
| May it push? | `viewerPermission` | One person: the same. Shared: GitHub grants the token or refuses it (D5), and `check_pull_request` does not look at `viewerPermission` |

- `Participants` is asked about a thing with an author (a pull request, a comment, a review), not about a login. An app is then matched as below without a caller knowing.
- An owner's own reply counts as an answer, as the operator's does today: the person has dealt with that thread.
- A comment by a third person reaches the worker only when the team lists that login in `reviewers`.
- **An app is matched by its slug and by being a bot,** so a person with the same name is not it. GraphQL calls an app `github-actions` with type `Bot` as an author, and `github-actions[bot]` as `viewer` (checked on 20261229 with a workflow's token, which is an installation token). All authors are read through GraphQL, so `Participants` holds the slug. The form with `[bot]` is used only for the check at startup and for commits.
- **A pull request that its owner's own instance has begun is left alone.** When the owner has written a round record on it, a shared instance skips it, and its line says so and how to hand it over: delete that comment. The check reads comments it already has.
- The other way round is not checked: a person's own instance does not look at the app's record. Two instances on one pull request can both reply, and the unforced push stops one of them. So the old instance is stopped first, and `docs/shared-instance.md` says so.

### D5 — The app's sign-in
Status: decided
- The private key file must not be readable by group or others.
- The instance signs a short token with the key, looks up the installation for the repository, and asks for an installation token for **that one repository** with only the permissions the job needs:

| For | `contents` | `pull_requests` | `checks`, `statuses` |
|---|---|---|---|
| `list`: reading, and one comment | read | write | read |
| `fix`: pushing, resolving, merging | write | write | read |

- Checked on 20261229 on a scratch pull request with a workflow's token of each kind. With `contents: read` it can comment and reply, and cannot push or resolve a thread. With `contents: write` it can also push, resolve and merge. So a repository where everybody uses `list` never gives out a token that can change code.
- GitHub refuses a token with permissions the app was not given, and that is the answer to "may it push?". `viewerPermission` is always null for an app (checked the same day).
- **`HostCredentials` stands for one repository and one of the two rows.** It gives the environment for a call, and makes a new token when the one it holds is about to end, since a round can last longer than a token's hour. There is one `GitHubHost` and one `Workspace` for each, so no call has to say which token it needs. For one person it returns the process's environment. For an app it returns that without the names in `model_env`, since root's `gh` and git have no use for the model's sign-in.
- **Where a token goes:** the `gh` calls, `refresh_clone` and `Worktree.push`, as `GH_TOKEN` in the environment of that one process. Git's network calls already use `gh` as their only credential helper (`build_git_args`). In a shared instance their environment also turns the global and system configuration off. The worker, the setup command, the checks and the own review never get it: their environment is built from nothing, as today.
- A token or key is never on a command line, in a log or in an error.
- **What a command prints is cleaned at one place.** In a shared instance the command runner replaces the value of every token it was given, of the variables in `model_env` and of the key, in stdout and stderr, before anything reads them. The worker's last message comes through the same place. So a secret that code printed cannot reach a log, an error or a comment. A secret that was changed first (encoded, or cut in two) is not recognized.
- The two calls that use the key, the installation lookup and the token request, go through Python's `urllib`. GitHub accepts the signed key only as `Authorization: Bearer`. `gh` sends `GH_TOKEN` in another form, and takes headers only as arguments, which other users of the machine can read. The calls are `GET /repos/{owner}/{name}/installation` and `POST /app/installations/{id}/access_tokens`, signed for the `client_id`, each with the 60-second limit of the `gh` calls. The address is `https://api.github.com`, or `https://api.{host}` for a `ghe.com` host. Any other host is refused. A failure names the call and the status, or the network error, or that the answer held no token or end time, and is left to the next poll.
- At startup `viewer` must answer `{slug}[bot]`. With a wrong slug the instance would not recognize its own records.
- **Commits are the app's:** `{slug}[bot]`, with `{id}+{slug}[bot]@users.noreply.{host}` as the address, the id read once at startup with `gh api users/{slug}[bot]`. When that fails the instance does not start. `Workspace` is given the commit identity. For one person it is still read from git's configuration.
- **The rule parameter `require_extra_approval_for_unattributed_changes`** (looked up on 20261231) is on by default in new and existing rulesets, and in public preview. [GitHub's description](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets): a pull request that Copilot opens and that is attributed to nobody needs one more approval than configured. The agent opens no pull request, so an app's commits on a person's pull request should not be affected. [One project reports](https://github.com/mikelward/repo/pull/127) that it also held back a pull request opened by another app. Not tested with an app's commit: the walkthrough's merge will show it.
- **On a `ghe.com` host** one person's instance has worked, signed in as a user (20261231, issue 6): the reads, the clone, the push, replies, the record and the request to Copilot. REST answers there carry `https://api.{host}` links, as assumed above. Not checked there: merging, the container, and everything that needs an app.
- This takes over slice 109's D8. Slice 109 adds a row to the table for its reviews, and a column for `issues`.

### D6 — Finding the work
Status: decided
- `object(expression: "HEAD:.github/agent-pr-responder.toml")` reads the file from the default branch, where `HEAD` is that branch. Checked on 20261229, also with an installation token.
- A pull request that is not skipped takes three reads of one point each (measured on 20261229), of GitHub's 5,000 an hour for all repositories of one organization together. A longer `poll_seconds` is the answer in this slice, and slice 111 reads less.
- **Changing `list` to `fix` makes a round due on open pull requests whose latest review no round has answered.** That is what turning it on means, and the daily limit bounds it. Rejected: only reviews from after the change. The instance does not know when a setting changed, and a person who asks for fixes would see nothing happen.

### D7 — The `list` mode
Status: decided
- **What it does.** The worker gets the same findings as a round, with its own instructions and the tools `read_file`, `list_files` and `grep`, and no shell. It returns for each finding `real`, `not_real` or `needs_person`, with an explanation and, for a real one, what to change. The answer has its own schema, is read as a round's answer is, and gets the same one retry. Setup, own review and checks do not run. The check that the worker made no commit and changed nothing in the clone does.
- **Where it goes.** One comment on the pull request by the writer, found as the round record is: by the writer's login and the marker on its first line. A new review edits that comment. No thread is answered or resolved, because the person's agent has still to do the work.
- **What it looks like.** The marker `<!-- agent-pr-responder:list -->`; the real findings as a checklist with file, line, explanation and a link to the thread; those that need a person; the rest, folded, with the reason each was dropped; and a folded JSON block for programs.
- **A person's own agent reads it** with `gh pr view <number> --comments`, so nothing is copied by hand. `docs/list-with-your-agent.md` has a prompt to save as a command in their agent.
- **When it is due.** The threads are read only then, a fourth read. The latest review to answer, found as for a round, is not the one the comment names. With no unanswered finding no model is called: an existing comment is updated to say nothing is left, and otherwise nothing is posted.
- **The comment is written before the model runs,** in the state `started` and naming the review, and again with the result. So a failure is written in place of the result, and a run that was killed, or whose last write failed, leaves a `started` comment that counts as failed after the age of a crashed run. Either way the same review is not judged twice. One case is undone: when the start cannot be counted (D9) the model was not called, so the comment gets back what it said before, or says that nothing was judged and names no review, and the review stays due.
- The comment is kept under GitHub's 65,536 characters by leaving out explanations, of dropped findings first, in the text and the JSON alike. If links alone are too many, it says how many it left out.
- Nothing is merged and the end rule does not run, by the watcher or by `end`, whatever `merge` says.
- When the setting changes to `fix`, the comment stays as it is. It names the review and the head it is about.
- Rejected: replying on each thread. It would send a notification per finding and mark the threads as answered.

### D8 — Instructions and model
Status: decided
- `instructions` is text the person writes once, for example how they want tests written or which kinds of finding to drop. At most 4,000 characters.
- It is placed in the prompt of every worker call for their pull requests, in `fix` and in `list`, under a heading that says whose it is, before the findings.
- It cannot widen what the worker may do. The agent's own code makes every write, `list` has only the tools it is given, and the answer is checked as before.
- It comes from the default branch, so somebody else's pull request cannot supply it.

### D9 — The daily limit
Status: decided
- `daily_jobs` is required for each repository in `[shared.repositories]`. A job is a round or a list that calls the model. Closing a crashed round and the end rule are not jobs. The file is a counter only: the pull request stays the record of what was done.
- **A job is counted at its first call of the model,** by the worker it is given. A failed token, fetch or first comment therefore uses nothing of the day. If the start cannot be written down, the model is not called.
- Each start is written to `work-starts.json` under the run lock: repository, pull request, kind and time. Entries older than 24 hours are dropped at the next write. The file is replaced by renaming a temporary one.
- At the limit a due job is not started, and the pull request's line says so. A `respond` typed on the server, a dry run included, is counted and not refused, since a person asked.
- An unreadable file is an error naming it, and no job starts until it is deleted. Without the count there is no limit on the cost, so a person decides. Reviews of the open pull requests wait and are not lost.
- A limit in money is set at the provider (D12). Slice 111 adds one here.

### D10 — In the container
Status: decided
- **A shared instance refuses to start without a worker user.** Other people's code runs there, and the architecture requires the boundary for a shared service. The order at startup stays: first the worker user is resolved, with today's refusals. Then the configuration is read, only to learn which kind it is and where the key lies. A file that cannot be read counts as one person's, and is reported where it is today. Last, the isolation is checked, now with the key file among what must be hidden, before any host call. For one person what is checked does not change, `jobs` below apart.
- The app's key and the configuration are root's. The startup check that proves the worker cannot reach root's sign-ins also covers the key file.
- **A job's directory belongs to root, and the worker cannot write to it.** Root's own git reads the index and the git configuration in it, and a worker that could edit them could make root run a command. The isolation check makes the `jobs` directory first and then covers it, as it does the state directory. Only the home inside it is the worker's.
- **In a shared instance each job gets an empty home,** made for the worker user, and `TMPDIR` names a directory inside it instead of the one the instance was started with. So one pull request's code cannot leave a file that changes how the next job behaves. A home that cannot be removed stops the job before it starts. What the worker user left in the directories that everybody may write (`/tmp` and its like) is removed before each job, by a child that runs as that user. A tool that ignores `HOME` and takes the account's home, as Java does, still keeps its files between jobs; slice 111 closes that. A job can enter its own repository's clone and no other. The price is that download caches do not last between jobs, and that only Squadron's built-in profiles can be used. An instance for one person keeps the worker's home as it is, with its sign-in and profiles.
- `[shared] model_env` names the environment variables that carry the model's sign-in. `Workspace` is given them and `Worktree.run` adds them to one command when it is asked to, and only the worker's call and the own review ask. In a shared instance `CLAUDE_CODE_OAUTH_TOKEN` is therefore not copied into the environment every command gets. For one person that stays as it is.
- The own review is the service's command, and a team turns it on with `own_review = true`. If a team could write that command, it could read the model credential.
- **What remains open:** in `fix` the worker has a shell, and the worker and the own review have the model credential in their environment. A pull request's code run by either could read it. Only people who can push to the repository can put code there. That is acceptable for one team that trusts its members, with a spending limit on the credential. It is not for several teams, and slice 111 closes it. The architecture states this exception and its condition.
- The key lies in the mounted configuration directory, and the model's variables come with `docker run --env-file`, as the model token does today. `docs/shared-instance.md` has the commands.
- A toolchain is added to the image as today (`docs/container.md`, section 8). With one team there is one image.

### D11 — What people see
Status: decided
- In a shared instance the watcher's lines gain the author and the mode, so an administrator can tell why a pull request was or was not handled. The lines of an instance for one person do not change. In a shared one:
  ```
  run (fix, for {login}): ...
  list (for {login}): ...
  no round (for {login}): {reason}
  skipped (for {login}): {reason}
  ```
- A repository without a settings file, or with an invalid one, has one line under its own key, printed when it changes.
- `findings`, `respond`, `end` and `report` work on the server as the app. `respond` follows the author's mode: a round for `fix`, a list for `list`. `end` works for `fix` only. Both refuse `off`. `findings` works for `fix` and `list`, and for `off` says that nothing is read.
- `report` on a shared instance covers the pull requests by any author opened in the last 90 days, and says so, since a repository's whole history can be more than a search returns. When even 90 days are more, it fails as today, because a part is never counted as the whole. For one person it stays complete. The share is still counted over rounds. Listed pull requests are counted on a line of their own, because there a person was meant to do the work.
- A team learns about a broken settings file from `check-settings` or from the administrator. Slice 111 reports it on GitHub.

### D12 — The model's account, and Copilot
Status: decided
- A shared instance uses an account for a service, not a person's sign-in. Which one, and why, is in `user/reference/010-reference.agent-system.md`, "Model sign-in". Only an API key is tested here.
- A second round needs Copilot to review what the first one pushed. The documentation says to turn on the repository rule that has Copilot review every push, or to set `round_limit = 1`. Asking for the review as an app is not dependable: on 20261229 the command reported success and GitHub recorded no request. `request_review` already treats that as a failure.

### D13 — What many teams will need, and what is laid now
Status: decided

Slice 111 was thought through against this design, so that it adds and does not rebuild:

| Slice 111 needs | What this slice does for it |
|---|---|
| Several jobs at once | The index and the isolated configuration, today one per instance, are one per job. |
| | One function, in `watch/attend_shared.py`, does all the work for one pull request. Two calls share only the repository's clone, the run lock and the starts file. |
| A container for each job | Every command that runs a pull request's code already goes through `Worktree.run`. That stays the only way, so 111 replaces what is behind it. |
| The model credential out of reach | It is passed per call and by name. 111 can pass an address that adds the credential instead. |
| Tokens apart | One `HostCredentials` per repository and purpose. Nothing holds a token for two. |
| A team in another organization | The installation is looked up per repository, so a second organization needs only its owner to install the app. |
| Different rules per team | Settings belong to the repository and come only from `SettingsSource`. |

What 111 still has to change: the run lock becomes one per repository, because a clone is compared before and after a job. Ending a job no longer ends every process of the worker user, which is right while one job runs and would stop a neighbor later. The poll reads less.

A test runs an instance with two repositories whose settings, tokens and authors differ, in turn, and checks that no token, setting, path or comment of one appears in the other.

## Implementation Details

### API Contracts

The service's file, `~/.config/agent-pr-responder/config.toml`:

```toml
[watch]
poll_seconds = 60

[app]
host = "<HOST>"
slug = "<APP-SLUG>"
client_id = "<APP-CLIENT-ID>"
private_key_file = "<PATH-TO-KEY>"

[shared]                          # everything here is the service's, not a team's
default_model = "<MODEL-NAME>"
model_env = ["<VARIABLE-NAME>"]
command_timeout_seconds = 1800
crashed_round_age_seconds = 14400
# The own review a team can turn on. Placeholders as today.
# own_review = ["<COMMAND>", "<ARGUMENT>"]

[shared.models."<MODEL-NAME>"]
profile = "<SQUADRON-PROFILE>"
model = "<MODEL>"
timeout_seconds = 3600

[shared.repositories."<HOST>/<OWNER>/<REPOSITORY>"]
daily_jobs = 20
```

The team's file, `.github/agent-pr-responder.toml` on the default branch:

```toml
reviewers = ["<REVIEWER-LOGIN>"]  # whose reviews are answered
round_limit = 2
checks = [["<CHECK-COMMAND>", "<ARGUMENT>"]]
# setup = ["<SETUP-COMMAND>", "<ARGUMENT>"]
# own_review = true
# request_review_from = "<REVIEWER>"   # not needed where a rule has Copilot review each push
merge_method = "squash"           # leave out, and nothing is merged here

[defaults]                        # for everyone who sets nothing
respond = "list"                  # "off", "list" or "fix"
merge = false

[people."<LOGIN>"]                # a bot's with or without [bot]
respond = "fix"
merge = true
model = "<MODEL-NAME>"
instructions = """
<How you want fixes made.>
"""
```

`request_review_from` and `request_review` mean what they do in `RepositoryConfig`.

The JSON in the list comment. `state` is `started`, `done` or `failed`:

```json
{"schema_version": 1, "state": "done", "review_id": "...", "head": "...",
 "started_at": "...", "failure": null, "left_out": 0,
 "findings": [{"thread_id": "...", "url": "...", "path": "...", "line": 1,
               "verdict": "real", "explanation": "...", "suggestion": "..."}]}
```

`work-starts.json`:

```json
[{"repository": "host/owner/name", "url": "...", "kind": "round", "started_at": "..."}]
```

### Migration Plan

- An existing configuration, round record and state directory need no change. The old `index` and `isolation/` in the state directory are left unused and can be deleted.
- `Operator` goes away where D4's table lists it. `HostPort.identify_operator` stays, for one person.
- **What the existing tests prove.** One person's behavior does not change, so no expected output, decision or host call changes. The set-up does, in every test that calls a function whose signature changes or builds what it takes. What is asserted changes in three places only: the paths of the index and the isolated configuration, which are gone after a run; `jobs` among what the isolation check asks about; and the recorded host responses, recorded again with the new fields. `GitHubHost`'s new parameter has a default, so its constructions stay.
- To move a repository to a shared instance, see D4's last point.

## Integration Points

### Provides to Other Slices

- **Slice 109:** `[app]`, the token code, matching an app as an author, and the listing of a repository's open pull requests. Its design was edited with this one: it uses `[app]`, and for a shared instance it adds a `review` table to the team's file, with whose pull requests are reviewed, and its own daily limit to the service's file. Until then such a table is an unknown key.
- **Slice 111:** what D13 lists.

### Consumes from Other Slices

- The round, the round record, the end rule and the measure keep their formats.
- Slice 105's worker user, isolation check and image.
- Slice 108's Squadron marks, now by writer or owner.

## Success Criteria

### Functional Requirements

- [x] A configuration for one person loads and behaves as before.
- [x] A shared instance handles pull requests of several authors in one repository, each by the author's own settings.
- [x] Two repositories in one instance never share a token, a setting, a path or a comment (D13).
- [x] `off` does nothing, by the watcher, `respond` or `end`. `list` posts one comment and changes nothing else. `fix` runs rounds.
- [x] A new review edits the list comment. A failed or killed list is not repeated for the same review.
- [x] A passing pull request is merged to the default branch when the team's `merge_method` is set and `merge` is true for its author, and otherwise recorded as ready.
- [x] A change of the settings file on the default branch applies from the next poll. One in a pull request does not.
- [x] A person's instructions and model are used for their pull requests only.
- [ ] Replies, records, commits, pushes and merges carry the app's name. (Tests show it for replies, records and commits; pushes and merges need a real app, step 6.)
- [x] No job starts beyond `daily_jobs` in 24 hours, also after a restart.
- [x] `check-settings` accepts `docs/team-settings.example.toml`, a file with real values, and names the key in a wrong one.

### Technical Requirements

- [x] `ruff format --check`, `ruff check`, strict `pyright` and `pytest` pass.
- [x] No key, token or model credential appears in a command line, a log line, an error or a comment. A test checks each.
- [x] In a shared instance the setup and check commands see neither the names in `model_env` nor `GH_TOKEN`, and the worker does not see `GH_TOKEN`. A container test checks it.
- [x] Only the worker module imports Squadron in `src/`.
- [x] `docs/shared-instance.md` covers the app and its permissions, the model account, the server, and moving a repository, and says that the instance is for one team whose members trust each other until slice 111 (D10). `docs/team-settings.md` is one page a teammate can read, with `docs/team-settings.example.toml` beside it. `docs/list-with-your-agent.md` has the saved prompt.

### Integration Requirements

- [x] The architecture and slice 109's design say what this slice changes (edited with this design).
- [x] `docs/container.md` says where a shared instance differs from it.
- [x] The recorded host responses are recorded again with the new fields.
- [x] `report` on a shared instance counts the app's round records on every author's pull requests.
- [x] The container tests cover the job's home, the key file and the refusal without a worker user.

### Verification Walkthrough

**Run on 20261231: steps 1 to 3.** Steps 4 to 9 wait for a real app.

The agent runs every step. Steps 4 to 8 need a real app's key and a model credential for it, which is `BLOCKED` on credentials only the Project Manager can supply. Until then the tests cover them with a generated key and recorded answers, and their criteria stay open. `{name}` is `{login}/review-agent-scratch`, where `{login}` is the output of `gh api user --jq .login` (stop if it is empty), and `{scratch}` is a new temporary directory. Before the first change, save the output of `agent-pr-responder findings` for a scratch pull request there.

1. **Build and checks.**
   ```bash
   uv run ruff format --check . && uv run ruff check . && uv run pyright && uv run pytest
   ```
   Every command exits 0. With the configuration of one person, `agent-pr-responder findings` on that pull request prints the saved output.

   Result: every command exits 0, 1518 tests pass and 38 container tests are skipped here. `findings` on three pull requests, `watch --once --dry-run` and `report` print the same on `main` and on the branch.

2. **The settings file.**
   ```bash
   uv run agent-pr-responder check-settings docs/team-settings.example.toml
   sed 's/^respond = "list"/respond = "lst"/' docs/team-settings.example.toml > {scratch}/wrong.toml
   uv run agent-pr-responder check-settings {scratch}/wrong.toml
   ```
   The first exits 0. The second names `defaults.respond` and its allowed values and exits 1.

   Result: as written. The second prints `defaults.respond: Input should be 'off', 'list' or 'fix'`.

3. **The container.**
   ```bash
   docker build --target test -t agent-pr-responder-test . && docker run --rm agent-pr-responder-test
   ```
   The container tests pass, including the ones D10 adds. Outside a container, `HOME={scratch}/home uv run agent-pr-responder watch --once`, with a shared configuration in that home, is refused for having no worker user.

   Result: 38 container tests pass, none skipped, on a GitHub runner, because Docker does not answer on the development machine. The refusal is as written and exits 1.

4. **Set up the instance** with `docs/shared-instance.md`: the key, the model's variables, and `{name}` with `daily_jobs = 20`. Add the settings file to `{name}` through a pull request there and merge it: `reviewers = ["github-actions"]`, whose reviews the scratch repository's `review.yml` workflow posts (used since slice 102), `respond = "list"` under `[defaults]`, `round_limit = 2`, and the checks of its `checks.yml`.

5. **List.** Open a pull request there with a mistake, wait for the workflow's review, and run `watch --once`. One comment by the app holds the finding, `gh pr view <number> -R {name} --comments` prints it, the thread is still open, and the branch has not moved. Push a commit, wait for the next review, and run `watch --once` twice: the first edits the same comment and the second does nothing.

6. **Fix and merge.** Merge a change of the settings file that gives `{login}` `respond = "fix"` and `merge = true`, with `merge_method = "squash"`. Run `watch --once` until the pull request's line says `merged`. The commit, the replies and the merge carry the app's name.

7. **Merging turned off by one person.** Merge a change that sets `merge = true` under `[defaults]` and `merge = false` for `{login}`, and open another pull request. It ends as `ready` and is not merged.

8. **The limit.** Set `daily_jobs = 1` in the service's file and open another pull request. `watch --once` prints the limit as the reason and starts nothing.

9. **On a GitHub Enterprise host,** when the instance reaches one: the token calls against `https://api.<HOST>`, the commit's link to the app, and whether Copilot reviews a push by the app.

### Test Cases

Configuration:
- `[repositories]` and `[shared]` together, or neither → error.
- `[shared]` without `[app]`, a `default_model` that is not in `[shared.models]`, a repository on another host, or `daily_jobs = 0` → error naming the key.
- `[shared]` with no worker user → refuses to start.
- A name in `model_env` that is not set → error at startup.
- A key file readable by others → error.
- `[app]` or `model_env` changes while the watcher runs → the poll fails and says to restart.

The settings file:
- Only `reviewers` → valid. Everyone gets `list`, no merging, the service's default model.
- `respond = "fix"` for one person and no `checks` or no `round_limit` → error.
- `merge = true` without `merge_method` → error. `merge_method` with nobody merging, and `checks` with nobody on `fix` → valid.
- `own_review = true` where the service has no command → the repository fails like an invalid file.
- `reviewers = ["name[bot]"]` → matches the author `name`. `[people."name[bot]"]` and `[people.name]` together → error.
- `[people.Alice]` and an author `alice` → matches. `[people.Alice]` and `[people.alice]` → error.
- A person sets only `model` → `respond` and `merge` come from `[defaults]`.
- `[defaults]` merges and a person sets `merge = false` → not merged.
- A model that is not offered → that author's pull requests fail. Others go on.
- The file is missing → one line, the poll does not fail. It is invalid → the poll fails. Other repositories go on.
- A pull request changes the file → the old rules apply to it.
- `instructions` longer than 4,000 characters → error.

Roles:
- A user whose login equals the app's slug wrote a round record → ignored.
- The owner replied last on a finding's thread → answered, left alone.
- A third person replied last → not answered, and their text does not reach the worker.
- A pull request by a bot → `off`. The same bot named in `[people]` → its settings.
- A pull request from a fork → skipped.
- A shared pull request with a null `viewerPermission` → a round runs. For one person → refused, as today.
- The owner's own instance wrote a round record → skipped, with that reason. The comment is deleted → handled from the next poll.
- The writer's record from an earlier poll → found, though `viewer` names the app with `[bot]`.
- A pull request by a deleted account → `off`.

List:
- No unanswered finding and no earlier comment → nothing posted, no model call.
- No unanswered finding and an earlier comment → it says nothing is left.
- A second review → the same comment is edited, and there is still one.
- The first write of the comment fails → no model call, nothing counted, tried again on the next poll.
- The start cannot be counted after the first write → the comment is put back, no model call, and the review is due again.
- The settings change from `fix` to `list` between the poll's decision and the round → the round is refused.
- The run is killed after the first write → not judged again. After the crashed age the comment says it failed.
- The answer is not valid twice → the comment says so.
- An explanation holding a marker or a closing code fence → rendered as text, and the comment still parses.
- The setting changes from `fix` to `list` during a started round → the round is closed as crashed after its age, and the list goes on.
- The setting changes from `fix` to `list` after the last round finished → no end rule, nothing merged, and `end` refuses.
- The setting changes from `list` to `fix` → a round is due for the latest review.
- The setting changes from `fix` to `off` during a started round → the record stays as it is until the setting changes again. `end` refuses. (An `off` pull request is not read, so this is the one case where a crashed round is not closed.)
- More text than a comment can hold → shortened as D7 says.

The app:
- `viewer` answers another name than `{slug}[bot]` → refuses to start.
- A token about to end before a push → a new one is made first.
- The app is not installed on the repository, or lacks a permission → error saying which.
- GitHub answers 502 to a token request, the connection drops, or no answer comes in 60 seconds → logged, no start counted, the watcher goes on.
- A new token is refused in the middle of a round → the round is handed to a person once GitHub can be written to, and otherwise closed later as crashed.
- A failure in each call that holds a key, a token or a model credential → none of them in the error, the log or the comment.
- A check, the worker's last message or `gh`'s stderr prints a token or a model credential → it is replaced in the report, the log and the comment.
- A token answer that is not JSON, or has no token or end time → the repository fails for this poll.
- `gh` and git calls of root in a shared instance → no name of `model_env` in their environment.

The container:
- The worker tries to write its job's git configuration, index or `gh` directory → refused.
- A file the last job left in its home, or in `TMPDIR` → not there in the next.
- An instance for one person with its model sign-in in the worker's volume → works as before.

The limit:
- The starts file is missing → the count is zero, and a job runs. It is not valid JSON → error, no job, the end rule still applies.
- The starts file cannot be written → the model is not called.
- A start older than 24 hours → not counted. A restart → the others still are.
- The limit is reached and a crashed round is found → it is closed.
- The limit is reached and a person types `respond` → it runs and is counted.

Found by the code review (20261231):
- The limit is reached and a due review left nothing to answer → its round is recorded, since that calls no model.
- The fetch before a list fails → nothing is written, and the review stays due.
- `end` on a pull request that its owner's own instance has begun → refused.
- Code of one repository reads another repository's clone, or `work-starts.json` → refused.

## Risk Assessment

### Technical Risks

- **Other people's code runs on the server.** During its own job it can read that repository's checkout and, in `fix`, the model credential. It cannot read a GitHub token.
- **Replacing the operator touches most of the loop.** A role mixed up could let the wrong person's comment reach the worker.
- **Copilot may not review what the app pushes.** Then the second round never comes.
- **One instance is one point of failure.** While it is down, pull requests wait for a person, as they would without it.

### Mitigation Strategies

- The worker's second user, an empty home for each job, a spending limit on the model account, and slice 111 before a second team.
- The roles are the first step, made with one person's behavior unchanged, so the expected results of the existing tests prove it before anything shared exists.
- `round_limit = 1` works without a second review.

## Implementation Notes

### Development Approach

**The base (steps 1 to 3).** Nothing in it is visible to one person, and the existing tests must still expect the same results after each step. These are the parts that would hurt to change later.

1. `Participants` through the loop.
2. `HostCredentials`, one job directory per pull request, the commit identity and extra variables per call.
3. `SettingsSource` and `instance.py`, with the answer for one person. The test with two repositories (D13) starts here, with stand-ins.

**The shared instance (steps 4 to 9).**

4. The app: `[app]`, tokens, matching an app as an author.
5. `[shared]`, the settings file, `resolve_settings`, `check-settings`, instructions and the model choice.
6. The container: the refusal without a worker user, the job's home, `model_env`, the startup checks.
7. The shared pass: the daily limit, rounds and merging on everyone's pull requests. Only now does other people's code run.
8. The `list` mode.
9. The report, the documentation and the walkthrough.

After step 7 the instance is useful to people who want fixes. Relative effort: 5/5.

### Special Considerations

- `GH_TOKEN` applies to github.com and to every `ghe.com` host, so it is set only for calls to the app's host.
- A push that changes a file under `.github/workflows/` needs a permission the app is not given. GitHub refuses it, and the round is handed to a person.
- Tests never sign with a real key. They generate one.
