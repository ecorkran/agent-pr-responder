---
docType: changelog
scope: project-wide
---

# Changelog
All notable changes to agent-pr-responder are documented in this file. Entries should be concise, ideally 1-2 lines. Changes not yet tagged accumulate in [Unreleased].

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Added
- Package scaffold: `agent-pr-responder` console script, uv lock, ruff and strict pyright, MIT licence.
- `agent-pr-responder findings <pull-request-url>`: prints the operator, the round record and every finding of a pull request, read through `gh api graphql`; writes nothing to the host.
- Per-repository configuration at `~/.config/agent-pr-responder/config.toml` with a `reviewers` key; unconfigured repositories are refused before any host call.
- Round-record format (marker, model, render, parse, find) for later slices to write.
- `agent-pr-responder respond <pull-request-url> --dry-run`: refuses pull requests it may not act on, has a model judge and fix every finding in an isolated worktree, runs the setup command, own review and checks, and prints the verdicts, replies, change and what a real round would write. Writes nothing to the host.
- Configuration keys `round_limit`, `setup`, `checks`, `own_review`, `command_timeout_seconds` and the `worker` table; a slice 100 section no longer loads until they are added.
- `squadron-ai` 0.24.38 as a dependency, used only by the worker child process.
- `agent-pr-responder respond <pull-request-url>` writes the round: the round record, a commit pushed without force, a reply on every finding's thread, resolves for fixed and rejected findings, a review request when one is needed (confirmed on the pull request's timeline), and the round as finished or handed to a person. A failure after the round starts is recorded as a hand-off.
- A started round older than `crashed_round_age_seconds` is closed as handed to a person; a review that left nothing to answer is recorded as a finished round.
- Configuration keys `crashed_round_age_seconds` (required: a slice 101 section no longer loads without it), `request_review_from` and `request_review`.
- `agent-pr-responder watch` (`--once`, `--dry-run`): polls the operator's open pull requests in the configured repositories and runs rounds, one at a time, when a review is due. After a round handed to a person it runs no more on that pull request until a `respond` by hand finishes one. `SIGINT` and `SIGTERM` stop it with exit code 130.
- Configuration table `[watch]` with `poll_seconds`, needed only by `watch`.
- `agent-pr-responder end <pull-request-url>` (`--dry-run`): applies the end rule to one pull request, which waits, passes (records `ready`, or merges when `merge_method` is set) or is handed to a person, and writes the outcome into the round record.
- `agent-pr-responder report`: the share of reviewed pull requests that reached a person (handed or ended outside), with the hand-offs and their reasons.
- Configuration key `merge_method` (`merge`, `squash` or `rebase`): a pull request that passes the end rule is merged once; without it the outcome is `ready`.
- The watcher applies the end rule on every poll that runs no round (`end:`, `would end:` and `waiting:` lines), and an unattended round is refused after an outcome.
- A container image (`Dockerfile`, four stages: `build`, `base`, `test`, `runtime`) for one agent-pr-responder per person, with `docs/container.md` on building, mounting, signing in, running, updating and what the worker user can reach. In it agent-pr-responder runs as root and the worker as an unprivileged `worker` user (`AGENT_PR_RESPONDER_WORKER_USER`, refused when half set up); `CommandRunner.run` gains `run_as`, and the worktree is handed to the worker user.
- A startup check in `respond` and `watch` that the worker user cannot read or enter the sign-ins, the configuration or the home directory, and cannot write the state directory; a failure is an `error:` line naming the path, before any host call.
- The worker user's processes are ended (group kill, then every process of that user) at the start and the end of every run, so nothing the worker leaves behind outlives the round.
- A review posted by `sq review pr --post --inline` under the operator's login is answered like an allowed reviewer's: its threads are findings (marked `[squadron]`) and it starts one round.
- One shared instance for a team, signed in as a GitHub App (`[app]` and `[shared]` in the configuration): it answers the reviews on everyone's pull requests in the listed repositories, and its comments and commits carry its own name. It needs the container's worker user. See `docs/shared-instance.md`. Not yet tried with a real app.
- A settings file in each repository, `.github/agent-pr-responder.toml`, where each person chooses `respond = "off"`, `"list"` or `"fix"`, whether to merge, a model and standing instructions. See `docs/team-settings.md`.
- The `list` mode: one comment with the real findings, and no other change. `docs/list-with-your-agent.md` has a prompt that lets your own agent fix them.
- `agent-pr-responder check-settings <file>` checks a repository's settings file.
- `daily_jobs`: how many rounds and lists may start per repository in 24 hours.
- A round that may ask Copilot for a review first checks that `gh` is 2.88 or later. An older one is an error before anything is written, instead of a hand-off after the push.

### Changed
- The commit of a round starts with `fix:`, as in `fix: address review findings (agent-pr-responder round 1)`.
- Renamed from `agent-review` to `agent-pr-responder`: the package, the command, `~/.config/agent-pr-responder`, `~/.local/state/agent-pr-responder` and `AGENT_PR_RESPONDER_WORKER_USER`. An existing configuration must be moved by hand, and a container or `watch` started under the old name must be stopped first, or two agents answer the same pull requests. Round records written under the old name are still read.
- `squadron-ai` pinned to 0.26.17 (was 0.24.38). On macOS and on Linux 6.12 or later, the worker can stop only processes it started, and cannot use `sudo`; elsewhere it logs one warning.
- The git index and the worker's isolated `gh` and git configuration are one set for each pull request, under `jobs/` in the state directory, removed after every run. The old `index` and `isolation/` there are unused and can be deleted. The startup check covers `jobs/` too.
- Command runner: working directory, stdin text, and the child's process group killed however a command ends.
- `respond` takes the run lock before any host call; a real round also needs `user.name` and `user.email` in git's global configuration. `HOME` must be set.
- Git calls on a worktree name their repository and build the index afresh, so a worker that rewrites `.git`, `commondir` or the index cannot change what is committed.
- `reviewers` may be an empty list, for a repository only Squadron reviews.

### Fixed
- A repository whose section sets `merge_method = "none"` no longer gets the sentence on how to turn merging on in its ready lines.
- A worktree holding directories made read-only is now removed: the owner's permissions are restored and the removal is retried.
