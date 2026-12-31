---
docType: devlog
project: review-agent
dateCreated: 20261123
dateUpdated: 20261231
---

# Development Log
A lightweight, append-only record of development activity. Newest entries first.
Format: `## YYYYMMDD` followed by brief notes (1-3 lines per session). Update `dateUpdated` whenever you add an entry.
---

## 20261231
- Slice 110: the base merged to `main` (2a9fa05), and part 2, the shared instance, built on the slice branch (tasks 19 to 42): the app's sign-in, the two settings files, the job's own home, the daily limit, the shared pass, the `list` mode, the report and the guides. Suite 1518 passed, 38 skipped; container tests 38 passed on a GitHub runner; code review CONCERNS, all six findings fixed. One live model call of the `list` kind changed nothing. Walkthrough steps 1 to 3 done; steps 4 to 8 wait for a GitHub App's key and a model account.
- The settings file is on the scratch repository's `main` since its pull request 25.
- Pinned `squadron-ai==0.26.17` (PR 3 of the public repository, review PASS). Suite 1150 passed, 24 skipped; worker child run live on macOS: file fixed.

## 20261230
- Slice 110: tasks written (pipeline P5, run `run-20261230-p5-7b70a533`) in two files, and part 1, the base, built on the slice branch: participants, host credentials, one directory for each job, the workspace's credentials and commit identity, the settings source, the instance. One person's behavior is unchanged. Suite 1150 passed, 23 skipped; container tests 23 passed on a GitHub runner; code review PASS; one real round on scratch pull request 24. Part 2, the shared instance, not started.
- Checked with the container, for the first time under the new name: the image builds and runs. Docker Desktop still does not answer on this machine, so the `test` stage was run by a throwaway workflow on the scratch repository.
- Pinned `squadron-ai==0.26.15` (PR 2 of the public repository, review PASS), which lets `sq review pr --post` work with an app's token. Worker child run live on macOS: file fixed.

## 20261229
- Published: the repository is public, with a README. The history of the planning documents and guides starts at the publication, so commit ids quoted in older documents and entries, and pull requests 2 and 3, are from before it and are not in this repository.
- Slice 110 `one-shared-instance-as-a-github-app` designed ahead of slice 109 (pipeline P4, run `run-20261229-p4-acbf7ed0`; reviews FAIL twice, valid findings fixed, no third review by the PM's standing answer). Slices 111 (several teams) and 112 (ask from the pull request) added to the plan. Architecture, slice 109 and the agent system reference edited to match. Implementation not started.
- Checked on the scratch repository with a workflow's token: with `contents: read` it can comment and reply, not resolve or push; with `contents: write` it can also resolve, push and merge. `viewerPermission` is null for an app. A Copilot review asked for that way exits 0 and is not recorded.
- Renamed `agent-review` to `agent-pr-responder` in PR 3 (review PASS, merged as 6bcc20f): package, command, configuration and state directories, container paths and the GitHub repository. Round records under the old marker are still read. Suite 1088 passed, 19 skipped. The container was not rebuilt: Docker Desktop answered with an error. The local folder stays `agent-kit` and the Context Forge project `review-agent`.
- Slice 109 `start-squadron-reviews` designed (pipeline P4, run `run-20261229-p4-21a9a624`; reviews FAIL, then CONCERNS, findings addressed by hand). The app part waits for squadron#459. Implementation not started.
- Checked on the scratch repository: `sq review pr --judge --dry-run` runs from a shared clone at the base branch with 0.26.10 and 0.26.11; an installation token cannot call `GET /user` and `viewer` answers `{app}[bot]`.
- Added `user/reference/010-reference.agent-system.md` and Squadron's merge checks in `.squadron.toml`.
- Added CI (`.github/workflows/ci.yml`: format, lint, types and tests on Python 3.12 and 3.13, on pushes to `main` and on pull requests) and pinned `squadron-ai==0.26.12`, in PR 2 (review PASS, merged as 203370a). Suite 1087 passed, 19 skipped; worker child run live on macOS. Container not rebuilt.

## 20261227
- Pinned `squadron-ai==0.26.10`. Suite (1087 passed, 19 skipped), ruff and pyright pass; worker child run live on macOS: file fixed, no process left. Container not rebuilt.
- Added slice 109 (start Squadron reviews) to the slice plan; its design has not started.
- Pinned `squadron-ai==0.26.9`, a security fix for Squadron's own review and judge calls. Suite (1087 passed, 19 skipped), ruff and pyright pass; worker child run live on macOS: file fixed, no process left.
- The fix does not cover our worker: run live on macOS, it read a file outside its worktree. On a plain machine it reads what the operator can; the container's second user is the limit. Rounds run only on the operator's own pull requests, never on forks. Container not rebuilt with 0.26.9.
- Pinned `squadron-ai==0.26.8` (was 0.26.0); 0.26.5 to 0.26.7 cannot be installed with `typer==0.29.2`. Suite (1087 passed, 19 skipped), ruff and pyright pass. Worker child run live on macOS (profile `sdk`, model `claude-sonnet-5-5`): file fixed, no process left; a `kill` of an outside process was refused and one of its own child succeeded.
- Container: image builds, `tests/container` 19 passed. Docker Desktop's kernel is 6.10.14, so Squadron's kill protection is off there and it logs one warning. Not run: a signed-in worker in the container, or any kernel with the protection on.

## 20261222

**p456: devlog-11**
- design-0:cf-op-0: PASS
- design-0:cf-op-1: PASS
- design-0:cf-op-2: PASS
- design-0:dispatch-3: PASS
- design-0:review-4: PASS (verdict: CONCERNS)
- design-0:checkpoint-5: PASS
- design-0:commit-6: PASS
- revise-design:dispatch-0: PASS
- revise-design:commit-1: PASS
- tasks-2:cf-op-0: PASS
- tasks-2:cf-op-1: PASS
- tasks-2:cf-op-2: PASS
- tasks-2:dispatch-3: PASS
- tasks-2:review-4: PASS (verdict: CONCERNS)
- tasks-2:checkpoint-5: PASS
- tasks-2:commit-6: PASS
- revise-tasks:dispatch-0: PASS
- revise-tasks:commit-1: PASS
- summary-4:summary-0: PASS
- compact-5:compact-0: PASS
- summary-6:summary-0: PASS
- branch-7:branch-0: PASS
- implement-8:cf-op-0: PASS
- implement-8:cf-op-1: PASS
- implement-8:cf-op-2: PASS
- implement-8:cf-op-3: PASS
- implement-8:dispatch-4: PASS
- implement-8:review-5: PASS (verdict: CONCERNS)
- implement-8:checkpoint-6: PASS
- implement-8:commit-7: PASS
- close-out:dispatch-0: PASS
- revise-code:dispatch-0: PASS
- revise-code:review-1: PASS (verdict: PASS)
- revise-code:commit-2: PASS

- Slice 108 `answer-squadron-reviews` implemented. Walkthrough on scratch pull request https://github.com/ecorkran/review-agent-scratch/pull/21, K = 2: step 1 checks pass (1087 passed, 19 skipped); 2 two threads posted; 3 three findings, two `[squadron]`; 4 two findings, `started by: nobody`, one left out; 5 `would run: Squadron review PRR_kwDOV-kS5s8AAAABgekGhg`; 6 round 1, three replies, fixed and pushed; 7 `no round`; 8 round 2 named `PRR_kwDOV-kS5s8AAAABgek_RQ`; 9 pull request closed, branch deleted, config restored.
- Differed from the design: the dry run also lists older open scratch pull requests (#13, #14); Squadron's second review left two findings in its summary only, besides the two threads.
- Pinned `squadron-ai==0.26.0` (was 0.25.18), which brings `claude-agent-sdk` 0.2.204. Suite, ruff and pyright pass. Worker child run by hand as on 20261221 (profile `sdk`, model `claude-sonnet-5-5`, scratch repository): exit 0, file fixed, valid JSON answer, no child process left.

## 20261221
- Pinned `squadron-ai==0.25.18` (was 0.24.38). Suite, ruff and pyright pass. Worker child run by hand as in slice 101 Task 27 (profile `sdk`, model `claude-sonnet-5-5`, scratch repository): exit 0, file fixed, valid JSON answer, no child process left.

## 20261202


**p6: devlog-4**
- branch-0:branch-0: PASS
- implement-1:cf-op-0: PASS
- implement-1:cf-op-1: PASS
- implement-1:cf-op-2: PASS
- implement-1:cf-op-3: PASS
- implement-1:dispatch-4: PASS
- implement-1:review-5: PASS (verdict: CONCERNS)
- implement-1:checkpoint-6: PASS
- implement-1:commit-7: PASS
- close-out:dispatch-0: PASS
- revise-code:dispatch-0: PASS
- revise-code:review-1: PASS (verdict: CONCERNS)
- revise-code:commit-2: PASS
- revise-code:dispatch-3: PASS
- revise-code:review-4: PASS (verdict: CONCERNS)
- revise-code:commit-5: PASS

### Slice 105: One person per instance in a container — walkthrough done
- Live walkthrough (Task 21) on `ecorkran/review-agent-scratch`, Docker Desktop for macOS. Pull requests: 13 and 14 (slice 104's, left open; `no round:` lines only), 18 (`container-3`, `{pr}`) and 19 (`container-4`, `{pr2}`, closed after step 8). Pull requests 16 and 17 were opened from branches that `main` had since merged (PR 15 merged `end-3`) and were closed unused.
- Step 1: four checks passed (1022 passed, 19 skipped). Step 2: 19 container tests passed, none skipped. Step 3: both refusals print their `error:` line, `exit 1`. Step 4: `gh` signed in with `gh auth token | … gh auth login --with-token`; git identity from the host; the model sign-in by the Project Manager's interactive `/login` as the worker user.
- Step 5: worker `ls /root/.config` is `Permission denied`; `gh auth status` as worker is `You are not logged into any GitHub hosts`; `findings` printed the operator and the finding; the `/open/gh` mount is refused, `exit 1`. Step 6: dry run on 18 `exit 0`, empty stderr of errors, `find` empty. Step 7: the instance logged `watching`, `run: review PRR_… by github-actions`, a full round (fixed, pushed `bcb08fe`, thread resolved); `docker top` showed `claude` and `sq review code` under uid 10001 during the worker and init plus `review-agent` after; a second container's `respond` failed with `a run is in progress: another review-agent holds /var/lib/review-agent/lock`, `exit 1`. After it: `findings` showed `round 1 finished`, `end --dry-run` said `round 1 waits for a review`, `report` printed the measure. Step 8: `setup` leaving a `setsid sleep` and a read-only tree under `__pycache__`: `exit 0`, no warning, `find` empty. Step 9: `130 false`, not in `docker ps`.
- Differs from the design (walkthrough corrected): (1) `findings` takes the pull request URL, and a pull request a round has answered prints `Findings: 0`; (2) the `/open/gh` refusal reads `worker can read and write and enter /open/gh, which holds a sign-in: mount it under /root, which only root can enter`; (3) Claude Code keeps its session in the worker volume, in `/home/worker/.claude/.credentials.json` and `/home/worker/.claude.json`, not in `{config}`; the claude.ai `/login` shows a URL and takes a pasted code; (4) the own review exits 2 on a FAIL verdict and 0 on a pass, from one run to the next, and the round finishes either way; (5) `find` on `worktrees` fails with `No such file or directory` until a round has run; (6) a scratch pull request branch must be cut from the current `main`: one cut from a merged branch conflicts, and GitHub runs no workflow on it; the workflow can take a minute or two to start; (7) `end --dry-run` on a pull request waiting for a review is `error: round 1 waits for a review`, `exit 1`, as on a plain machine.
- Config copy before the walkthrough's `setup` change: `/tmp/config.toml.before-105`, restored after step 8.

## 20261201

**p6: devlog-4**
- branch-0:branch-0: PASS
- implement-1:cf-op-0: PASS
- implement-1:cf-op-1: PASS
- implement-1:cf-op-2: PASS
- implement-1:cf-op-3: PASS
- implement-1:dispatch-4: PASS
- implement-1:review-5: PASS (verdict: CONCERNS)
- implement-1:checkpoint-6: PASS
- implement-1:commit-7: PASS
- close-out:dispatch-0: PASS
- revise-code:dispatch-0: PASS
- revise-code:review-1: PASS (verdict: CONCERNS)
- revise-code:commit-2: PASS
- revise-code:dispatch-3: PASS
- revise-code:review-4: PASS (verdict: PASS)
- revise-code:commit-5: PASS

### Slice 104: End rule and the measure — in progress
- Readiness fixtures (Task 8) recorded from `ecorkran/review-agent-scratch`: `merge-readiness-passing.json` is pull request 11 (`CLEAN`, `SUCCESS`), `-failing.json` is 4 (`UNSTABLE`, `FAILURE`), `-no-checks.json` is 1 (`CLEAN`, null rollup), `-pending.json` is 3 after an empty commit (`UNSTABLE`, `PENDING`).
- Differs from Interfaces Required: (1) the scratch `review.yml` runs on `opened` only, so a push to a pull request never gets a check state: heads 3 and 6 to 10 read `CLEAN` with a null rollup, and the end rule would hand each to a person (D2 row 5). The scratch repository's `main` now also holds `checks.yml` (commit `88e7a59`), which runs on `opened` and `synchronize`; a pull request opened or pushed to after that has a check state. (2) A pending check reads merge state `UNSTABLE`, not `CLEAN`. (3) For a few seconds after a push the read gives `UNKNOWN` with a null rollup, then `CLEAN` with a null rollup, then `UNSTABLE` with `PENDING` (seen on 3, polling about once a second). (4) A closed pull request still reads `CLEAN` with `SUCCESS` (2).
- Listing fixtures (Task 20) recorded from `ecorkran/review-agent-scratch`: `authored-pull-requests-page-{1,2}.json`, 12 pull requests in two pages of 6 (`issueCount` 12), with `OPEN`, `CLOSED` and `MERGED` among them. No pull request was merged, so scratch pull request 12 (branch `merge-fixture`, one added line in `MERGED-FIXTURE.md`) was opened and squash-merged with `gh pr merge 12 --squash`. Owner and repository are replaced by `example-owner` and `example-repo-1`.
- Live walkthrough (Task 25) on `ecorkran/review-agent-scratch`: `{pr1}`, `{pr2}` and `{pr3}` are pull requests 13, 14 and 15 (branches `end-1`, `end-2`, `end-3`). Config copy: `config.toml.before-slice-104`, restored in step 8. Before: pull requests 1, 3, 6, 7, 8, 9, 10 and 11 closed.
- Step 1: four checks passed (942 tests). Step 2: `merge_method = "fast"` gave `error: … merge_method: Input should be 'merge', 'squash' or 'rebase'`, exit 1. Step 3: `end --dry-run` right after `respond` gave `error: round 1 waits for a review`, exit 1; after `round_limit = 1` and the checks, the dry run reported would-pass (1 answered, 1 resolved, `SUCCESS`, `CLEAN`), exit 0, comment unchanged; `end` wrote outcome `ready`; a third run gave `error: the pull request ended: ready`, exit 1. Step 4: `watch --once --dry-run` printed `no round: … has had 1 rounds; the limit is 1` for 13 and no `would end:`.
- Step 5: after `respond` on 14 and an `unresolveReviewThread` mutation, `watch --once` printed `end: handed to a person (1 thread a round answered is unresolved)`, exit 0, outcome `handed_to_person`. Step 6: with `merge_method = "squash"` the dry run named no pull request; the watcher ran round 1 on 15 (`run:` line), then 91 s later printed `end: merged at 5b53e3c…`; `gh pr view 15` printed `MERGED`; SIGINT gave exit 130. Step 7: `report` gave Reviewed 10, Handed 4, Ended outside 4, Ready 1, Merged 1, In loop 0, Share 80.0% (8 of 10); the earlier seven are three handed (3, 7, 10) and four ended outside. Step 8: config restored, no watcher running.
- Differs from the design (walkthrough corrected): (1) `poll_seconds` goes in a `[watch]` table, not the scratch section; (2) `request_review_from` is removed from the scratch section for the run, as in slice 103; (3) this run allows no background shell, so step 6's watcher was started by a script in its own process group and sent `SIGINT` to the group; (4) no `waiting:` line appeared in step 6, because the checks had finished before the next poll; (5) `{pr2}` and `{pr3}` were opened only at their step, so a poll could not run their round early; (6) the watcher's round report goes to stdout, not only the lines.

## 20261130


**p6: devlog-4**
- branch-0:branch-0: PASS
- implement-1:cf-op-0: PASS
- implement-1:cf-op-1: PASS
- implement-1:cf-op-2: PASS
- implement-1:cf-op-3: PASS
- implement-1:dispatch-4: PASS
- implement-1:review-5: PASS (verdict: CONCERNS)
- implement-1:checkpoint-6: PASS
- implement-1:commit-7: PASS
- close-out:dispatch-0: PASS
- revise-code:dispatch-0: PASS
- revise-code:review-1: PASS (verdict: CONCERNS)
- revise-code:commit-2: PASS
- revise-code:dispatch-3: PASS
- revise-code:review-4: PASS (verdict: CONCERNS)
- revise-code:commit-5: PASS

### Slice 103: Notice reviews — implemented; walkthrough done
- `review-agent watch` polls the operator's open pull requests and runs a round when a review is due. Tasks 1-19 done.
- Live walkthrough (Task 20) on `ecorkran/review-agent-scratch`: `{pr1}` to `{pr4}` are pull requests 8, 9, 10 and 11 (branches `average-5` to `average-8`).
- Step 1: the four checks passed (779 tests). Step 2: `watch --once` with no `[watch]` table named `watch.poll_seconds`, exit 1; `findings` gave the same output with and without the table. Step 3: the dry run showed `would run:` for 8, `no round:` for 1, 3, 6 and 7, exit 0; nothing changed on 8.
- Step 4: `watch` ran round 1 on 8 (pushed `b56c0d3`), printed one `no round:` line, then nothing; 9, opened while it ran, got its `run:` line 36 s after the review and round 1 pushed `e184368`; both threads resolved with one `finished` record each; `SIGINT` gave exit 130. Step 5: `checks failed twice`, exit 1, head of 10 unchanged; the next poll gave `no round: round 1 was handed to a person`, exit 0. Step 6: `respond` on 10 ran round 2 to `finished` (`e977a93`); the dry run named no due review. Step 7: dry run on 11 exit 0, no worktree left. Step 8: the configuration was put back; the copy is `config.toml.before-slice-103` beside it.
- Differs from the design (walkthrough corrected): (1) step 7's `setup` command left an untracked file, which a round refuses (`changed files in the worktree`); the read-only tree now goes under the ignored `__pycache__/`; (2) `remove_tree` logs a `cannot remove …, restoring the owner's permissions` warning before its retry, which is expected, so the step now looks for no `error:` line; (3) the time to a `run:` line is one interval plus the time the poll takes to reach that pull request (about 2 s for each one ahead of it), not 30 s; (4) `watch` prints no `error:` line for a failed round: the reason is in the report; (5) step 4 was run by a script that started the watcher as its child in its own process group and sent `SIGINT` to the group, because this run allows no background shell.
- Design D5 corrected during implementation: a `SIGTERM` during the worker leaves no record, because the `started` record is written only after the worker's work; the next poll decides again.
- Seen, not changed (from slice 101): a setup refused for changing the worktree prints its command twice in the `error:` line, and ends `its output ends:` with nothing after it.
- Pull requests 1, 3 and 6 to 11 are open on the scratch repository; 11 still has an open finding.

**p6: devlog-4**
- branch-0:branch-0: PASS
- implement-1:cf-op-0: PASS
- implement-1:cf-op-1: PASS
- implement-1:cf-op-2: PASS
- implement-1:cf-op-3: PASS
- implement-1:dispatch-4: PASS
- implement-1:review-5: PASS (verdict: CONCERNS)
- implement-1:checkpoint-6: PASS
- implement-1:commit-7: PASS
- close-out:dispatch-0: PASS
- revise-code:dispatch-0: PASS
- revise-code:review-1: PASS (verdict: CONCERNS)
- revise-code:commit-2: PASS
- revise-code:dispatch-3: PASS
- revise-code:review-4: PASS (verdict: CONCERNS)
- revise-code:commit-5: PASS

### Slice 102: Write the round — complete
- Walkthrough run again after the two fixes, on new scratch pull requests 6 (`average-3`) and 7 (`average-4`); every step gave the results now in the slice design. The four checks passed (667 tests).
- Step 7.3 on the fixed code: round 2 pushed `f73c7e4`, replied and resolved, then GitHub dropped the `@copilot` request and the round ended `handed_to_person`, exit 1. A request GitHub does record is still untested live.
- Pull requests 4 and 5 were opened with an empty `calc.py` (zsh read `$first:calc.py` as a modifier) and closed. 1, 3, 6 and 7 are open. The operator's `config.toml` was put back as it was before this run.

### Slice 102: Write the round — implemented; walkthrough done (7.3 not testable on this account)
- `respond` writes the round: record, push, replies, resolves, review request, hand-offs. Tasks 1-36 done.
- Live walkthrough (Task 37) on `ecorkran/review-agent-scratch`. `{pr1}` is pull request 1; `{pr2}` is https://github.com/ecorkran/review-agent-scratch/pull/3 (branch `average-2`; number 2 was taken by the hand-run mutation fixtures).
- Step 1: the four checks passed. Step 2: `findings` named `crashed_round_age_seconds` for both sections. Step 3: dry run, then round 1 pushed `231bdea` (parent the old head, author and committer the operator's git identity, diff as printed), thread replied and resolved, one record comment, exit 0. Step 4: `nothing: no review to record`, comment unchanged. Step 5: `checks failed twice`, exit 1, head unchanged, no reply, round 1 `handed_to_person` with the workflow's `review_id`. Step 6: refused while young; with age 1, `closed round 1: handed to a person (crashed)`, exit 0.
- Step 7.1: `Would do` held `requested a review from @copilot`. Step 7.2: with the ruleset, `review not requested: a push already brings a review`; the response is `tests/fixtures/github/rules-copilot-on.json`. Step 7.3 (ruleset deleted first): round 2 pushed `b2956f6`, printed `requested a review from @copilot`, exit 0, but GitHub recorded no request: `reviewRequests` and `requested_reviewers` empty, no `review_requested` timeline event, no Copilot review.
- Evidence for 7.3: the same `gh pr edit --add-reviewer @copilot` run with `GH_DEBUG=api` sends `requestReviewsByLogin` with `botLogins: ["copilot-pull-request-reviewer[bot]"]` and gets success with no errors. A search found no pull request by the operator that Copilot reviewed. Likely Copilot code review is not available on the account (not confirmed).
- Differs from the design: (1) the whole file is validated, so every section needs `crashed_round_age_seconds`, not only the scratch one; (2) a dry run's review line reads `requested a review from …`, the same line as `Did` (D10), under `Would do`; (3) the ruleset was made and deleted through `gh api repos/{name}/rulesets`, which works on the private repository; (4) a successful `gh pr edit --add-reviewer @copilot` does not show that a request was made (D6), so `Did` can claim a request GitHub dropped.
- Not covered by the design: a SIGKILL of git can leave `{state_dir}/index.lock`, and D4 removes only `index`, so every later run would fail until a person deletes the lock.
- Fixed after the walkthrough: `request_review` confirms the request by a new `ReviewRequestedEvent` id on the timeline (read before and after `gh pr edit`), so a dropped request is a hand-off; `tree_id` removes a leftover `index.lock` before building the index. PM accepted 7.3 as not testable on this account.
- The scratch section of `config.toml` keeps the walkthrough's values; the file as it was is `config.toml.before-slice-102` beside it.

## 20261129
### Slice 101: code review (verdict CONCERNS) answered
- Fixed: an invalid answer whose call changed the worktree now fails the round (its edits would sit under an answer that does not describe them); after a failure with an unchanged worktree the report says `Change  none`, not `not read`; attempt numbers defined once (`FIRST_ATTEMPT`, `SECOND_ATTEMPT`), round number computed once, `write_file` uses `TEXT_ENCODING`.
- Design amended to match the code: D10's `PermissionError`, D7's `rate_limit_event`, and the prerequisite (the `sdk` provider runs the Claude Code copy bundled with `claude-agent-sdk`, not `claude` on `PATH`). The `commondir` finding joins the slice 102 `.git` file entry in the slice plan.

## 20261127
### Slice 101: Judge and fix, dry run — in progress
- D10 differs: on macOS `os.killpg` raises `PermissionError` (EPERM) for a group whose remaining members are zombies, so the group kill ignores it as it ignores `ProcessLookupError`.
- Live walkthrough (Task 45) on the scratch pull request https://github.com/ecorkran/review-agent-scratch/pull/1 (Task 44: private, reviewer login `github-actions`, thread `PRRT_kwDOV-kS5s687i42`). All eight steps passed: 1 checks and help; 2 `cli/cli#15081` refused as merged, no clone; 3 `Left out` named `github-actions`, then one finding; 4 one `fixed` verdict, diff, would-do list, exit 0 (the private clone proves the `gh` credential helper); 5 head and comments unchanged, `Round record  none`, worktree directory empty; 6 `sq review code` accepted the unreferenced snapshot commit (exit 0) and a worker call followed; 7 SIGINT during the worker: exit 130, no report, no worker, no worktree, no marker; 8 `false` failed twice, report with verdict and diff, `error:` naming the check, exit 1.
- Step 8 found a bug, fixed with a test: after a failure the change was not read, so the report said `not read`. `prepare_round` now reads it after a failure when the clone still matches the snapshot taken at the round's start.
- D10 corrected: Ctrl-C ends `respond` with exit 130 and no message, not Click's `Aborted!` and exit 1. Typer 0.29.2 catches `KeyboardInterrupt` and raises `Exit(130)` before Click's handler; the design and walkthrough step 7 now say so.
- Worker child run by hand (Task 27) on 20261127: profile `sdk`, model `claude-sonnet-5-5`, Squadron 0.24.38, a scratch repository with `calc.py` and one invented finding (thread id `PRRT_scratch_1`). Exit 0 in about 10 s, the file was fixed, no child process remained. Its `final_message` is `tests/fixtures/worker/final-message.txt`, verbatim. No name was missing from D4's environment.
- Squadron 0.24.38 read for D7/D9: `composer.py` sequence, `resolve_effective_tools`, `tool_names.py` (`edit_file` is canonical), `_exit_on` (2 = FAIL, 1 = error) and `normalize_diff_spec` (an explicit `a..b` passes through) all match the design. One difference: the sdk provider also emits `rate_limit_event` messages with non-blank content, which `core/models.py` says consumers skip; the child skips them with the other non-prose types.
- Pinned `squadron-ai==0.24.38` (the pinned version; newest on PyPI on 20261127). `pydantic` and `typer` pins unchanged.

## 20261123
### Slice 100: Project scaffold and findings — complete
- `review-agent findings <url>` implemented: package scaffold, per-repository config, `gh api graphql` host reads with bounded paging, finding selection, round-record format, escaped report. 158 tests; walkthrough steps 1-8 pass on cli/cli#15081.
- PM waived the CI rule until a remote exists (slice 106) and deferred walkthrough step 9 until an own pull request has an unresolved Copilot thread.
- Code review: two revision rounds, final verdict CONCERNS (multi-line `reason` layout, Ctrl-C leaves `gh` running, round-record format split across two modules); left for follow-up.