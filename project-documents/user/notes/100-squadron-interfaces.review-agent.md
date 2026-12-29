---
docType: notes
layer: project
project: review-agent
audience: [human, ai]
description: What Squadron and gh offer the review loop, read from Squadron's source (version 0.24.37, commit 32089d9d) and from gh 2.102.0 on 20261122. Input for slice designs 100 to 102. Re-check a shape before depending on it.
dependsOn: [architecture/100-arch.review-loop.md]
dateCreated: 20261122
dateUpdated: 20261122
status: in_progress
---

# Squadron and gh: what the review loop can use

Read on 20261122 from Squadron's source at `~/source/repos/manta/squadron` (package `squadron-ai`, version 0.24.37, commit 32089d9d) and from `gh` 2.102.0. These are facts as read, not design. Squadron's interfaces are internal and change; re-read the named file before depending on a shape.

## Squadron's code-host layer

Public surface: `squadron.codehost` (`src/squadron/codehost/__init__.py`). Its docstring says deep imports into submodules are not the interface.

- **Building a host.** `build_github_host(runner)` returns a `GitHubCli` that serves github.com plus every host in the operator's `gh` hosts file. Used in `src/squadron/cli/commands/pr.py` with `SubprocessRunner()`.
- **Resolving a pull request.** The sequence in `src/squadron/cli/commands/pr.py`: `parse_target(text)`, then `list_remotes(runner, cwd)`, then `select_remote(parsed, remotes, host.serves_host)` to get a `RepositoryLocator`, then `host.resolve_pull_request(locator, parsed, cwd=repo_cwd)`. A target is a number, `owner/repo#number`, `repo#number`, a pull-request URL, a branch, or nothing (the current branch).
- **`ResolvedPullRequest`** has `record` (`PullRequestRecord`: `host`, `owner`, `repository`, `number`, `base_ref`, `head_ref`, `head_sha`, `url`), `title`, `body`, `state`, `author_login`, `base_sha`, `is_cross_repository`, `head_repository`, `linked_issue_numbers`.
- **Who the operator is.** `host.identify_operator(hostname)` returns `OperatorIdentity(host, login)`.
- **Marked comments.** `host.find_marked_comments(record, marker=...)` returns every top-level comment whose body contains the marker, oldest first, any author. `host.post_comment(record, body)` and `host.update_comment(record, comment_id, body)` write one.
- **Fetching the range.** `host.fetch_pull_request_refs(resolved, remote_name=..., cwd=...)` fetches base and head into local refs and returns a `FetchedRange` whose `head_ref` is the local ref to check out.
- **Review threads are not enough.** `host.list_unresolved_discussions(record)` returns `ReviewDiscussion(path, line, author_login, body, url)`: the first comment of each unresolved thread only, with no thread id. It cannot be used to reply on or resolve a thread. Its query is `REVIEW_THREADS_QUERY` in `src/squadron/codehost/github_queries.py`. The review loop needs its own query that also returns each thread's id, whether it is resolved and outdated, and every comment with its author.
- **Not present:** replying on a review thread, resolving a thread, requesting a review, reading check status, merging, pushing. Squadron's own rule is that it does not push (`commands/sq/pr.md`).

## Squadron's scratch worktree

`ScratchWorktree(runner, record, head_ref, run_id, checkout_cwd)` in `src/squadron/codehost/worktree.py`, exported from `squadron.codehost`. A context manager. It runs `git worktree add --detach <path> <head_ref>` from the checkout, initializes submodules, and removes the worktree on exit. `head_ref` is the local ref from `FetchedRange.head_ref`, not the pull request's remote branch name. The worktree is detached, so a commit made there is pushed by naming the remote branch explicitly.

## Running a model through Squadron

An example of creating an agent from a provider profile is `src/squadron/pr/composer.py`: `get_profile(name)`, `ensure_provider_loaded(profile.provider)`, `get_provider(profile.provider)`, then `provider.create_agent(AgentConfig(...))`, then `agent.handle_message(Message(...))` yielding messages, then `agent.shutdown()`. That example declares no tools and passes its tool list through `resolve_effective_tools`. `AgentConfig` (`src/squadron/core/models.py`) carries `cwd`, `allowed_tools`, `permission_mode`, `setting_sources` and `credentials`.

- Provider types: `sdk` (Claude Agent SDK, its own file and shell tools), `openai-oauth` (Codex, its own sandbox, refuses any tool list beyond reading files), `openai` (any OpenAI-compatible endpoint, Squadron's own tool loop and tools).
- The `sdk` provider's default permission mode is `acceptEdits`. It accepts a per-tool-call callback and hooks.
- Tool names differ between the `sdk` provider and Squadron's own tools.

## Squadron's reviews

- `sq review code --diff <ref> --cwd <dir>` reviews the change against a ref. `--output json` and `--no-save` exist. How a failing verdict is signalled (exit code or output) was not read.
- `sq review pr <target>` reviews a pull request over its fetched range.
- Squadron's `default_model` on this machine is set to an alias that is no longer known, so a review run without `--model` fails. Pass a model explicitly.

## gh

- `gh pr edit <n> --add-reviewer @copilot` requests a Copilot review. `gh` 2.102.0 states this is not supported on GitHub Enterprise Server.
- `gh` signs in per host (`gh auth login --hostname <host>`); Squadron's host layer passes `--hostname` on every call.

## Not verified

- The GraphQL mutations for replying on a review thread and resolving one. Their names and inputs must be taken from GitHub's GraphQL documentation or schema before use.
- Whether `squadron-ai` 0.24.37 is the version published on PyPI.
- Anything on GitHub Enterprise. Only github.com was available here.
