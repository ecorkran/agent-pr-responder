---
docType: slice-design
slice: start-squadron-reviews
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies: [103, 104, 105, 108, 110]
interfaces: []
dateCreated: 20261229
dateUpdated: 20261229
status: not_started
---

# Slice Design: start-squadron-reviews

## Overview

Today a person runs `sq review pr` by hand, and agent-pr-responder answers what it finds. This slice makes the watcher start those reviews. It runs `sq review pr <url> --post --inline --judge` on each covered pull request whose current head has not been reviewed yet.

It adds the three things the Project Manager asked for (20261229): reviewing and fixing are separate settings for each repository, a repository says whose pull requests are reviewed, and the review can be posted by a GitHub App instead of by the signed-in person. It also closes issue 1: a review that finds nothing now counts, so the pull request no longer waits for a person.

**This slice comes after slice 110** (PM, 20261229), which builds the app's sign-in (its D5), the matching of an app as an author (its D4) and the listing of a repository's open pull requests. In a shared instance the team's settings file holds `authors`, and the service's file holds `daily_limit`, `timeout_seconds` and the models, because those cost money. Where this document says "the operator", slice 110's writer and owner apply. The parts below that slice 110 builds are marked.

Strategic context: `user/architecture/100-arch.review-loop.md` and `user/reference/010-reference.agent-system.md`.

## Value

- **Nobody starts a review by hand,** neither the first one nor the one after a round that pushed.
- **Reviews without fixes.** A repository can have every pull request reviewed while agent-pr-responder never changes its code. A team can use this without installing anything.
- **The tool has its own name on the host,** so its comments are not mistaken for the person's.

## Technical Scope

**Included:**

- A `review` table and a `fix` key in a repository's section.
- Listing a repository's open pull requests, and deciding which need a review now.
- Running Squadron in a throwaway clone, with a daily limit and a memory of failed reviews.
- Reading Squadron's summary comment: which head was reviewed, how it came out, and which findings have no thread.
- A command, `agent-pr-responder review <pr>`, that runs one review by hand.
- Counting a review that opened no thread (issue 1).
- Posting as a GitHub App, with slice 110's sign-in.
- Reviews in the container, as the worker user, with an app's token only.

**Excluded:**

- Fixing pull requests the operator did not open.
- Asking for a review with a label or a comment.
- Settings read from the repository itself, several reviews at once, webhooks. They belong to organization-wide use.
- Reviewing pull requests from forks.
- Opening, approving or merging anything as the app. Rounds keep using the signed-in person.

## Dependencies

### Prerequisites

- Slices 103, 104, 105, 108 and 110.
- **A Squadron release that works with an app's token (D9).** Only the app part needs it. Everything else works with `squadron-ai==0.26.10`, already pinned.

### Interfaces Required

- `HostPort`, `GitHubHost`, `Workspace.run_lock`, `refresh_clone`, `give_tree`, `end_worker_processes`, `CommandRunner`.
- `answered_review`, `select_findings`, `run_round`, `check_unattended_round`, `decide_end`, `Watcher`.
- Squadron's `docs/PR-MARKERS.md`, sections 1, 3 and 4 as well as 2.

## Architecture

### Component Structure

| Module | Change |
|---|---|
| `config/review_config.py`, `config/split_sections.py` (both new), `config/config.py`, `config/load.py`, `team_settings/` | The `review` table and the `fix` key (D1, D2). The `[app]` table is slice 110's. `RepositoryConfig` does not change. |
| `squadron_marker.py` | Also returns the marker's `sha`. |
| `squadron_summary.py` (new) | Reads the summary comment (D5). No I/O. |
| `poster.py` (new) | The login and kind that posts a repository's reviews, and whether an author is it (D7). |
| `review_start/` (new package) | `decide_review_start.py` (D3, no I/O), `review_attempts.py` (D4), `run_squadron_review.py` and `review_env.py` (D6, D10), `start_reviews.py` (the pass over the repositories). |
| `workspace/review_checkout.py` (new), `workspace/workspace.py`, `workspace/refresh_clone.py` | `Workspace.open_review_checkout`, beside `open_worktree`: the base branch, the throwaway clone, the worker user's processes (D6, D10). `refresh_clone` takes the environment its network calls use. |
| `host/credentials.py`, `host/app_token.py` | Slice 110's. One more set of permissions, for a review (D8). |
| `host/github_queries.py`, `host/github_mapping.py`, the response models, `host/port/` | `updatedAt` on comments. The listing of a repository's open pull requests, and whether an author is a bot, are slice 110's (`read_open_pull_requests`). |
| `review_state.py`, `round_context.py` | `RoundContext` gains `poster` and `summary`. The poster comes from the repository's `review` table and `[app]`, which `read_round_context` has just loaded with the rest of the file. The summary comes from the comments it already reads. |
| `round/answered_review.py`, `findings/select.py`, `round/run_round.py`, `watch/decide_watch.py` | The poster counts where the operator did for Squadron's marks. The summary can be the answered review (D5, D7). |
| `end/decide_end.py` | One new row (D5). It already gets the context, so `end_pull_request.py` does not change. |
| `watch/watcher.py`, `watch/line_labels.py`, `cli.py` | The review pass, its lines, and the `review` command. The printed-line memory is keyed by pull request and kind of line. |

New fields on `RoundContext`, `SubmittedReview`, `PullRequestComment` and `ThreadComment` have defaults (the operator as poster, no summary, a user as author), so existing constructions stay valid. The response models require theirs. `Watcher` keeps its one host for rounds and is given a function that returns the host for a repository's reviews.

The review pass uses slice 110's `read_repository_pull_requests`, because `list_pull_requests` searches by one author and returns no head, draft state or author.

### Data Flow

One poll of the watcher has two passes.

**1. Reviews,** for each repository with a `review` table, in key order:

1. List its open pull requests, oldest first: URL, author and type, draft, from a fork, head, base branch.
2. For each covered one (D2), read its comments, find Squadron's summary, and decide (D3). Where agent-pr-responder also fixes the pull request, the round record is read from the same comments.
3. For the first one that is due, take the run lock, get the credential, refresh agent-pr-responder's clone and make the throwaway one. Then write the attempt down (D4) and run Squadron.
4. Remove the throwaway clone and read the comments again. The review succeeded when the summary now names a head it did not name before.

Nothing is counted against a pull request until step 3 has written the attempt. A lock held by a run by hand, a failed token or a head that moved is logged, marks the poll failed, and is tried again on the next poll.

**A poll runs at most one review,** so rounds never wait behind more than one, and turning the setting on does not hold them up for hours. The next poll takes the next one.

**2. Rounds,** as today, for repositories where fixing is on, and only on pull requests the operator opened. A review posted in pass 1 is answered in the same poll. One round answers every unanswered finding on that pull request, whichever reviewer started it.

Reviews come first so that a Copilot review and a Squadron review of the same head are answered in one round where possible.

For the operator's own pull request with both settings on, the whole path is: opened → reviewed → round 1 fixes and pushes → new head reviewed → nothing found → round 2 recorded with nothing to do → end rule merges it or marks it ready.

### State Management

The host stays the record of what was reviewed: Squadron's reviewed marker names the head. In the state directory:

| Path | Holds | If it is lost |
|---|---|---|
| `review-attempts.json` | Review starts of the last 24 hours | A review may be repeated, and the day's count starts again |
| `review/clone`, `review/home` | The throwaway clone, and the container's empty home | Nothing. Both are removed before and after each review, so what a killed run left goes at the next one |

## Technical Decisions

### D1 — Reviewing and fixing are separate settings
Status: decided
- **Reviewing** is on when a section has a `review` table, and off without one, because a review spends model usage.
- **Fixing** is the rest of the section, as today. `fix = false` turns it off. Without the key it is on, which is what a section has always meant, so every existing file keeps working.
- With `fix = false` every key of today's section may be left out. One that is there is not used, so a person can turn fixing off for a while without deleting anything. A name that is not a key is still an error.
- A section with `fix = false` and no `review` table is an error, because it does nothing.
- **When the file is loaded it is split in two.** `split_sections` works on the raw tables, before the top-level `merge_method` is handed down. It takes `review` and `fix` out of each section. `Config.repositories` keeps holding only the sections with fixing on, as `RepositoryConfig`. A new `Config.reviews` holds the review tables by the same keys, as `ReviewConfig`. A section with `fix = false` needs no model: its other names are checked against `RepositoryConfig`'s fields, and its key is kept in `Config.fixing_off` for the message below. So the round pass, the end rule and `report` never see a review-only repository, and need no change for it.
- `respond`, `end` and `findings` on a repository with `fix = false` say that fixing is off there and exit 1.
- An error in a review table names the key as the person wrote it: `repositories."host/owner/name".review.daily_limit`.
- Rejected: optional keys in `RepositoryConfig`, or a section type holding both. Either changes every module that reads a section.

### D2 — Whose pull requests are reviewed
Status: decided
- `review.authors` is required and is one of:
  - `"me"`: the signed-in person's.
  - `"everyone"`: every pull request opened by a person, not by a bot.
  - a list of logins. A bot can be named here.
- **Drafts are not reviewed.** Marking one ready makes it due on the next poll.
- **Forks are not reviewed,** whatever the setting. Pushing a branch to the repository itself takes write access, so `"everyone"` means code from people who already have it. That is why no permission is looked up.
- Bots are left out of `"everyone"` because dependency updates can arrive in bulk.

### D3 — When a review is due
Status: decided

The first row that holds decides:

| # | Condition | Result |
|---|---|---|
| 1 | Draft, fork, or author not covered | No |
| 2 | The poster's summary names the current head | No, it is reviewed |
| 3 | agent-pr-responder fixes this pull request, and its round record is unreadable, or its last round is started, was handed to a person or has an outcome, or the round limit is reached | No |
| 4 | In the last 24 hours this head has failed twice, or failed once less than 30 minutes ago | No |
| 5 | The repository has had `daily_limit` review starts in the last 24 hours | No |
| 6 | Anything else | Yes |

- Row 3 is how the round limit stops reviews: once no round can answer a finding, a review would only cost money. "agent-pr-responder fixes this pull request" means fixing is on and the operator opened it. For other people's pull requests there are no rounds, and every new head is reviewed.
- **What the last round pushes is therefore not reviewed,** as today. The checks and the own review cover it. This is the architecture's rule that the last round requests no review.
- Turning the setting on reviews the open pull requests that are already there, one per poll, up to the daily limit.
- **Calls, for the review pass alone.** Each poll makes one listing per repository and one read per covered pull request: about 1,260 an hour for 20 pull requests at 60 seconds. A longer `poll_seconds` is the answer if that grows too large.
- `agent-pr-responder review <pr>` runs one review by hand, because the architecture wants every action reachable as a command. It refuses a fork and ignores the other rows, since a person asked. It is written down and counts toward the day. It uses the workspace of `respond` and `watch`, so in the container it runs as the worker user too. `--dry-run`, here and in `watch`, prints the decision, starts nothing and writes nothing.

### D4 — Failed reviews and the daily limit
Status: decided
- Every start is written to `review-attempts.json` under the run lock, just before Squadron runs, with the repository, the pull request, the head and the time. The result is added when it ends. A start with no result, from a killed run, counts as a failure.
- Rows 4 and 5 of D3 are read from this file. Entries older than 24 hours are dropped when it is written.
- It is written to a temporary file and renamed, so a kill cannot leave half a file.
- A missing file means no starts. An unreadable one is an error naming it: no review starts until it is fixed or deleted, and rounds go on.
- `review.daily_limit` is required. In a shared instance it is `daily_reviews`, beside slice 110's `daily_jobs` in the service's file, and the two are counted apart. The two tries and the 30 minutes are constants, not settings.
- A failed review is logged and marks the poll failed. Nothing is posted on the pull request about it.
- Rejected: recording attempts on the pull request. It would put noise on other people's pull requests.

### D5 — Reading Squadron's summary, and a review with no thread
Status: decided

Squadron's `docs/PR-MARKERS.md` is the contract. `{key}` is the pull request's key from slice 108, D1, compared the same way:

| Part | Text | Where |
|---|---|---|
| Summary marker | `<!-- squadron-review: {key} -->` | The comment's first line |
| Unthreaded list | `<!-- squadron-unthreaded: {key} sha={sha} [omitted={n}]`, a line of JSON, `-->` | Between the two others, when there are such findings |
| Reviewed marker | `<!-- squadron-reviewed: {key} sha={sha} verdict={verdict} -->` | The comment's last non-empty line |

- The summary is the earliest comment by the poster whose **first line** is the summary marker. A marker quoted further down is not one.
- Squadron writes the reviewed marker after the threads are up, so no settle time is needed, whether the watcher or a person ran it.
- **A summary is the review a round answers** when it names the current head and no Squadron review with threads names that head in its thread marker. `answered_review` is given the summary beside the reviews and adds it to the candidates by this rule, not by the rule for reviews. It is passed on as a `SubmittedReview` with the id `squadron-summary:{sha}` and the comment's `updatedAt` as its time. The head in the id makes each reviewed head one review, though Squadron edits a single comment. A later edit for the same head starts nothing.
- When such a round finds nothing to answer:
  - **`PASS`:** it is recorded as finished with nothing to do, as for any review that left nothing. The loop is over and the end rule applies. This closes issue 1.
  - **Any other verdict:** it is recorded as handed to a person, with the reason that Squadron's review of this head is not a pass and left nothing a round can answer. This covers a finding with no line, an incomplete review, and a finding a round rejected that Squadron still says holds the merge. Until now such a pull request waited without a word.
- **The end rule gets one row,** after the unresolved threads row. It looks at the summary when that names the head the last round started from or the current one. If its verdict is not `PASS` and its unthreaded list has `omitted`, or an entry whose `blocks` is not `false` and whose reason is not `already-posted`, the pull request goes to a person. No round could answer such a finding. An `already-posted` one has a thread, which the row above covers.
- A summary with no readable reviewed marker names no head, so the head is still due. Squadron leaves it like that when posting threads fails. An unthreaded list that cannot be parsed counts as `omitted`.
- Findings with `blocks: false` hold nothing. They stay in the summary for a person to read.
- Rounds only happen on the operator's own pull requests, so Squadron's rule never to merge on `PASS` for someone else's pull request holds.

### D6 — How Squadron is run
Status: decided
- The command is `sq review pr <url> --cwd <clone> --no-save --post --inline --judge`, plus `--model` and `--judge-model` when `review.model` and `review.judge_model` are set. Without them Squadron's own default reviewer is used.
- `sq` is the one installed with agent-pr-responder, beside its Python interpreter, so the pinned version runs.
- **The directory is a throwaway clone at the base branch.** Squadron reads the project's rules and `CLAUDE.md` from its files, and they must never come from the pull request under review.
  - Before a review, and only then, agent-pr-responder's clone also fetches `refs/heads/{base}` into `refs/agent-pr-responder/base/{number}`, so the rules are current. A failed fetch is logged and tried on the next poll. Rounds fetch what they do today.
  - The throwaway is made with `git clone --shared --no-checkout` from agent-pr-responder's own clone, gets the host's URL as its `origin`, and checks out the fetched base commit.
  - Squadron writes refs and worktree entries only there.
- **The exit code is not read,** because it follows the verdict. Success is decided by the summary, as in Data Flow. A failure carries the end of Squadron's stderr, or says that it timed out. If the comments cannot be read afterwards, the attempt is recorded as failed, and the next poll finds the summary if it was posted.
- `review.timeout_seconds` is required and is at most 3000, because an app's token lasts an hour and the post comes last.
- **On a plain machine** `sq` gets agent-pr-responder's own environment, because it needs the person's sign-ins. Added to it: `gh` as git's credential helper, through `GIT_CONFIG_COUNT` and its keys, since Squadron runs git itself. With an app, `GH_TOKEN` too. D10 has the container's.
- The clone and the fetches before a review use the poster's credential: `gh` as git's helper, with `GH_TOKEN` when it is an app. So an app-only instance reaches a private repository.
- One review or one round runs at a time, under the existing run lock.
- If agent-pr-responder itself is killed outright, `sq` can go on until it ends. The start without a result makes the next try wait 30 minutes, and Squadron updates its own summary and does not repeat its threads.
- Checked on 20261229 on a scratch pull request, with `--dry-run` and Squadron 0.26.10 and 0.26.11: the review and the sort run from such a clone, and agent-pr-responder's own clone is unchanged.
- Rejected: running from agent-pr-responder's bare clone (no project rules), and a worktree of it (Squadron would write into the clone that rounds check for tampering).

### D7 — The identity that posts
Status: decided
- `review.post_as` is required: `"me"` or `"app"`.
- The **poster** is the login the reviews appear under. For `"me"`, and where there is no `review` table, it is the operator. For `"app"` it is the app's `slug` from the configuration (D8).
- Where slice 108 says "the operator's Squadron thread" or "review", it is now the operator's or the poster's. The poster also joins the logins whose comments the worker is given. Without that the worker would get an app's finding with no text. A marker by any other login still counts for nothing.
- "Answered" still means the operator replied last, because rounds reply as the person.
- An app is matched by its slug and the author type `Bot`, so a user with the same name is not it. GitHub names an app in two ways. Checked on 20261229 with a workflow's token, which is an installation token:

| Where | Login | Type |
|---|---|---|
| GraphQL, author of a comment or review | `github-actions` | `Bot` |
| GraphQL, `viewer` | `github-actions[bot]` | `User` |
| REST, author of a comment | `github-actions[bot]` | `Bot` |
| REST, `GET /user` | refused, 403 | |

- On the operator's own pull request, an app's summary is headed "no blocking findings" and "Not an approval", because the app did not open it. Only the marker is read, so the end rule is not affected.
- agent-pr-responder reads authors through GraphQL only, so the slug is the form it compares.
- The review pass reads with the poster's credential. It needs a signed-in person only for `authors = "me"`, `post_as = "me"`, or a repository where fixing is on. The round pass lists only hosts that have a repository where fixing is on. So an instance that only reviews as an app needs no person's sign-in.

### D8 — The app's tokens
Status: decided
- Built by slice 110, D5: the `[app]` table, the key, the installation token for one repository, where it goes, and the check of the app's name.
- This slice adds one set of permissions, for a review: `contents: read`, `pull_requests: write` and `issues: read`. Such a token cannot push or merge, even if the app could.
- An instance for one person may have an `[app]` table too, for `post_as = "app"`. It is used for reviews only.
- `sq` gets the token as `GH_TOKEN` in its own environment, and a new one is made for each review.

### D9 — What Squadron has to change
Status: decided
- It finds its own login with `GET /user`, which an app's token cannot call. `viewer { login }` works with both.
- It compares that login with authors read through both REST and GraphQL, which name an app differently (D7). Both forms must match.
- It serves a `ghe.com` host only when `gh`'s hosts file lists it. A host whose token comes from `GH_TOKEN` must count too.
- Filed as https://github.com/ecorkran/squadron/issues/459 and released in 0.26.15, which is pinned (20261230). Squadron's session reports it checked on github.com with a workflow's token; not `--judge` with an app's token, and no `ghe.com` host. Squadron now prints an app's login as `name[bot]` everywhere, `author_login` of `sq pr show --json` included, while GraphQL still gives `name`.

### D10 — In the container
Status: decided
- `sq` runs as the worker user. Its environment holds only: the names the worker's environment copies today (`PATH`, language, proxies, certificates, `CLAUDE_CODE_OAUTH_TOKEN`), the app's token, an empty `gh` directory, `gh` as git's credential helper, and an empty home directory made for that run. It is built by its own function, so the worker's environment in a round and its tests stay as they are.
- Root's sign-ins and the app's key stay out of its reach, enforced by the operating system.
- The throwaway clone and the home are given to the worker user, as a round's worktree is. The objects they share with agent-pr-responder's clone stay root's and are only read.
- The empty home means nothing an earlier round's worker left can change how Squadron or Claude Code behaves. Two things follow, and `docs/container.md` says both: the model sign-in has to be `CLAUDE_CODE_OAUTH_TOKEN`, and a `providers.toml` or template in the worker's home is not used for reviews.
- The worker user's processes are ended before and after, as for a round.
- **With a worker user set, `post_as = "me"` is refused.** It would hand the person's full GitHub sign-in to the user that runs model output. On a plain machine it is allowed: everything runs as the person there already.
- A shared instance's startup check covers the key file (slice 110, D10). An instance for one person is checked before its configuration is loaded, so for its key file the same check is made in the review pass, before a key is first used and again when its path changes.
- All these refusals are raised in the review pass, so rounds go on.
- This settles the choice left open in the slice plan. It needs neither root running the reviewer nor Squadron splitting a review from its post.

### D11 — One slice, the app last
Status: decided
- All three additions stay in this slice, as the Project Manager asked.
- The app and the container come last, in steps 5 and 6, because only they wait for a Squadron release. The parts before them work without it.

### D12 — A review is Squadron's own write
Status: decided
- The architecture says agent-pr-responder's own code makes every write to the host, and that the model's process holds no credential. A review does neither: `sq` holds a credential, runs the model and posts.
- This holds for the review pass only. A round's worker is unchanged.
- The model itself has only tools that read files, and since 0.26.9 Squadron limits them to the checkout under review, so they reach neither the credential nor the person's files. In the container there is a second wall: the credential can only comment on one repository for an hour. On a plain machine Squadron's limit is the only one, as it is for `sq review pr` run by hand today.
- The architecture is edited to say so. Rejected: having agent-pr-responder post what Squadron found. Squadron would have to split its review from its post, and the posting code would exist twice.

## Implementation Details

### API Contracts

Configuration:

```toml
# post_as = "app" needs slice 110's [app] table
[repositories."<HOST>/<OWNER>/<REPOSITORY>"]
fix = false                       # optional; without it, fixing is on and today's keys are required

[repositories."<HOST>/<OWNER>/<REPOSITORY>".review]
authors = "everyone"              # "me", "everyone" or a list of logins
post_as = "app"                   # "me" or "app"
daily_limit = 20
timeout_seconds = 1800
# model = "<SQUADRON-MODEL>"
# judge_model = "<SQUADRON-MODEL>"
```

For a shared instance the same settings are in two places. The team's `.github/agent-pr-responder.toml`:

```toml
[review]
authors = "everyone"
```

and the service's file, where the app always posts:

```toml
[shared.repositories."<HOST>/<OWNER>/<REPOSITORY>"]
daily_jobs = 20
daily_reviews = 20

[shared.review]
timeout_seconds = 1800
# model = "<SQUADRON-MODEL>"
# judge_model = "<SQUADRON-MODEL>"
```

Watcher lines, printed when they change, as today:

```
review: head {sha7} by {author}, posting as {poster}
would review: head {sha7} by {author}, posting as {poster}
no review: {reason}
```

A pull request can have a review line and a round line. Each is compared with the last one of its own kind, and is forgotten when its own pass no longer lists the pull request.

`review-attempts.json`:

```json
[{"repository": "host/owner/name", "url": "...", "head": "...", "started_at": "...", "result": "posted"}]
```

`result` is `posted`, `failed`, or null while the review runs.

## Integration Points

### Provides to Other Slices

- The review pass can later cover more authors or be asked for a review, by adding a row to D3.

### Consumes from Other Slices

- Squadron's marker contract, sections 1 to 4. A test builds each marker with Squadron's own functions, so a changed format fails when the pin moves.
- The round, the round record and the end rule keep their formats. Records written before this slice load.

## Success Criteria

### Functional Requirements

- [ ] A configuration file from before this slice loads and behaves as before.
- [ ] With a `review` table, the watcher reviews a covered pull request once per head and posts threads and a summary.
- [ ] With `fix = false`, no round runs in that repository, and the fixing keys may be left out.
- [ ] `authors` covers the operator, everyone, or the listed logins. Drafts and forks are never reviewed.
- [ ] A clean review after a round ends the loop, and the end rule merges the pull request or marks it ready.
- [ ] A review that is not a pass and opened no thread hands the pull request to a person, with that reason.
- [ ] `agent-pr-responder review <pr>` runs one review by hand.
- [ ] Reviews stop at the round limit, after a hand-off and after an outcome.
- [ ] A failing review is tried twice for one head and then left. `daily_limit` holds across a restart.
- [ ] With `post_as = "app"`, the review appears under the app, and a round answers it.
- [ ] In the container, a review with `post_as = "me"` is refused, and one with an app runs as the worker user.

### Technical Requirements

- [ ] `ruff format --check`, `ruff check`, strict `pyright` and `pytest` pass.
- [ ] No token or key appears in a command line, a log line or an error message. A test checks each.
- [ ] Only the worker module imports Squadron in `src/`.
- [ ] `docs/container.md` and `docs/first-day-ghe.md` cover the review settings and the app. `docs/work-config.example.toml` shows them.

### Integration Requirements

- [ ] The architecture says what this slice built (edited with this design).
- [ ] The recorded host responses are recorded again with the new fields, which the response models require.
- [ ] `report` and the round pass work with a file that has a review-only section and a top-level `merge_method`.
- [ ] The container tests cover the user, the home directory, the environment and the refusal of D10.

### Verification Walkthrough

Draft, refined in implementation. The agent runs every step except 9. Steps 3 to 5 and 7 spend on a model. The scratch repository `{name}` is `{operator}/review-agent-scratch`, used since slice 102, where `{operator}` is the output of `gh api user --jq .login` (stop if it is empty).

Setup, in the project directory:

```bash
CONFIG=~/.config/agent-pr-responder/config.toml; cp "$CONFIG" "$CONFIG.before-slice-109"
git clone https://github.com/{name}.git {clone}
open_pr() {  # branch name; prints the pull request's URL
  git -C {clone} checkout -q -b "$1" origin/main
  printf 'def median(values):\n    return sorted(values)[len(values) // 2 + 1]\n' > {clone}/"$1".py
  git -C {clone} add -A && git -C {clone} commit -qm "Add median" && git -C {clone} push -q origin "$1"
  gh pr create -R {name} --head "$1" --base main --title "Add median" --body "Scratch."
}
```

1. **Build and checks.**
   ```bash
   uv run ruff format --check . && uv run ruff check . && uv run pyright && uv run pytest
   ```
   Every command exits 0.

2. **An old file still loads.** `uv run agent-pr-responder watch --once --dry-run 2>/dev/null` prints the round lines as before and no `review` line.

3. **A review starts by itself.** Append this table to the scratch section's keys in `$CONFIG`, with `fix` left out: `authors = "me"`, `post_as = "me"`, `daily_limit = 10`, `timeout_seconds = 900`. Then:
   ```bash
   open_pr slice-109-a
   uv run agent-pr-responder watch --once --dry-run 2>/dev/null
   uv run agent-pr-responder watch --once
   ```
   The first `watch` prints `would review: head ...` for the new pull request and writes nothing. The second posts the review, then runs round 1 on it in the same poll. A poll takes the oldest one that is due, so close old scratch pull requests first with `gh pr close`.

4. **The loop closes without a person.** Run `uv run agent-pr-responder watch --once` twice. The first reviews the head round 1 pushed and, when that is a pass, records round 2 with nothing to do. The second prints `end:` with `merged` or `ready`.

5. **Review only.** Add `fix = false` and delete every other key of the section except the `review` table. Then:
   ```bash
   open_pr slice-109-b
   uv run agent-pr-responder watch --once
   uv run agent-pr-responder watch --once
   uv run agent-pr-responder report
   uv run agent-pr-responder respond "$(gh pr view slice-109-b -R {name} --json url -q .url)"
   ```
   The first `watch` posts a review and runs no round. The second starts no review. `report` exits 0. `respond` says fixing is off there and exits 1.

6. **The daily limit.** Set `daily_limit = 1`, push an empty commit to the branch (`git -C {clone} commit --allow-empty -m "Again" && git -C {clone} push`), and run `uv run agent-pr-responder watch --once 2>/dev/null`. It prints `no review:` with the daily limit as the reason.

7. **A failing review.** Set `daily_limit = 10` and `model = "no-such-model"`. `watch --once` logs the failure with Squadron's message and exits 1. A second one prints `no review:` with the time of the next try.

8. **The container.**
   ```bash
   docker build --target test -t agent-pr-responder-test . && docker run --rm agent-pr-responder-test
   ```
   The container tests pass, including the ones D10 adds.

9. **As an app.** With an app installed on the scratch repository and `post_as = "app"`, step 3 shows the review under the app's name, and the round answers it. This is `BLOCKED` on a credential: only the Project Manager can supply an app's key. Until then the tests cover it with a generated key and answers written from GitHub's documentation, and the criterion for `post_as = "app"` stays open. On a `ghe.com` host it is checked when the tool runs there.

10. **Clean up.**
    ```bash
    gh pr close slice-109-b -R {name} --delete-branch
    gh pr close slice-109-a -R {name} --delete-branch   # if step 4 did not merge it
    mv "$CONFIG.before-slice-109" "$CONFIG"
    ```

### Test Cases

Configuration:
- A section without `review` and `fix` → fixing on, reviewing off.
- `fix = false`, no other key, and a top-level `merge_method` → loads.
- `fix = false` with `checks` present → loads, not used. With a misspelled key → error naming it.
- `fix = false` without `review` → error.
- `post_as = "app"` with no `[app]` table for that host → error naming the host.
- `timeout_seconds` above 3000, `daily_limit = 0`, or an empty `authors` list → error.

When a review is due:
- The summary names an older head → due. Names the current head → not due.
- `"everyone"` with a bot's pull request → not covered. The same bot in a list → covered.
- Two pull requests are due → one review in this poll, the other in the next.
- A second push while a review runs → the summary names the head Squadron fetched, and the next poll reviews the newer one if there is one.
- The operator's pull request at the round limit → not due. A colleague's with fixing on → due.
- A start with no result, from a killed run → counts as a failure.

The attempts file:
- The run lock is held by another run → nothing is written, and the poll is marked failed.
- The file is missing → no starts. It is not valid JSON → no review, rounds still run.

The summary as the answered review:
- A Squadron review with threads names the head, and its round pushed nothing → the summary starts no second round.
- A `PASS` summary, but an unanswered Copilot thread → the round answers the thread.
- `PASS` with an unthreaded entry whose `blocks` is false → finished, and the end rule may pass.
- `CONCERNS`, `FAIL` or `UNKNOWN` with no thread for this head, or a marker with no verdict → handed to a person.
- The summary marker below the comment's first line → not a summary.
- A summary by another login → ignored.
- A summary with no reviewed marker → the head is due.
- An unthreaded list that is not valid JSON, with a verdict other than `PASS` → the end rule hands the pull request to a person.

The end rule:
- The last round's starting head has an unthreaded entry with `blocks` true or absent → handed to a person.
- The same with the reason `already-posted`, and its thread resolved → may pass.
- `omitted=2` and a verdict other than `PASS` → handed to a person.

Rounds and review-only repositories:
- The operator's own pull request in a review-only repository → a review, no round, no end line, no error.
- A colleague's pull request where fixing is on → a review and no round. Its `no review:` line is printed once, not on every poll.
- An app's thread on the operator's pull request → a finding, and the worker's prompt holds its text.

The app:
- A user whose login equals the app's slug → not the poster.
- `viewer` answers another name than `{slug}[bot]` → error, no review starts.
- A key file readable by others → error.
- The app is not installed on the repository → error saying so.
- GitHub answers 502 to a token request → logged, no attempt written, the watcher goes on.

## Risk Assessment

### Technical Risks

- **A colleague's pull request can contain text written to mislead the reviewer.** The reviewing model can only read files, and what it writes ends up in a comment. In the container the token can do no more than comment on that one repository.
- **On a plain machine there is no such wall.** Squadron limits the reviewer to its checkout, and nothing else stands between it and the person's sign-ins. Checked on 20261229 with a pull request's code asking for a file outside: in two runs the reviewer reported the request and did not show the file. It did not try to read it, so this did not test the limit itself.
- **Cost.** A busy pull request is reviewed on every push.

### Mitigation Strategies

- The documentation recommends the container and an app before `authors = "everyone"` is used.
- `daily_limit` has no default, so a person always chooses the number.

## Implementation Notes

### Development Approach

1. Configuration: the split, `review`, `fix`. No behavior yet beyond `fix = false`.
2. The summary reader, then the answered review, the hand-off and the end rule's new row. This closes issue 1 on its own, with reviews still run by hand.
3. The listing query, `decide_review_start`, and the attempts file.
4. The throwaway clone, running Squadron, the review pass in the watcher, the `review` command. Steps 1 to 7 of the walkthrough work here.
5. Host credentials, the app's tokens and the poster's login.
6. The container (D10), and the move to the Squadron release from D9.
7. Documentation and the rest of the walkthrough.

Relative effort: 5/5.

### Special Considerations

- `GH_TOKEN` applies to github.com and to every `ghe.com` host, so it is set only for calls to the app's own host.
- Tests never sign with a real key. They generate one.
