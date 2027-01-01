# agent-pr-responder

An agent that answers code reviews on your pull requests.

When Copilot or another AI reviewer comments on a pull request, agent-pr-responder reads every finding and decides whether it is real. It fixes the real ones, runs your checks, pushes, and replies on each thread with what it changed or why the finding does not hold. After a set number of rounds it stops, and either marks the pull request ready or hands it to you with the reason.

It does not write reviews. It answers the ones something else wrote.

**Status: early.** It works on github.com and has been used on test pull requests there. Its first rounds on a GitHub Enterprise Cloud host have passed, without merging. It is not on PyPI.

## What it will and won't do

These are the rules when you run it for yourself. [For a team](docs/shared-instance.md), each person chooses what happens to their own pull requests.

- **It acts only on pull requests you opened,** in repositories you list, and only on reviews by the logins you name. The exception is a [Squadron](https://github.com/ecorkran/squadron) review posted under your own login, which it always answers. It refuses pull requests from forks.
- **It never merges unless you turn that on.** Without `merge_method`, a pull request that passes is only recorded as ready.
- **It never force-pushes.**
- **It stops** after `round_limit` rounds. It also stops when a finding needs a person, a check fails, or someone else pushed.
- **It writes as you,** with your `gh` sign-in and your git identity.
- **The model can read what you can read.** It works in a separate checkout, but on a plain machine it runs as your user. [Running it in a container](docs/container.md) keeps your GitHub sign-in out of its reach.

## Install

You need Python 3.12 or later, [uv](https://docs.astral.sh/uv/), git with `user.name` and `user.email` set, the [GitHub CLI](https://cli.github.com/) signed in (2.88 or later if the agent is to ask Copilot for reviews), and a Claude sign-in. Claude is the only model provider supported for this today.

```bash
uv tool install git+https://github.com/ecorkran/agent-pr-responder
agent-pr-responder --help
```

## Configure

Create `~/.config/agent-pr-responder/config.toml`:

```toml
[watch]
poll_seconds = 60

[repositories."github.com/OWNER/REPOSITORY"]
reviewers = ["copilot-pull-request-reviewer"]  # whose reviews to answer
round_limit = 2
checks = [["uv", "run", "pytest"]]             # each must pass before a push
crashed_round_age_seconds = 14400
command_timeout_seconds = 1800

[repositories."github.com/OWNER/REPOSITORY".worker]
profile = "sdk"                                # signs in with your Claude login
model = "claude-sonnet-5-5"
timeout_seconds = 3600
```

To find a reviewer's login, run `gh pr view <url> --json reviews --jq '.reviews[].author.login'` on a pull request it has reviewed. [docs/work-config.example.toml](docs/work-config.example.toml) shows the optional keys: a setup command, a review of its own changes before the push, asking for a re-review, and merging.

## Use

Start with the commands that write nothing to GitHub:

```bash
agent-pr-responder findings <pull-request-url>           # list the findings
agent-pr-responder respond <pull-request-url> --dry-run  # judge and fix, print the result
```

Then let it act:

```bash
agent-pr-responder respond <pull-request-url>  # one round on one pull request
agent-pr-responder watch                       # keep watching, run rounds as reviews arrive
agent-pr-responder report                      # how many pull requests still needed a person
```

The state of each pull request is kept in one comment on it, so the agent knows where it was after a restart.

## More

- [Running it in a container](docs/container.md)
- [One instance for a team](docs/shared-instance.md), as a GitHub App. New, and not yet tried with a real app
- [Settings for you and your team](docs/team-settings.md), the page for teammates
- [First day on a GitHub Enterprise host](docs/first-day-ghe.md)
- [Changelog](CHANGELOG.md)

**Planned:** keeping several teams apart on one shared instance.

## Development

```bash
uv sync
uv run ruff format --check . && uv run ruff check . && uv run pyright && uv run pytest
```

## License

[MIT](LICENSE)
