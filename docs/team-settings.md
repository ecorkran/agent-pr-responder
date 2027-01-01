---
docType: guide
project: agent-pr-responder
slice: one-shared-instance-as-a-github-app
dateCreated: 20261231
dateUpdated: 20261231
status: complete
---

# Settings for you and your team

Your team's agent-pr-responder reads the AI reviews on your pull requests. **You choose what it does with yours.** You install nothing.

| `respond` | What happens when a review arrives on a pull request you opened |
|---|---|
| `"list"` | It checks each finding and posts one comment with the real ones. It changes nothing. This is the default. |
| `"fix"` | It fixes the real findings, runs the team's checks, pushes to your branch, and replies on each thread. |
| `"off"` | Nothing. |

## Change your settings

The settings are in `.github/agent-pr-responder.toml` in your repository. Add a table with your GitHub login, open a pull request, and merge it. After the merge they apply the next time the agent looks, usually within a minute or so.

```toml
[people.YOUR-LOGIN]
respond = "fix"
```

Everything else is optional:

```toml
[people.YOUR-LOGIN]
respond = "fix"
merge = true
model = "MODEL-NAME"
instructions = """
Write the failing test before the fix.
Leave findings about naming to me.
"""
```

- **`merge`**: with `true`, a pull request that passed is merged for you. This works only where the team has set `merge_method`. With `false`, it is marked as ready and you merge it.
- **`model`**: one of the names your administrator offers. Leave it out for the usual one.
- **`instructions`**: what you want it to know, up to 4,000 characters. It applies to your pull requests only.

What you leave out comes from the team's `[defaults]`.

## Good to know

- With `"fix"` it writes under its own name, not yours. Its commits are on your branch, so pull before you continue.
- It stops after `round_limit` rounds, or when it needs you: a finding only a person can decide, a check it cannot make pass, or a push by somebody else. The reason is in its comment on the pull request. From there the pull request is yours.
- If you have dealt with a finding, reply on its thread. The agent leaves answered threads alone.
- With `"list"`, your own coding agent can do the fixing. [Here is a prompt for it](list-with-your-agent.md).
- Changing `"list"` to `"fix"` also starts on the latest review of the pull requests you have open.
- A repository has a daily limit. When it is reached, reviews wait until the next day.

## For whoever sets up the file

[team-settings.example.toml](team-settings.example.toml) is a complete file with every key. `reviewers` is always needed. `checks` and `round_limit` are needed as soon as somebody uses `"fix"`. Where agent-pr-responder is installed, this checks a file before you merge it:

```bash
agent-pr-responder check-settings .github/agent-pr-responder.toml
```

**Git LFS:** files kept in LFS are not downloaded. The checks see the small pointer files in their place, so leave out checks that need the real files.
