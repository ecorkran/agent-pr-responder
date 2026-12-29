---
docType: slice-design
slice: end-rule-and-the-measure
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies:
- 102
- 103
interfaces:
- 105
dateCreated: 20261130
dateUpdated: 20261201
status: complete
turns: 28
promptTokens: 1434412
cachedTokens: 1217173
cacheWriteTokens: 217205
completionTokens: 62144
durationSeconds: 607.1
costUsd: 6.205559
usageRounds: 2
pricedRounds: 2
usageByModel:
  claude-fable-5-2:
    rounds: 2
    costUsd: 6.2055598000000005
    completionTokens: 62144
revision_number: 1
---

# Slice Design: end-rule-and-the-measure

## Overview

This slice adds the end of the loop and the project's number. Two commands:

```
review-agent end <pr> [--dry-run]
review-agent report
```

`end` applies the end rule to one pull request: once its rounds are over it waits for the host's checks, then merges it or records it as ready, or hands it to a person with the reason. The watcher applies the same rule on every poll. `report` reads the round records on the host and prints the share of reviewed pull requests that reached a person.

Strategic context: `user/architecture/100-arch.review-loop.md`, subsystem 9, "The End Rule" and "The Measure".

## Value

- **The measure exists.** The share that reached a person is one command, read from the host, from the first pull request the tool ever answered.
- **Slice 105 gets a watcher that needs no person** for a pull request that passes.

## Technical Scope

**Included:**

- The `end` command, with `--dry-run`, and the `report` command.
- Three host additions: the read of merge state and check status, the merge, and a listing of the operator's pull requests in one repository in every state.
- One new optional configuration key, `merge_method`.
- The round record's `outcome`, and the end rule in the watcher.

**Excluded:**

- Any way to end a pull request before its rounds are over, and any second application of the rule once an outcome is recorded (D5).
- Merge queues and `gh pr merge --auto`. A merge the host accepts without merging is a hand-off (D3).
- Marking a draft pull request ready for review. A draft is handed to a person (D2).
- Saying a hand-off anywhere but the round record (Future Work in the slice plan).
- Any file or history of the measure, and any window on it. `report` reads the host each time, over every pull request of the operator's in the configured repositories.

## Dependencies

### Prerequisites

- Slices 102 and 103, complete.
- No new package.

### Interfaces Required

Checked on 20261130 with `gh` 2.102.0 on github.com, against the scratch repository's pull requests, except where a later date is given.

- **Merge state and check status.** One GraphQL read of `mergeStateStatus`, `headRefOid` and the head commit's `statusCheckRollup.state` returned `CLEAN` with `SUCCESS` on a pull request whose workflow passed, `CLEAN` with a `null` rollup on one with no check, and `UNSTABLE` with `FAILURE` on one whose workflow failed.
- **The merge states** (20261201). Introspection with `includeDeprecated: true` gives `MergeStateStatus` eight values: `BEHIND`, `BLOCKED`, `CLEAN`, `DIRTY`, `DRAFT`, `HAS_HOOKS`, `UNKNOWN`, `UNSTABLE`. `DRAFT` is deprecated in favour of `isDraft`, and introspection leaves it out by default. `HAS_HOOKS` is described as "Mergeable with passing commit status and pre-receive hooks."
- **The merge.** `gh pr merge` has `--merge`, `--squash`, `--rebase` and `--match-head-commit SHA`. It was not run.
- **The listing** (20261201, on a public repository). `search(type: ISSUE, query: "repo:{owner}/{name} is:pr author:{login}")` with `url state` on its pull request nodes returned one author's pull requests in one repository in every state, with `issueCount` and a further page.
- Not checked: a pending check, a required check that has not reported, a `BLOCKED` pull request, the merge state a draft reads as, and all of the above on the `ghe.com` host. A pending check is met in the walkthrough; the host is checked when the tool first runs there.
- From slices 102 and 103: `read_round_context`, `HostPort.read_review_threads`, `HostPort.read_comments`, `find_round_record`, `RoundRecordWriter`, `check_round_can_start`'s pull-request checks, `check_unattended_round`, `hand_off_reason`, `Workspace.run_lock`, `Watcher`, `repository_key`.

## Architecture

### Component Structure

Under `src/review_agent/`:

| Module | Responsibility |
|---|---|
| `cli.py` (changed) | The `end` and `report` commands. |
| `config/repository_config.py` (changed) | `RepositoryConfig.merge_method`, optional (D3). It imports `MergeMethod` from the host port. |
| `host/port/` (changed) | `HostPort` gains `read_merge_readiness`, `merge`, `list_pull_requests`. New `MergeMethod`, `MergeReadiness`, `MergeState`, `ChecksState`, `ListedPullRequest`. |
| `host/github_merge.py` | The readiness read and the merge call. `host/github.py` is at the file-size limit, so its methods only call these. |
| `host/github_authored_pull_requests.py` | The listing of one author's pull requests in one repository, paged with `read_pages` (D8). The open listing, its query and their tests are not changed. |
| `host/github_queries.py`, `host/github_responses/` (changed) | The readiness query and the listing query are added. `tests/test_github_queries.py` pins the number of query texts at 8, which becomes 10. |
| `round_record/outcome.py`, `outcome_result.py` | `Outcome`, `OutcomeResult` (D4). |
| `round_record/round.py`, `render.py`, `writer.py` (changed) | `Round.outcome`; its summary line; `write_outcome` (D4). |
| `round/check_round_can_start.py` (changed) | `check_pull_request` becomes public; nothing else changes. |
| `round/check_unattended_round.py` (changed) | Refuses a record that has an outcome (D6). |
| `end/check_loop_ended.py` | `check_loop_ended`: whether the rule applies, from the record and the pull request alone (D1). |
| `end/decide_end.py` | `EndDecision`, `EndKind`; `decide_end`, a pure function (D2). |
| `end/end_pull_request.py` | `end_pull_request`: the reads, the decision and the writes, under the run lock; `EndRun`, its result. |
| `end_report.py` | `render_end_report`. |
| `measure.py` | `Ending`; `classify_ending`, a pure function; `Measure`, the counted result; `collect_measure`, the listing and the record of each pull request (D8). |
| `measure_report.py` | `render_measure_report`. |
| `watch/watcher.py`, `watch/line_labels.py` (changed) | The end rule on each poll (D6). |

The tests have two `HostPort` classes, and both gain the three host methods: the recording host (`tests/support/recording_host.py`, with its `HostMethod` values) and `PullRequestHosts` (`tests/support/pull_request_hosts.py`), which the watcher tests run on. `merge` joins the recording host's `WRITE_METHODS`.

### Data Flow

**`end_pull_request(url, ..., dry_run)`**, all of it under the run lock:

1. `read_round_context`: the configuration, the operator, the pull request, the round record.
2. `check_loop_ended`. A refusal is raised with nothing read further and nothing written.
3. When the outcome is `merging`: `end_pull_request` writes the hand-off of D4, unless this is a dry run, and stops with no further read and no merge.
4. Read the review threads and the merge readiness.
5. `decide_end` gives one of: wait, pass, hand off.
6. Wait: write nothing. A dry run stops here in every case, with the decision.
7. Pass: merge or record `ready` (D3), with the writes in D4's order.
8. Hand off: write the outcome `handed_to_person` with the reason.

**One poll of the watcher** changes at slice 103's step 4 only. For a pull request whose watch decision is "no round", the watcher calls `check_loop_ended` on the context it already read. A refusal: the "no round" line is printed, as today. No refusal: it calls `end_pull_request` and prints one line from its result (D6).

**`collect_measure(config_path, host)`:**

1. Load the configuration. For each distinct host, `identify_operator`. For each configured repository, `list_pull_requests` for that operator.
2. For each pull request: `read_comments` and `find_round_record`. A record that cannot be read (the lookup's `error`) is kept apart as unreadable. Otherwise no record, or a record with no round: not a reviewed pull request, left out.
3. `classify_ending` on the record and the listed state. Count.

### State Management

- **On the host:** a round in the round record gains `outcome`. Nothing else is stored anywhere.
- **In the program:** nothing new. The watcher's printed lines cover the end rule's line as they cover the others.
- **On disk:** nothing new.

## Technical Decisions

### D1 — When the loop is over
Status: decided
- The end rule applies to a pull request when its last round is `finished` and no further round will come by itself: the record holds `round_limit` rounds or more, **or the last round pushed nothing** (it has no `head_after`).
- A round that pushed nothing requested no review (architecture, step 12), so waiting for one would be waiting for nothing. This covers a round whose findings were all rejected, and a review with nothing to answer before the limit. The architecture's end rule said "after the last round"; it now says this.
- `check_loop_ended(repository, operator, pull_request, round_record)` raises a `RoundRefusedError` for the first of these that holds, and otherwise returns the last round:
  1. The record cannot be read.
  2. The pull request is not open, not the operator's, from a fork, or not writable (`check_pull_request`, as for a round).
  3. The record has no round.
  4. The last round has an outcome other than `merging` (D5). A last round whose outcome is `merging` is returned here, and conditions 5 to 7 are not applied to it: the marker is closed as D4 says even when `round_limit` was raised after it was written (tasks review of 20261201).
  5. The last round is `started`.
  6. The last round is `handed_to_person`. It is already with a person; the rule writes nothing more, and the measure reads the round (D8).
  7. The last round pushed and the record is below the limit: `round {n} waits for a review`.
- **A finished round that pushed, below the limit, in a repository where nothing requests a review and no push brings one, is never over.** The record does not say whether a review was requested. In that configuration a person requests each review by hand, and the pull request does wait for it.
- Rejected: recording on each round whether a review is expected. It is one more stored field for the case above only.

### D2 — What passes
Status: decided (Project Manager's ruling of 20261130, recorded 20261201)
- **The ruling.** The first draft of this design passed a pull request whose head has no check state. That conflicted with `project-documents/user/architecture/100-arch.review-loop.md` (line 117: "the host's checks are green"). The Project Manager ruled that the design changes to agree with the architecture: a pull request whose head has no check state (`null` rollup) does not pass. It is handed to a person with the reason named, and is never passed or merged.
- **Threads from a later review** (same ruling): unresolved threads from a review that arrived after the last round do not block a pass. Only threads a round answered must be resolved. A late Copilot review does not stop a merge unless the repository's own rules require resolved conversations.
- `decide_end(context, last_round, threads, readiness) -> EndDecision`. The first row that holds decides:

  | # | Condition | Decision |
  |---|---|---|
  | 1 | The pull request's head is not the head the last round left (`head_after`, or `head_before` when it pushed nothing) | hand off: someone pushed after the round |
  | 2 | A thread with a verdict in any round is unresolved | hand off, with the count |
  | 3 | The pull request is a draft | hand off |
  | 4 | The check state is `PENDING` or `EXPECTED`, or the merge state is `UNKNOWN` | wait |
  | 5 | The head has no check state (`null` rollup) | hand off: the head has no check state |
  | 6 | The check state is `FAILURE` or `ERROR` | hand off: the host's checks failed |
  | 7 | The merge state is neither `CLEAN` nor `HAS_HOOKS` | hand off, naming the state |
  | 8 | Otherwise: the check state is `SUCCESS` and the merge state is `CLEAN` or `HAS_HOOKS` | pass |

- `CLEAN` is GitHub's own "mergeable and passing commit status": it covers conflicts, a branch behind its base, required reviews and required checks. Reading it means no rule of the repository is restated here. `HAS_HOOKS` is the same with pre-receive hooks, which leave nothing for a person to clear, so it passes as the architecture's green merge button does.
- `MergeState` holds all eight of GitHub's values, `DRAFT` included, so a draft's read cannot fail on it; a draft is row 3 whatever its merge state.
- The check state is the rollup of the pull request's head commit; the readiness read returns that commit, and a head that differs from the pull request's is row 1.
- A pass re-reads the head just before it records ready, and a head that moved is row 1; a push between that re-read and the write is still recorded as ready on the older commit, because the host has no conditional comment write, and this gap is accepted.
- **Waiting has no end of its own.** A required check that never reports keeps the pull request waiting; the watcher prints its line once, and `report` counts it as in the loop.
- Rejected: reading each check run. The rollup and the merge state already say what the merge button says.

### D3 — What a pass does: merge, or ready
Status: decided (Project Manager's ruling of 20261130, recorded 20261201)
- The agent merges a passing pull request where the repository's section sets `merge_method`, and otherwise only records it as ready. Merging is opt-in per repository and off unless set.
  - Changed 20261202 (PM): a top-level `merge_method` is copied into every section that does not set its own, and a section's `merge_method = "none"` refuses it. The ready sentence (D6) names the top of the file as well as the section, and `report` does not list a section set to `"none"`.
- **Configuration.** One optional key in a repository's section:

  ```toml
  merge_method = "squash"
  ```

  The value is this example's. `MergeMethod` is `merge`, `squash` or `rebase`. This key is the architecture's "whether the agent may merge" (subsystem 2 and Open item 1): absent means the agent may not, and a value says it may and how. There is no separate boolean and no method to default.
- **Setting the key acts on open pull requests that have no outcome yet.** On the next poll each whose loop is over (D1) is merged if it passes. One already recorded `ready` is not merged (D5); a person merges it by hand. `review-agent watch --once --dry-run` after setting the key prints `would end:` for each without merging; slice 105's documentation says all of this.
- **The merge** is `gh pr merge {number} --repo {host}/{owner}/{name} --{method} --match-head-commit {head}`, where `{head}` is the head `decide_end` judged. A push between the decision and the merge makes the host refuse it. The branch is not deleted; the repository's own setting decides that.
- **Confirmed by a read.** After the call the pull request is read again, whether the call returned or raised (a non-zero exit, a timeout, a command that could not start). `MERGED` is the outcome `merged`. Any other state is a hand-off, with the call's error through `hand_off_reason` when it raised, and otherwise `the merge was accepted and the pull request is not merged` (a merge queue, for one). Slice 102 found that `gh` exits 0 for a request the host dropped.
- **A merge is tried once.** The `merging` outcome is written before the call (D4), so no later run merges again.
- **Ready** writes the outcome and nothing else. "Marks the pull request ready" in the concept is this record; nothing on GitHub is changed.

### D4 — The outcome in the round record
Status: decided
- `Round.outcome: Outcome | None`, an optional field under slice 100's rule for version 1, set on the round the rule was applied after. A pull request's outcome is its last round's. `Outcome`: `result` (`OutcomeResult`: `merging`, `merged`, `ready`, `handed_to_person`), `head` (the commit judged), `reason` (set on a hand-off), `decided_at` (UTC).
- **The summary** gains one line built from `result` alone, never from `reason`.
- `RoundRecordWriter.write_outcome(outcome)` writes the record with the outcome on its last round, with `write`'s handling of a failed write.
- **A new round has no outcome.** So a person's `respond` after an outcome puts the pull request back in the loop, as it does after a hand-off (slice 103, D2), and the end rule applies again when that round is over. The earlier round keeps its outcome, so a hand-off by the end rule stays in the record and in the measure (D8). `respond` is still refused at the limit (`check_round_can_start`, unchanged), so a pull request whose record holds `round_limit` rounds is reopened only after a person raises `round_limit`.
- **Order on a merge:** write `merging`, merge, confirm, then write `merged` or `handed_to_person`. `merging` is the marker a killed run or a failed last write leaves behind, as a `started` round is. On a pull request that is merged, the measure reads it as `merged` (D8); the watcher no longer lists that pull request, so nothing rewrites it. On a pull request that is still open, the next `end_pull_request` writes `handed_to_person` with `a merge at {head} was not confirmed; the pull request is not merged`, and does not merge.

### D5 — The rule is applied once
Status: decided
- A pull request with an outcome other than `merging` is refused by `check_loop_ended`: `the pull request ended: {result}`. `end` by hand prints that and exits 1.
- A person who clears what was left (reruns a check, resolves a thread) merges by hand. Applying the rule again would turn a hand-off into a pass in the record, and the measure would lose that the pull request reached a person.

### D6 — The watcher
Status: decided
- **No round after an outcome.** `check_unattended_round` refuses a record whose last round has an outcome, with D5's message, before its other checks. It holds under the run lock as slice 103's refusals do. `decide_watch` still calls `check_round_can_start` first, so for a record at its limit the line printed is the limit's.
- **The end rule on every poll.** Slice 103 examines every listed pull request on every poll (D3 there), so a waiting pull request is seen again with nothing more. `check_loop_ended` uses only what the examination read. For a pull request the rule applies to, `end_pull_request` then reads the context again under the run lock, so that the decision and the write are made on one snapshot, and reads the threads and the readiness: the context's reads and two more host calls a poll, while it waits.
- **The first poll after this slice is installed** applies the rule to every open pull request whose loop is already over, and records their outcomes.
- **One line per pull request,** as before, printed when it changes. Three labels join slice 103's: `end`, `would end` (in a dry run) and `waiting`. Where `{time}`, `{url}`, `{head}` and `{state}` stand for values read at run time:

  ```
  {time}  {url}  waiting: the host's checks are pending
  {time}  {url}  end: merged at {head}
  {time}  {url}  end: ready at {head}
  {time}  {url}  end: handed to a person (merge state {state})
  ```

- **A ready line says how to turn merging on** (Project Manager, 20261201: every repository should set `merge_method`, and a person or their agent must be able to see how). The `end: ready` and `would end: ready` lines, and `end`'s report for a ready decision, end with one sentence built from run-time values: the key `merge_method`, its valid values from `MergeMethod`, the repository's section name (lowercased, as `Config.repositories` keys it, so the sentence says the file may write it in any letter case) and the configuration file's path. The key's name comes from one constant, as `POLL_SECONDS_KEY` does.
- A watcher's dry run calls `end_pull_request` with `dry_run=True`: it reads, decides and writes nothing.
- **Never in the poll that ran the round.** The examination comes before the round, so the rule is first applied one interval later. The host has then registered the push's checks (Risk Assessment).
- A `ReviewAgentError` from `end_pull_request` is logged and marks the poll failed, under slice 103's D4. A hand-off is a decision, not a failure.

### D7 — The `end` command
Status: decided
- `review-agent end <pr>` calls `end_pull_request` and prints `render_end_report`: the pull request, the rounds, the answered threads and how many are resolved, the check state, the merge state, and the decision. With `--dry-run` the last line says what would be done.
- Exit 0 when the rule was applied or the pull request waits. Exit 1 with an `error:` line for a refusal of D1 and for any error.
- It holds the run lock, so it fails while the watcher is in a round, as a second `respond` does.

### D8 — The measure
Status: decided
- **A reviewed pull request** is one whose round record holds at least one round.
- `classify_ending(record, state) -> Ending`. The first that holds:
  1. `handed_to_person`: any round is `handed_to_person` or has the outcome `handed_to_person`, or the last round is `started` on a pull request that is not open (slice 103, D1). A hand-off stays counted when the pull request passed later.
  2. `ready`: the last round's outcome.
  3. `merged`: the last round's outcome is `merged`, or it is `merging` on a pull request that is merged (D4). Anywhere else `merging` is read as no outcome.
  4. `ended_outside`: the pull request is closed or merged and its last round has no outcome. A person ended it before the loop did.
  5. `in_loop`: everything else.
- **The share** is the architecture's: of every reviewed pull request, the part that reached a person, `(handed_to_person + ended_outside) / reviewed`. `merged`, `ready` and `in_loop` are in the denominator only (D9). All five counts are printed beside it. With no reviewed pull request, the line says so and prints no number.
- **The listing** is one search for each configured repository: the operator's pull requests there, in every state. The paging bound (`MAX_PAGES` pages, 1,000 pull requests at the present page size, which is also the most a search returns) therefore applies to one repository, not to everything the operator ever opened. When the search's `issueCount` is more than the nodes read, the read raises a `HostError`: a part is never counted as the whole.
- **A host error** on a listing or on a pull request's comments stops the report: an `error:` line, exit 1, and no counts printed.
- **The report** prints the counts, the share, and one line for each pull request handed to a person: its URL and the reason of its latest hand-off, from an outcome or a handed round. Reasons are escaped as all host text is.
- **Repositories that do not merge.** After the counts the report lists each configured repository whose section has no `merge_method`, with D6's sentence on how to set it. This reads the configuration only. With every repository set, nothing is printed.
- **The cost** is one call a page of each listing and one or more for each pull request listed.
- Rejected: `viewer.pullRequests`, which lists the operator's pull requests in every repository and reaches the paging bound over the years. Rejected: `viewer.issueComments` to find the records directly. It lists every comment the operator ever wrote.

### D9 — Whether `ready` reached a person
Status: decided
- **No (Project Manager, 20261201):** a ready pull request passed everything and nothing is left to fix, so it is a success of the loop and is not in the numerator (D8). The share then says how often the loop could not bring a pull request to passing, whether or not the repository sets `merge_method`. The architecture's Measure section says the same. Counting it would make every repository without `merge_method` report 100%.

## Implementation Details

### API Contracts

```python
class MergeMethod(StrEnum):   # host/port; imported by the configuration
    MERGE = "merge"
    SQUASH = "squash"
    REBASE = "rebase"

class HostPort(Protocol):   # added
    def read_merge_readiness(self, ref: PullRequestRef) -> MergeReadiness: ...
    def merge(self, ref: PullRequestRef, method: MergeMethod, head_sha: str) -> None: ...
    def list_pull_requests(
        self, host: str, owner: str, name: str, author_login: str
    ) -> list[ListedPullRequest]: ...   # one repository, every state

@dataclass(frozen=True)
class MergeReadiness:
    head_sha: str                 # the commit the check state belongs to
    merge_state: MergeState       # GitHub's eight values
    checks: ChecksState | None    # None: the commit has no check state

@dataclass(frozen=True)
class ListedPullRequest:
    url: str
    state: PullRequestState

def check_loop_ended(
    repository: RepositoryConfig, operator: Operator,
    pull_request: PullRequest, round_record: RoundRecordLookup,
) -> Round: ...   # the last round; raises RoundRefusedError

def decide_end(
    context: RoundContext, last_round: Round,
    threads: list[ReviewThread], readiness: MergeReadiness,
) -> EndDecision: ...   # kind: WAIT | PASS | HAND_OFF, and the reason; raises nothing

def end_pull_request(
    url: str, config_path: Path, host: HostPort, workspace: Workspace,
    now: Callable[[], datetime], *, dry_run: bool,
) -> EndRun: ...   # the context, the decision, and the outcome written, if any

def classify_ending(record: RoundRecord, state: PullRequestState) -> Ending: ...
def collect_measure(config_path: Path, host: HostPort) -> Measure: ...
```

`end_pull_request` raises, with nothing written: the errors of `read_round_context`, `WorkspaceError` (the lock), `RoundRefusedError` (D1), and the host errors of its reads before the decision. It raises the write's error when an outcome cannot be written, and the read's error when the pull request cannot be read after a merge; the record then holds `merging` (D4).

A value of `mergeStateStatus` or of the rollup state that the enums do not hold is a `HostError` naming it.

### Database / Storage Schema

A round's JSON gains one optional key. Older records have none; slice 103's reader ignores it.

```json
"outcome": {"result": "ready", "head": "…", "reason": null, "decided_at": "…"}
```

## Integration Points

### Provides to Other Slices

- **105:** a watcher that ends pull requests without a person. With `merge_method` set, the container's sign-in merges; the documentation for an instance must say so, and what setting the key does to pull requests already open (D3).
- **106:** `end` and `report` for the README.

### Consumes from Other Slices

- Changed here: `Round`, `render_round_record`, `RoundRecordWriter`, `check_unattended_round`, `check_round_can_start` (one function made public), `RepositoryConfig`, `HostPort`, `Watcher`, `LineLabel`, and the tests' two host classes. Everything else under Interfaces Required is used unchanged.

## Success Criteria

### Functional Requirements

- [ ] `end` on a pull request whose rounds are over, with every answered thread resolved, passing checks and a clean merge state, records `ready` when the section has no `merge_method`.
- [ ] The same with `merge_method` set merges the pull request with that method and records `merged`.
- [ ] `end` on a pull request whose checks are pending writes nothing and says it waits.
- [ ] `end` on a pull request that cannot pass records `handed_to_person` with a reason a person can act on.
- [ ] `end` on a pull request whose head has no check state records `handed_to_person` naming that, and never merges it.
- [ ] `end --dry-run` makes no write to the host in any case.
- [ ] `end` on a pull request whose rounds are not over, or that has an outcome, is refused with the reason and exit 1.
- [ ] `watch` applies the rule with no further command: a pull request left waiting is ended on the first poll after its checks finish.
- [ ] The watcher starts no round on a pull request with an outcome. After a `respond` by hand on a record below its limit the new round has no outcome and the pull request is in the loop again.
- [ ] `report` prints the counts, the share, and the pull requests handed to a person, from the host alone.
- [ ] A ready decision's line, in `end` and in `watch`, names `merge_method`, its valid values, the repository's section and the configuration file. `report` lists each configured repository that has not set the key.

### Technical Requirements

- [ ] `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` pass with zero errors.
- [ ] `check_loop_ended`, `decide_end` and `classify_ending` are tested row by row.
- [ ] `end_pull_request` is tested with the recording host: each path of the Data Flow, and that a dry run records no write and no `merge` call.
- [ ] `read_merge_readiness` and `list_pull_requests` are tested through the replaying runner with fixtures recorded from github.com: a passing, a failing, a pending and a check-less pull request; the listing in every state over two pages; a GraphQL `errors` array; a non-zero exit.
- [ ] `merge` is tested for its exact arguments for each method, and for a non-zero exit.
- [ ] A round with an outcome renders and parses back equal; a record without one parses as before. A new fixture, `tests/fixtures/github/round-record-slice-102.md`, holds the body of a record comment as slice 102's writer left it on github.com, with no `outcome`, and it still parses.
- [ ] Tests through Typer cover `end` and `report`: exit 0, a refusal, and an unreadable record.

### Integration Requirements

- [ ] `findings`, `respond` and `watch` behave as before on a configuration without `merge_method` and on records without an outcome, but for the watcher's end lines.
- [ ] Slice 103's walkthrough lines are unchanged for a pull request below its limit whose last round pushed. A finished round that pushed nothing now gets an end line (D1), and the case in `tests/test_watcher.py` that expects `no round: no review is due; the round record names review PRR_1` after one nothing-to-answer round below the limit is changed to expect it.

### Verification Walkthrough

Run on 20261201 on the scratch repository; every step gave the results below. It uses the conventions of slice 103's walkthrough.

Names: `{name}` is `{operator}/review-agent-scratch`, where `{operator}` is the output of `gh api user --jq .login` (stop if it is empty). Its `review.yml` posts one review comment on `calc.py` line 2 when a pull request opens, and its `checks.yml` (added for this slice, on `opened` and `synchronize`) gives every head a check state. In this run `{pr1}`, `{pr2}` and `{pr3}` were pull requests 13, 14 and 15 (branches `end-1`, `end-2`, `end-3`). To open a pull request use the commands under "To run it again" in slice 102's walkthrough (a clone of `{name}` in a new temporary directory, `calc.py` from the first commit of pull request 1, an unused branch, `gh pr create`) and wait until `gh api repos/{name}/pulls/{number}/comments` lists the workflow's comment (about 45 s). Open `{pr2}` and `{pr3}` only when their step comes: with `round_limit = 1` a watcher poll in between would run their round.

Copy `~/.config/review-agent/config.toml` to `config.toml.before-slice-104` first and put it back afterwards. Steps 3, 5 and 6 spend on the model. Reports and watcher lines go to stdout; log lines go to stderr (the output below drops them with `2>/dev/null` where it says so). Times in the lines are UTC.

0. **Before.** In the working copy of `config.toml`, delete every section but the scratch one and its `.worker` table, and remove `request_review_from` from it (GitHub drops the request on this account, and the round would end as a hand-off). Close every older open pull request of `{name}` with `gh pr close {number} --repo {name}`, so the watcher acts only on `{pr1}` to `{pr3}`. In this run: 1, 3, 6, 7, 8, 9, 10 and 11.

1. **Build and checks.**

   ```bash
   uv sync
   uv run ruff check && uv run ruff format --check && uv run pyright && uv run pytest
   ```

   Output: `All checks passed!`, `300 files already formatted`, `0 errors, 0 warnings, 0 informations`, `942 passed` (about 3 minutes).

2. **Configuration.** In the scratch section add `merge_method = "fast"` and run `uv run review-agent findings {a pull request of {name}}; echo "exit $?"`. On stderr, after a log line naming the file, and exit 1:

   ```
   error: configuration {home}/.config/review-agent/config.toml is invalid: repositories."github.com/{name}".merge_method: Input should be 'merge', 'squash' or 'rebase'
   ```

   Remove the key. Keep `round_limit = 3`.

3. **Not over yet, then ready.** Open `{pr1}`, then:

   ```bash
   uv run review-agent respond {pr1}          # round 1 pushes; exit 0
   uv run review-agent end {pr1} --dry-run; echo "exit $?"
   ```

   Stderr `error: round 1 waits for a review`, exit 1. Set `round_limit = 1` and leave it through step 6. Wait with `gh pr checks {pr1} --watch` (it prints the final row twice), then:

   ```bash
   uv run review-agent end {pr1} --dry-run 2>/dev/null; echo "exit $?"
   ```

   ```
   Pull request  https://github.com/{name}/pull/13  (open)
   Head          end-1 @ 2eed17b324a17aa135023ddb0d0869226adaf642
   Rounds        1 of 1, the last finished
   Threads       1 answered, 1 resolved
   Checks        SUCCESS
   Merge state   CLEAN
   Decision      pass: the checks passed and the merge state is clean
   Result        Would pass: record ready; to merge passing pull requests, set merge_method (one of "merge", "squash", "rebase") in [repositories."github.com/{name}"] of {home}/.config/review-agent/config.toml
   ```

   Exit 0; the record comment's `updated_at` is unchanged. Without `--dry-run` the same lines print with `Result        Ready: the checks passed and the merge state is clean; to merge …`, exit 0, and the record comment's last round gains `"outcome":{"result":"ready","head":"2eed17b…","reason":null,"decided_at":"…"}`. A third run prints `error: the pull request ended: ready`, exit 1.

4. **The watcher leaves it alone.** The watcher needs a `[watch]` table with `poll_seconds` (slice 103), so add `[watch]` / `poll_seconds = 30` at the end of the file first.

   ```bash
   uv run review-agent watch --once --dry-run 2>/dev/null; echo "exit $?"
   ```

   ```
   watching github.com: github.com/{name}
   2026-12-02T00:20:55Z  https://github.com/{name}/pull/13  no round: https://github.com/{name}/pull/13 has had 1 rounds; the limit is 1
   ```

   Exit 0, and no `would end:` line.

5. **A hand-off by the end rule.** Open `{pr2}`, run `uv run review-agent respond {pr2}` (round 1 answers and resolves its thread), then unresolve the thread. The "Unresolve conversation" button does it, or:

   ```bash
   gh api graphql -f query='mutation{unresolveReviewThread(input:{threadId:"{thread id}"}){thread{isResolved}}}'
   ```

   Wait with `gh pr checks {pr2} --watch`, then `uv run review-agent watch --once 2>/dev/null; echo "exit $?"`:

   ```
   watching github.com: github.com/{name}
   2026-12-02T00:22:50Z  https://github.com/{name}/pull/13  no round: https://github.com/{name}/pull/13 has had 1 rounds; the limit is 1
   2026-12-02T00:22:57Z  https://github.com/{name}/pull/14  end: handed to a person (1 thread a round answered is unresolved)
   ```

   Exit 0. The record's last round has `"outcome":{"result":"handed_to_person",…,"reason":"1 thread a round answered is unresolved",…}`.

6. **A merge nobody started.** In the scratch section add `merge_method = "squash"` (`poll_seconds` is already set by step 4). First `uv run review-agent watch --once --dry-run 2>/dev/null`: two `no round:` lines (13 and 14) and no `would end:` line. Close any scratch pull request that a `would end:` line names. Then open `{pr3}` and run `uv run review-agent watch`, output to a file under a `mktemp -d` directory. This run allows no background shell, so a script started the watcher as its child in its own process group (`start_new_session=True`), polled the file until it held `end: merged`, and sent `SIGINT` to the group; the watcher exited 130. The file held the two `no round:` lines, then:

   ```
   2026-12-02T00:23:24Z  https://github.com/{name}/pull/15  run: review PRR_kwDOV-kS5s8AAAABbiDaew by github-actions, submitted 2026-12-02T00:23:20Z
   (the round's report)
   2026-12-02T00:24:55Z  https://github.com/{name}/pull/15  end: merged at 5b53e3cf59ea4045ccd55a3abee453062bc5bc21
   ```

   The poll after the round ran found the workflow already finished, so no `waiting:` line appeared; the rule applies in the next poll (30 s later), never in the poll that ran the round. `gh pr view {pr3} --json state --jq .state` prints `MERGED`.

7. **The measure.**

   ```bash
   uv run review-agent report 2>/dev/null; echo "exit $?"
   ```

   ```
   Reviewed      10
   Handed        4
   Ended outside 4
   Ready         1
   Merged        1
   In loop       0
   Share         80.0%  (8 of 10 reached a person)

   Handed to a person:
     https://github.com/{name}/pull/14  1 thread a round answered is unresolved
     https://github.com/{name}/pull/10  checks failed twice: `false`
     https://github.com/{name}/pull/7  writing the review request to @copilot on github.com/{name}#7: gh reported success, but GitHub recorded no review request
     https://github.com/{name}/pull/3  the run that started this round did not finish; its threads may be unanswered
   ```

   Exit 0. `{pr1}` is ready, `{pr2}` handed, `{pr3}` merged; the seven earlier pull requests with a record are three handed (3, 7, 10) and four ended outside (closed without an outcome). Ready is not in the share's numerator.

8. **Put the configuration back** with `cp ~/.config/review-agent/config.toml.before-slice-104 ~/.config/review-agent/config.toml`, and check that no `review-agent watch` process is running.

Not in the walkthrough: a failing check, a head with no check state, a blocked merge state, a merge the host refuses, and a push after the last round. The tests cover them with recorded fixtures and the recording host.

### Test Cases

- A round record that cannot be read: refused, naming the error; nothing written.
- The record holds fewer rounds than the limit and the last, finished, has a `head_after`: refused, waits for a review.
- The same with no `head_after`: the rule applies.
- The record holds more rounds than a lowered `round_limit`: the rule applies.
- The last round is `started`, or `handed_to_person`: refused, nothing written.
- The last round has the outcome `ready`: `end` refused with `the pull request ended: ready`, nothing written.
- A pull request with no round record: refused, and neither the threads nor the readiness are read.
- A pull request that is closed, merged or from a fork: refused.
- The head differs from the last round's `head_after`: hand-off. From its `head_before` when it pushed nothing: hand-off.
- A thread with a `fixed` verdict in round 1 is unresolved after round 2: hand-off, counting one.
- An unresolved thread by an allowed reviewer that no round answered, everything else clean: pass.
- A thread id in the record that the pull request no longer has: not counted as unresolved.
- A draft: hand-off, whatever the checks say.
- A readiness response whose merge state is `DRAFT`: read without error; the decision is the draft's hand-off.
- Check state `PENDING`, and `EXPECTED`: wait, no write. Merge state `UNKNOWN` with passing checks: wait.
- Check state `FAILURE` with merge state `UNSTABLE`: hand-off naming the checks.
- Merge state `BLOCKED`, `BEHIND`, `DIRTY` with passing checks: hand-off naming the state.
- Merge state `HAS_HOOKS` with passing checks: pass.
- No check state (`null` rollup) and `CLEAN`: hand-off naming the missing check state; with `merge_method` set, no `merge` call.
- Pass, `merge_method` set, the merge exits non-zero and the pull request reads as open: outcome `handed_to_person` with the error's first line; no second attempt on the next poll.
- Pass, the merge call times out and the pull request reads as merged: outcome `merged`. It times out and the pull request reads as open: outcome `handed_to_person`; no second attempt on the next poll.
- Pass, the merge exits 0 and the pull request reads as open: outcome `handed_to_person`.
- Pass, merged, and the write of `merged` fails: the error is raised; the record holds `merging`; `classify_ending` gives `merged`.
- The outcome `merging` on a merged pull request: `end` refused as merged, not open, nothing written; `classify_ending` gives `merged`.
- The outcome `merging` on an open pull request: outcome `handed_to_person`; no readiness read and no `merge` call. In a dry run: no write.
- A readiness read fails: raised, nothing written, and the next poll applies the rule.
- A round written after an outcome: the new round has no outcome and the earlier round keeps its own.
- `respond` by hand on a record with an outcome that holds `round_limit` rounds: refused by the limit; the outcome stays.
- The watcher, a waiting pull request over three polls with pending, pending, success: `waiting:` printed once, then `end:`; one outcome write.
- The watcher, a pull request whose round ran in this poll and pushed nothing: no end line and no outcome in that poll; the next poll applies the rule.
- The watcher's first poll on an open pull request whose record, written before this slice, ends in a finished round that pushed nothing: the rule is applied and the outcome written.
- The watcher's dry run on a pull request that would pass, with `merge_method` set: `would end:`; the recording host shows no write and no `merge` call.
- An unattended `run_round` on a record with an outcome: `RoundRefusedError`, nothing written. Not unattended: the round starts.
- `classify_ending`: a handed round followed by a finished round and an outcome `merged`: `handed_to_person`.
- `classify_ending`: finished rounds and the outcome `handed_to_person`: `handed_to_person`.
- `classify_ending`: round 1 with the outcome `handed_to_person`, then a finished round 2 by `respond` with the outcome `ready`: `handed_to_person`.
- `classify_ending`: finished rounds and the outcome `ready`: `ready`.
- `classify_ending`: a `started` last round on an open pull request: `in_loop`. On a closed one: `handed_to_person`.
- `classify_ending`: finished rounds, no outcome, pull request merged: `ended_outside`.
- A ready decision in a section with no `merge_method`: the `end` report and the watcher's `end: ready` line name the key, every `MergeMethod` value, the section and the configuration path.
- `report` with two configured repositories, one with `merge_method` set: only the other is listed as not merging. With both set: no such list.
- `report` with no reviewed pull request: zero counts, no share, exit 0.
- `report` with a pull request whose record cannot be read: listed on its own line, on neither side of the share, exit 1.
- `report` with a pull request whose latest hand-off has no reason: counted as handed to a person, listed on its own line with the unreadable records, exit 1; the other pull requests are counted.
- A listing whose `issueCount` is more than the nodes read: `HostError`; `report` prints the `error:` line and no counts, exit 1.

## Risk Assessment

### Technical Risks

- **A hand-off before the checks exist.** For a few seconds after a push a commit has no check state. The rule applied then hands the pull request to a person (D2, row 5), though its checks would have passed.
- **A merge with threads nobody answered.** A review that arrives after the last round leaves unresolved threads that no round answers, and at the limit none will. Under D2 the pull request still passes, and with `merge_method` set it is merged with those threads open.

### Mitigation Strategies

- The watcher never applies the rule in the poll that ran the round (D6), so at least one interval passes first. `end` by hand straight after a push is a person's own call. The error is on the safe side: nothing is merged, and the hand-off names the missing check state.
- The second risk is accepted: the Project Manager ruled that such threads do not block a pass (D2). A repository that requires resolved conversations reads `BLOCKED` with them open, which is a hand-off.

## Implementation Notes

### Development Approach

Suggested order:

1. `Outcome`, the round's field, its render and parse, and the writer (D4).
2. `merge_method` (D3).
3. `read_merge_readiness` and `merge`, with fixtures recorded from github.com.
4. `check_loop_ended` and `decide_end` (D1, D2).
5. `end_pull_request`, the report and the `end` command (D3, D5, D7).
6. `check_unattended_round` and the watcher (D6).
7. `list_pull_requests`, `classify_ending`, `collect_measure`, the report and the `report` command (D8).
8. The verification walkthrough.

Effort: 3/5.
