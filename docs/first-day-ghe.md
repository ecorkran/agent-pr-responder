---
docType: guide
project: agent-pr-responder
dateCreated: 20261207
dateUpdated: 20261231
status: complete
---

# First day on a GitHub Enterprise host

agent-pr-responder was built against github.com. Steps 1 to 8, without merging, first passed on a GitHub Enterprise Cloud host on 20261231. This is the order to prove it on yours (`*.ghe.com`), one person, under their own login. Each step uses one more kind of call than the one before, so the first failure names what to fix. Stop at a failure and keep its full error text.

`<HOST>`, `<OWNER>`, `<REPO>` and `<PR-URL>` stand for your own values. Pick a pull request you opened that has unresolved Copilot review threads.

## 1. Install

If you only want to run it, install it as the [README](../README.md) says and go to step 2.

To keep a copy on your own host that you can change, make an empty repository there, then:

```
git clone https://github.com/ecorkran/agent-pr-responder.git
cd agent-pr-responder
git remote rename origin upstream
git remote add origin <YOUR-REPOSITORY-URL>
git push -u origin main
uv tool install --force .
agent-pr-responder --help
```

The help must list `findings`, `respond`, `end`, `report` and `watch`.

To bring in later versions:

```
git checkout main && git pull
git fetch upstream && git merge upstream/main
git push
uv tool install --force .
```

If your `main` takes changes only through pull requests, merge the update with a merge commit. A squash makes later updates conflict. Keep your own settings in the configuration file, which is outside the repository.

## 2. Sign in

```
gh auth login --hostname <HOST>
gh auth status --hostname <HOST>
gh api --hostname <HOST> graphql -f query='{viewer{login}}'
```

`gh --version` must say 2.88 or later if you will set `request_review_from = "@copilot"`: older versions cannot ask Copilot for a review. A Linux distribution's own package can be older; GitHub's package source has the current one.

The last line above must print your login. Every read the tool makes is this call with a different query. The worker also needs a model sign-in that the Squadron profile in your configuration can use; `sq review code` working on this machine shows that it has one.

## 3. Find the reviewer's login

```
gh pr view <PR-URL> --json reviews --jq '.reviews[].author.login'
```

The login on Copilot's reviews goes in `reviewers`. Do not assume it matches github.com's. On the one `ghe.com` host tried so far (20261231) it does.

## 4. Configure

Copy `docs/work-config.example.toml` to `~/.config/agent-pr-responder/config.toml` and replace every `<...>` value. Start with no top-level `merge_method`, so nothing can merge until step 8.

## 5. Read only

```
agent-pr-responder findings <PR-URL>
```

It must print you as the operator and every unresolved Copilot thread. It writes nothing. Zero findings on a pull request that has open Copilot threads means the `reviewers` login is wrong.

## 6. Judge and fix, writing nothing to the host

```
agent-pr-responder respond <PR-URL> --dry-run
```

This clones the repository, runs `setup`, the worker, the own review and the checks, and prints the verdicts, the replies and the change. This is the step that says whether the tool is worth having: read the output as if you had to sign it.

## 7. One real round

```
agent-pr-responder respond <PR-URL>
```

It commits, pushes without force, replies on every thread, resolves the fixed and rejected ones, and requests a re-review where the branch rules do not already cause one. Calls first used here, and so most likely to differ on the host:

- the push over the clone's remote
- replying on a thread and resolving it
- reading the branch rules (`gh api --hostname <HOST> repos/<OWNER>/<REPO>/rules/branches/<BRANCH>`)
- `gh pr edit --add-reviewer @copilot`, used only when `request_review_from = "@copilot"` is set and no rule has Copilot review each push. Asking for a first review this way worked on a `ghe.com` host on 20261231

If Copilot does not review the new push, set `request_review_from` in the section and run the next round.

## 8. The end rule

```
agent-pr-responder end <PR-URL> --dry-run
```

A review counts only once a round has recorded it, a clean one too. If this says `round 1 waits for a review` and the review is already there, run `agent-pr-responder respond <PR-URL>` once more: with nothing to answer it only updates the round record. `watch` does that by itself.

After the last round's review it says whether the pull request would pass or go to a person, and why. To let the agent merge, add the top-level `merge_method` and run `end` without `--dry-run` on one pull request you are willing to see merged.

## 9. Unattended

```
agent-pr-responder watch --once --dry-run
agent-pr-responder watch
```

The first prints each decision for your open pull requests in the configured repositories and runs nothing. The second is the product. `docs/container.md` runs it in a container, with the worker as a second user that cannot read your sign-ins.

## 10. The measure

```
agent-pr-responder report
```

The share of reviewed pull requests that reached a person. This is the number to bring to the team.
