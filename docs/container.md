---
docType: guide
project: agent-pr-responder
slice: one-person-per-instance-in-a-container
dateCreated: 20261202
dateUpdated: 20261231
status: complete
---

# Running agent-pr-responder in a container

This runs one agent-pr-responder for one person in a Docker container, on that person's own machine or a LAN machine, using that person's GitHub sign-in.

For one instance that serves a team, follow [shared-instance.md](shared-instance.md). It uses the same image, with these differences: it signs in as a GitHub App, so there is no `gh` sign-in and no git identity (section 4); the model's sign-in comes from the environment and is not given to the setup and check commands; each job gets an empty home, so no `/home/worker` volume is mounted and a `providers.toml` there is not read; and it does not start without the worker user.

You need Docker, a `config.toml` that already works on a plain machine, and a GitHub account signed in with `gh` on the host (for the commands below that copy it) or able to sign in from the container.

## Why a container

agent-pr-responder runs a model (the worker) that edits files in a checkout. On a plain machine the worker runs as you and could read your sign-ins. In the container agent-pr-responder runs as root, and the worker runs as a second user, `worker`, who cannot enter `/root`, where the GitHub sign-ins and the configuration live. The worker has its own model sign-in under `/home/worker`.

## 1. Build the image

From the repository root:

```bash
docker build -t agent-pr-responder .
```

The build ends with the image tagged `agent-pr-responder`.

## 2. Choose a name and three directories

One instance belongs to one person, is named for that person, and has its own three mounts. The commands below use `PERSON` and `CONFIG`; set them once in your shell (bash or zsh):

```bash
PERSON=alice
CONFIG="$HOME/agent-pr-responder-$PERSON"
mkdir -p "$CONFIG/agent-pr-responder" "$CONFIG/git"
```

| In the container | Holds | Mounted as |
|---|---|---|
| `/root/.config` | `agent-pr-responder/config.toml`, `gh/` (the GitHub sign-ins), `git/config` (the commit identity) | the host directory `$CONFIG`, so you edit `config.toml` in place |
| `/home/worker` | the model sign-in, tool caches | the named volume `agent-pr-responder-$PERSON-worker` |
| `/var/lib/agent-pr-responder` | clones, worktrees, the run lock | the named volume `agent-pr-responder-$PERSON-state` |

The state directory must not be under `/root`, and the volume may be deleted while the container is stopped: the clones are made again.

Copy your configuration into place and add a `[watch]` table (the watcher refuses to start without `poll_seconds`):

```bash
cp ~/.config/agent-pr-responder/config.toml "$CONFIG/agent-pr-responder/config.toml"
```

```toml
[watch]
poll_seconds = 60
```

Keep only the repositories you want this instance to watch.

## 3. One shorthand for the commands

Every command below mounts the same three directories and drops the capabilities agent-pr-responder does not need. Define this function once; it is `docker run` with those options, and the rest of the line is yours:

```bash
ra() {
  docker run --rm --init \
    --cap-drop ALL --cap-add CHOWN --cap-add DAC_OVERRIDE --cap-add FOWNER \
    --cap-add SETUID --cap-add SETGID --cap-add KILL \
    --security-opt no-new-privileges \
    -v "$CONFIG":/root/.config \
    -v "agent-pr-responder-$PERSON-worker":/home/worker \
    -v "agent-pr-responder-$PERSON-state":/var/lib/agent-pr-responder \
    "$@"
}
```

The six capabilities are what root needs over the worker user: start a process as it (`SETUID`, `SETGID`), end its processes at a timeout (`KILL`), read and remove what it left (`DAC_OVERRIDE`, `FOWNER`), and give it the worktree (`CHOWN`). `no-new-privileges` means nothing in the container, the worker included, can gain more.

## 4. Sign in

**GitHub.** Interactively:

```bash
ra -it --entrypoint gh agent-pr-responder auth login --hostname github.com
```

or, with no prompt, from the sign-in the host already has:

```bash
gh auth token | ra -i --entrypoint gh agent-pr-responder auth login --hostname github.com --with-token
```

Repeat with another `--hostname` for each GitHub host you use. The sign-in is stored in `$CONFIG/gh/`, readable by root only inside the container.

**Commit identity.** The worker's commits use this name and email:

```bash
ra --entrypoint git agent-pr-responder config --file /root/.config/git/config user.name "Your Name"
ra --entrypoint git agent-pr-responder config --file /root/.config/git/config user.email "you@example.com"
```

**Model.** Claude Code runs as the worker user and keeps its sign-in in the worker volume (`/home/worker/.claude/.credentials.json` and `/home/worker/.claude.json`), not in `$CONFIG`:

```bash
CLAUDE=/opt/agent-pr-responder/.venv/lib/python3.12/site-packages/claude_agent_sdk/_bundled/claude
ra -it --user worker --entrypoint "$CLAUDE" agent-pr-responder
```

Sign in with `/login` (the claude.ai flow shows a URL, and the code it gives is pasted back at the prompt), then leave. To check afterwards:

```bash
ra --user worker --entrypoint "$CLAUDE" agent-pr-responder -p "Reply with OK."
```

It prints `OK` (possibly after an `[mcp-sdk] SEP-2352` notice from Claude Code, which is harmless); before signing in it prints `Not logged in · Please run /login`.

**Model, without `/login` in the container.** Instead, make a one-year token once on the host, where the browser returns to Claude Code by itself, and give it to the container. Run this on the host and approve in the browser:

```bash
claude setup-token
```

Keep the token it prints in a file only you can read, outside the image and outside `$CONFIG`:

```bash
install -m 600 /dev/null ~/.config/agent-pr-responder-model.env
echo "CLAUDE_CODE_OAUTH_TOKEN=<the token>" > ~/.config/agent-pr-responder-model.env
```

Then add `--env-file ~/.config/agent-pr-responder-model.env` to `ra` and to the start command in step 5. agent-pr-responder passes `CLAUDE_CODE_OAUTH_TOKEN` to the worker, and Claude Code uses it in place of a sign-in in the worker volume. The check above prints `OK` without any `/login`. Either way works; when the variable is not set, the worker uses the sign-in in its volume. Anyone who can run `docker inspect` on the instance can read the token, as they could the volume.

The worker reads Squadron's own configuration from its home too: a `providers.toml` of yours under `~/.config/squadron/` on the host is not seen, and a profile defined in one must be at `/home/worker/.config/squadron/providers.toml` in the worker volume (the built-in `sdk` profile this configuration uses needs none).

## 5. Start the instance

```bash
docker run -d --name "agent-pr-responder-$PERSON" --restart unless-stopped \
  --init --stop-timeout 60 \
  --cap-drop ALL --cap-add CHOWN --cap-add DAC_OVERRIDE --cap-add FOWNER \
  --cap-add SETUID --cap-add SETGID --cap-add KILL \
  --security-opt no-new-privileges \
  -v "$CONFIG":/root/.config \
  -v "agent-pr-responder-$PERSON-worker":/home/worker \
  -v "agent-pr-responder-$PERSON-state":/var/lib/agent-pr-responder \
  agent-pr-responder
```

The container runs `agent-pr-responder watch`. Read what it does:

```bash
docker logs -f "agent-pr-responder-$PERSON"
```

The first line is `watching {host}: {repository}`. Then each poll prints one `no round:` line for a pull request with nothing due, or a `run:` line followed by the report of a round. Reports go to stdout and the log to stderr; `docker logs` shows both.

If the configuration does not load or the startup check fails, the container exits 1, Docker restarts it with a back-off, and the reason is the last `error:` line of `docker logs`.

**Stop** it with:

```bash
docker stop "agent-pr-responder-$PERSON"
docker inspect --format '{{.State.ExitCode}} {{.State.Restarting}}' "agent-pr-responder-$PERSON"
```

which prints `130 false`. Between rounds it stops at once. During a round it ends the worker, removes the worktree and then exits, which fits inside the 60-second stop timeout; if it does not, Docker kills it and the next run clears what was left.

**Update** by rebuilding, removing the container and starting it again with the command above (the volumes and `$CONFIG` stay):

```bash
docker build -t agent-pr-responder .
docker stop "agent-pr-responder-$PERSON"
docker rm "agent-pr-responder-$PERSON"
```

## 6. Run a command in the instance

Use `ra` with the same mounts. A second `respond` while the watcher is in a round fails with `error: a run is in progress: another agent-pr-responder holds /var/lib/agent-pr-responder/lock`, `exit 1`; the lock is the state volume's.

```bash
ra agent-pr-responder respond https://github.com/OWNER/REPO/pull/1 --dry-run
ra agent-pr-responder findings https://github.com/OWNER/REPO/pull/1
ra agent-pr-responder end https://github.com/OWNER/REPO/pull/1 --dry-run
ra agent-pr-responder report
```

On a pull request whose last review a round has already answered, `respond --dry-run` ends `Would do  nothing: no review to record`, and `end --dry-run` says `error: round 1 waits for a review` (`exit 1`): the pull request is waiting for a new review. `respond` and `watch` need the worker user and the startup check below. `findings` and `report` read from GitHub and the state, and `end` takes only the run lock; none runs anything as the worker. Each prints what it prints on a plain machine.

## 7. What the worker can and cannot reach

The worker user, a model that edits files, cannot:

- enter `/root`, so it cannot read the GitHub sign-ins, the configuration file or the commit identity;
- see the process's environment or any token passed to the container (its own environment is built from nothing);
- write to the clone agent-pr-responder keeps; it gets the worktree only, handed to it for the round.

It can write its worktree, `/home/worker` and `/tmp`, and it can use the network. It is not a sandbox against network use.

Every `respond` and `watch` checks this at startup. If a sign-in is somewhere the worker can reach, agent-pr-responder refuses before any call to GitHub. For example, mounting the configuration outside `/root`:

```bash
docker run --rm --init \
  --cap-drop ALL --cap-add CHOWN --cap-add DAC_OVERRIDE --cap-add FOWNER \
  --cap-add SETUID --cap-add SETGID --cap-add KILL --security-opt no-new-privileges \
  -v "$CONFIG":/open -e GH_CONFIG_DIR=/open/gh \
  -v "agent-pr-responder-$PERSON-worker":/home/worker \
  -v "agent-pr-responder-$PERSON-state":/var/lib/agent-pr-responder \
  agent-pr-responder watch --once; echo "exit $?"
```

prints an `error:` line naming `/open/gh` (`worker can read and write and enter /open/gh, which holds a sign-in: mount it under /root, which only root can enter`) and `exit 1` on Docker Desktop for macOS. On Linux the bind mount keeps its owner, so this command gets past the check when `$CONFIG` is not readable by others; there the tests in `tests/container` are the proof.

Two refusals protect a half-set-up instance:

```bash
docker run --rm -e AGENT_PR_RESPONDER_WORKER_USER= agent-pr-responder watch --once; echo "exit $?"
docker run --rm --user worker agent-pr-responder watch --once; echo "exit $?"
```

The first says running as root needs `AGENT_PR_RESPONDER_WORKER_USER`; the second says agent-pr-responder is not root and cannot switch user; both `exit 1`.

## 8. Adding a toolchain

A repository's setup, checks and tests run in the worker's worktree, so the tools they need must be in the image. Build an image `FROM` this one. For example, one Debian package:

```bash
docker build -t agent-pr-responder-jq - <<'EOF'
FROM agent-pr-responder
RUN apt-get update \
    && apt-get install --no-install-recommends -y jq \
    && rm -rf /var/lib/apt/lists/*
EOF
docker run --rm --entrypoint jq agent-pr-responder-jq --version
```

Then start the instance with `agent-pr-responder-jq` as the image, in place of `agent-pr-responder`, in the command of section 5. Rebuild it after rebuilding `agent-pr-responder`.

## 9. More than one person

Each person gets their own instance: a name `agent-pr-responder-{person}`, their own `$CONFIG`, and their own two volumes. Two people never share a state volume or a `/home/worker`, because the model sign-in and the run lock are each one person's.

## 10. Remove an instance

Sign out of GitHub first, while the volumes and `$CONFIG` still exist (`ra` would make the volumes again), then remove everything:

```bash
ra --entrypoint gh agent-pr-responder auth logout --hostname github.com
docker rm -f "agent-pr-responder-$PERSON"
docker volume rm "agent-pr-responder-$PERSON-worker" "agent-pr-responder-$PERSON-state"
rm -r "$CONFIG"
```
