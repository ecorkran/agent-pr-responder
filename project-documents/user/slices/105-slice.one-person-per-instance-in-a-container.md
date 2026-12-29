---
docType: slice-design
slice: one-person-per-instance-in-a-container
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies:
- 103
interfaces:
- 106
dateCreated: 20261201
dateUpdated: 20261202
status: complete
turns: 24
promptTokens: 1651927
cachedTokens: 1476319
cacheWriteTokens: 175578
completionTokens: 49107
durationSeconds: 592.1
costUsd: 5.069365
usageRounds: 1
pricedRounds: 1
usageByModel:
  claude-fable-5-2:
    rounds: 1
    costUsd: 5.069365400000001
    completionTokens: 49107
---

# Slice Design: one-person-per-instance-in-a-container

## Overview

This slice adds a container image that runs `review-agent watch` for one person, and the code that makes the architecture's Authority rule hold inside it: everything run in the worktree (the setup command, the worker, the own review, the checks) runs as a second OS user that cannot read the person's host sign-ins.

```
docker run -d --name review-agent-{person} … review-agent
```

Strategic context: `user/architecture/100-arch.review-loop.md`, Authority and Identity and Deployment. This slice also decides how the worktree stays removable when the worker's files belong to another user (slice plan note on slice 105).

**This is not the shared service** (PM, 20261124). It is one container per person, on that person's own or LAN machine.

## Value

- **The worker's isolation is enforced by the operating system.** Run as a plain command, the worker shares a user with the `gh` sign-in and can read it. In the container it cannot, and review-agent refuses to start when it can.
- **A person runs the tool unattended with one command,** restarted by Docker, with their configuration and sign-ins kept outside the image.
- **Two long-standing gaps close in the container:** a process the worker started in another session is ended with the run (slice 101, D10 left it), and the worker cannot write to the clone at all.

## Technical Scope

**Included:**

- A `Dockerfile` and `.dockerignore` at the repository root: the image, and a test stage.
- Running a command as another OS user: `CommandRunner.run` gains `run_as`.
- The worker user: how it is named, when review-agent refuses to run, and the startup check that it cannot read the sign-ins.
- The worktree handed to the worker user, the worker user's environment, and ending the worker user's processes.
- `docs/container.md`: running one instance per person.

**Excluded:**

- The shared service, single sign-on, and several people in one container.
- Publishing the image to a registry, and CI (slice 106). The image is built from a checkout.
- Toolchains for the repositories a person configures. The image holds Python, `uv`, `git` and `gh`; a person whose checks need more builds an image `FROM` this one. The documentation says so.
- Compose files, health checks and resource limits. There is one container and no port.
- Any change to a round, to the watcher's decisions or to the configuration file.
- A second user outside a container. On a plain machine review-agent runs as before (D3).

## Dependencies

### Prerequisites

- Slice 103, complete: `review-agent watch`.
- Docker, to build and run the image. No new Python package.

### Interfaces Required

Checked on 20261201 in a container on Docker Desktop for macOS, run as root with D1's capabilities and `no-new-privileges`, holding a second user `worker`.

- **Running as the second user.** `subprocess.Popen(..., user=uid, group=gid, extra_groups=[])` from root started the child as `worker` with no capability (`CapEff` all zero) and `NoNewPrivs: 1`.
- **A sign-in under `/root`.** `/root` is mode 700. A directory bind-mounted at `/root/.config/gh` could not be read or listed by `worker`.
- **A bind mount does not protect by itself on macOS.** The same host directory, mode 700 with a file of mode 600, bind-mounted at a path outside `/root`, was readable by `worker`: Docker Desktop showed the file as owned by whoever read it. So the protection is the root-only directory above the mount, never the mount's own modes (D7, D8).
- **git as the worker.** In a worktree owned by `worker` whose administrative directory and clone belong to root, `git diff` failed with the isolated environment as it is today (git does not accept a repository another user owns). With `GIT_CONFIG_GLOBAL` naming a file that holds `safe.directory = {worktree}`, `git diff` and `git status` worked. `git commit` failed (the index lock is in the root-owned administrative directory), and writes to the clone's `hooks` and `config` were denied.
- **Root reads and removes what the worker made.** After `worker` left a directory tree of mode 000 with a file of mode 000 in it, root's `git add --all` with the round's repository variables staged every file, and `shutil.rmtree` removed the worktree at the first attempt.
- **`chown` without following links.** `os.chown(path, uid, gid, follow_symlinks=False)` on a link in the worktree that pointed at the sign-in changed the link and left the sign-in owned by root.
- **Ending the worker user's processes.** After `worker` started `setsid sleep` in the background, `os.kill(-1, SIGKILL)` run as `worker` ended it and nothing else; the container's first process stayed.
- **The commit identity from the mounted directory.** With `user.name` in `/root/.config/git/config` and no `/root/.gitconfig`, `git config --global --includes --get user.name` returned it, which is the read slice 102 makes.
- **The model sign-in.** Squadron's `sdk` profile uses "active Claude Code session credentials" and reads `providers.toml` under the home directory (`squadron/providers/profiles.py`, 0.24.38). `claude-agent-sdk` 0.2.189 holds the `claude` binary in its package (`claude_agent_sdk/_bundled/claude`). That Claude Code keeps its session under `HOME` on Linux is its documented behaviour and is not checked here.
- Not checked: signing `claude` in as the worker user inside a container, a worker call there, and where `gh auth login` keeps its token in a container. They need the PM's sign-ins and are steps 4 and 6 of the walkthrough.

## Architecture

### Component Structure

| File | Responsibility |
|---|---|
| `Dockerfile`, `.dockerignore` | The image and its test stage (D9, D11). |
| `docs/container.md` | Running one instance per person (D12). |
| `src/review_agent/process/os_user.py` | `OsUser`: name, uid, gid, home; `find_os_user` (D3). |
| `process/command_runner.py`, `process/subprocess_runner.py` (changed) | `run_as` (D2). |
| `worker_user/resolve.py` | `resolve_worker_user`: the variable, the refusals (D3). |
| `worker_user/check_isolation.py` | `check_worker_isolation`: what the worker user must not reach, and must (D7). |
| `worker_user/access_probe.py` | The child run as the worker user that reports what it can reach. |
| `worker_user/end_processes.py` | `end_worker_processes`, and the child that sends the signal (D6). |
| `workspace/give_tree.py` | `give_tree`: change a tree's owner without following links (D5). |
| `workspace/build_isolated_env.py` (changed) | The worker user's `HOME` and `USER`, and the git file (D4). |
| `workspace/workspace.py`, `workspace/worktree.py`, `workspace/end_run.py` (changed) | Hold the worker user; hand the worktree over; run as it; end its processes; `Workspace.check_isolation` (D7). |
| `errors.py` (changed) | `IsolationError`. |
| `cli.py` (changed) | `respond` and `watch` resolve and check the worker user through one function (D3). |
| `tests/container/` | Tests that need root and the worker user (D11). |
| `tests/` (changed) | The recording and replaying runners take and record `run_as`. Every caller of a changed signature (`Workspace`, `Worktree`, `build_isolated_env`, `end_run`) and every override of `CommandRunner.run` (`PushTimesOut`, `PushThenTimeout`, `FailingWorktreeAdd` among them) changes in the task that changes the signature. `tests/conftest.py` replaces the command line's worker-user function (D3). |

**Who runs what in the container.**

| Runs as root | Runs as the worker user |
|---|---|
| `review-agent` itself, every `gh` call, `git clone`, `fetch` and `push`, review-agent's own local git calls | everything through `Worktree.run`: the setup command, the worker child, the own review, each check |

The worker user holds the model credentials and no other. Root never runs a program from the worktree. It does three things there: changes the owner without following links, runs review-agent's own git calls (staging, diff, `commit-tree`), and removes the tree without following links. Those git calls run with hooks off and with no configuration the worker user can write (D4). Staging does run git's filters, as slice 102 has it: a `.gitattributes` the worker wrote can name a filter, and git runs one only when the clone's configuration defines it. In the container the worker user cannot write that configuration.

### Data Flow

**At the start of `respond` and `watch`** (where the workspace is built, before any host call):

1. `resolve_worker_user` reads the variable and the process's user (D3). On a plain machine it returns none and nothing below applies.
2. `Workspace.check_isolation` creates the state directory with `make_directory` and runs the probe as the worker user (D7). A failure ends the command with exit code 1.

**In a run** (`Workspace.open_worktree`), with a worker user:

1. Build the isolated environment, then end the worker user's processes (D6).
2. As before: empty the `isolation/gh` directory, check git's version, the marker, refresh the clone, add the worktree, read the administrative directory.
3. Write `isolation/gitconfig` with the worktree as a safe directory (D4).
4. Hand the worktree to the worker user (D5).
5. The round, unchanged. Each `Worktree.run` passes the worker user as `run_as`.
6. At the end, however it ended: end the worker user's processes, then `end_run` as before.

### State Management

One new file is kept in the state directory, `isolation/gitconfig`, rewritten on every run (D4). The three directories that live outside the image are D8's.

## Technical Decisions

### D1 — In the container review-agent runs as root, and the worker as an unprivileged user
Status: decided
- The container's main process is uid 0. The second user, `worker`, is created in the image with a fixed uid.
- review-agent needs four things over the worker user, and each is one of root's capabilities: start a process as it (`SETUID`, `SETGID`), signal its processes at a timeout (`KILL`), read and remove whatever it left (`DAC_OVERRIDE`, `FOWNER`), and give it the worktree (`CHOWN`). The documented `docker run` drops every other capability and sets `no-new-privileges`, so root here is those six capabilities inside one container, and the worker user can never gain any.
- The host sign-ins are safe from the worker because they are under `/root`, which is mode 700 (Interfaces Required). The model sign-in is the worker user's own (D4).
- Rejected: an unprivileged operator user that reaches the worker user through `sudo`. It cannot signal the worker's processes, so a timeout would leave the model running (the runner ignores `PermissionError` from the group kill, for macOS zombies); it cannot change the modes of the worker's files, so removal stays broken; and `sudo` is a setuid program, which rules out `no-new-privileges`.
- Rejected: one user with a shared group and a setgid worktree. The worker can change the modes of its own files.
- The architecture's Identity and Deployment section is edited to say this, with the host sign-ins in root's home and the model sign-in in the worker user's.

### D2 — `CommandRunner.run` gains `run_as`
Status: decided
- `run(argv, *, timeout, env=None, cwd=None, stdin_text=None, run_as: OsUser | None = None)`. With a user, `SubprocessCommandRunner` passes `user=uid`, `group=gid` and `extra_groups=[]` to `Popen`; without, it starts the child as today.
- One pure function builds those three `Popen` arguments from an `OsUser`, so the mapping is tested where no user can be switched.
- A start that the operating system refuses is the `CommandStartError` it is today.
- `Worktree.run` always passes `run_as`: the workspace's worker user, or none when there is no worker user. The two calls of D6 and D7 pass it too. `run_git` never does: review-agent's own git calls stay root's.
- The group kill, the timeout and stdin are unchanged. The stdin file is opened by root and inherited.

### D3 — The image names the worker user; review-agent refuses a half-set-up instance
Status: decided
- The user's name comes from the environment variable `REVIEW_AGENT_WORKER_USER`, which the image sets. It is not a key of the configuration file: the file is the person's, and a person who left the key out would run the worker as root next to the sign-ins.
- `resolve_worker_user(parent_env, effective_uid, find_user)` decides, and an empty value counts as not set:

  | Process user | Variable | Result |
  |---|---|---|
  | not root | not set | none: a plain command, as slices 100 to 104 run |
  | root | not set | `IsolationError`: running as root needs the variable |
  | not root | set | `IsolationError`: review-agent is not root and cannot switch user |
  | root | names no user | `IsolationError` naming the value |
  | root | names a user whose uid is 0 | `IsolationError` |
  | root | names another user | that `OsUser`, from the system's user database |

- `respond` and `watch` resolve it where they build the workspace. `findings`, `report` and `end` run nothing in a worktree and do not read it; `end` takes only the run lock and builds its workspace with no worker user.
- The variable's name is one constant. `find_user` is `find_os_user` in the command line and a stub in tests. `find_os_user(name)` looks the name up with `pwd.getpwnam`, builds the `OsUser` from the entry, and returns none for the `KeyError` of an unknown name.
- `IsolationError` is a `ReviewAgentError`, so the command line prints it as an `error:` line and exits 1.
- **The refusal lives in the command line.** A `Workspace` given no worker user runs commands as the process's own user, as on a plain machine; it does not look at the process's uid. `respond` and `watch`, the only commands that open a worktree, build theirs through `_round_workspace`, which resolves the user first. Another caller of `open_worktree` must do the same.
- **Tests of the command line.** `respond` and `watch` resolve and check through one function in `cli.py`. `tests/conftest.py` replaces it for the whole suite with one that returns no worker user, so the suite passes when run as root. The tests of that function itself, and `tests/container`, use the real one.

### D4 — The worker user's environment
Status: decided
- `build_isolated_env` takes the worker user. With one, `HOME` is that user's home and `USER` its name, in place of the parent's; everything else in slice 101's D4 list is as it was. The parent's `HOME` is `/root`, which the worker user cannot enter.
- **git must accept the worktree.** With a worker user, `GIT_CONFIG_GLOBAL` is `{state directory}/isolation/gitconfig` and not the null device. `open_worktree` removes that file and writes it again on every run with `git config --file {file} safe.directory {worktree}`, so git does the quoting. The file belongs to root and holds that one key. Without a worker user the value stays the null device.
- The same environment still serves review-agent's own git calls. They name their repository through `GIT_DIR` (slice 102, D4), so the key does not affect them.
- **Root's git must read nothing from the worker user's home.** git takes its default ignore and attributes files from `HOME`, whatever `GIT_CONFIG_GLOBAL` says, and the worker user can write there. So with a worker user the environment also sets `core.excludesFile` and `core.attributesFile` to the null device, as two more `GIT_CONFIG_KEY_n` entries. Without a worker user the environment is exactly slice 101's.
- **The model sign-in is in the worker user's home.** Squadron's `providers.toml` is read from the home directory and Claude Code keeps its session there (Interfaces Required), so they live in `/home/worker`, a volume (D8). Added after the slice: `CLAUDE_CODE_OAUTH_TOKEN` joins the fixed list, so a one-year token from `claude setup-token` can stand in for `/login` in the container; when it is not set, the sign-in in the home is used as before. The person's own `providers.toml` on the host is therefore not read in the container; a profile defined in one goes to `/home/worker/.config/squadron/providers.toml`, and `docs/container.md` says so.
- The worker user can read the clone, as `git diff` needs, and cannot write to it. The clone snapshot and the check for a worker's commit stay; a plain command still needs them.

### D5 — The worktree is handed to the worker user
Status: decided
- After `git worktree add` and `read_admin_dir`, `give_tree(worktree, user)` changes the owner and group of the worktree directory and of everything in it. It never follows a symbolic link: a pull request can hold a link to the sign-in, and following it would hand the sign-in over.
- The directories above the worktree stay root's, so the worker user cannot replace the worktree itself.
- The administrative directory in the clone stays root's. The worker's `git diff` and `git status` work and its `git commit` cannot (Interfaces Required).
- An `OSError` is a `WorkspaceError` naming the path, raised before anything runs in the worktree.
- A file the worker leaves unreadable is staged like any other, because root reads it. On a plain machine the same file fails the round; that difference is accepted.

### D6 — The worker user's processes are ended at the start and the end of every run
Status: decided
- `end_worker_processes(runner, user, env)` runs a child as the worker user, with the isolated environment, that sends `SIGKILL` to every process it may signal (`os.kill(-1, …)`). An unprivileged user may signal only its own processes, and the call leaves out the caller.
- It runs in `open_worktree` before anything is made or removed, and at the end of the run before `end_run` removes anything. Both are inside the run lock, and rounds run one at a time, so nothing of another run is hit.
- This reaches a process that left its group with `setsid`, which the runner's group kill does not (slice 101, D10). A check that leaves a server behind is the common case; without this the container collects them for as long as it runs.
- A failure is a `WorkspaceError`: a non-zero exit, and each of the runner's errors, which the function catches, logs and raises as one, as `run_git` does. At the start it is raised. At the end it is carried in `end_run`'s list with the other end steps, which still run, except that the marker stays: a worker that may still run makes the clone's comparison no proof, so the next run remakes the clone.
- The child's timeout is one named constant, shared with the probe of D7.

### D7 — A startup check proves the worker user cannot reach the sign-ins
Status: decided
- `Workspace.check_isolation(hidden)` creates the state directory, builds the isolated environment as `open_worktree` does, and calls `check_worker_isolation(runner, user, env, hidden, shared)`, which runs `access_probe` as the worker user with that environment. So the probe sees what the worker will see, and nothing of the parent's environment reaches it. The two `isolation/` paths become functions of the state directory, as `lock_path` is. The probe reads a list of paths on stdin and answers, for each, whether it can read, write or enter it. review-agent decides from the answer.
- **Hidden** paths must give no access at all: the parent's home directory, the configuration file, and the directories `gh` reads its sign-ins from when the environment sets them: the one `GH_CONFIG_DIR` names and `XDG_CONFIG_HOME/gh`.
- **Shared** paths must be enterable and not writable: the state directory.
- A failure is an `IsolationError` naming the path and what the worker user can do with it. A probe that cannot start, times out, exits non-zero or answers with something that is not its model is an `IsolationError` too; the runner's errors are caught, logged and raised as one. The command ends with exit code 1 before any host call, so a wrong mount cannot spend a round on every pull request.
- It catches the macOS bind mount of Interfaces Required, a sign-in mounted outside `/root`, and a state directory under `/root` (the worker could not enter its worktree) or on a mount that does not keep owners (the worker could write to the clone).
- It runs once per command, where the workspace is built. Mounts do not change while a container runs.
- A token passed in the parent's environment needs no check: the worker's environment is built from nothing, and one user cannot read another's process environment.

### D8 — Three directories come from outside the image
Status: decided

| In the container | Holds | Belongs to | Documented as |
|---|---|---|---|
| `/root/.config` | `review-agent/config.toml`, `gh/` (the host sign-ins), `git/config` (the commit identity) | whoever owns the directory on the host; root reads it | a bind mount of a directory the person keeps, so `config.toml` is edited in place |
| `/home/worker` | the model sign-in, Squadron's `providers.toml`, the tools' caches | `worker` | a named volume |
| `/var/lib/review-agent` | the state directory: clones, worktrees, the lock | root | a named volume |

- The image sets `XDG_STATE_HOME=/var/lib`, which `state_dir` already reads. The state directory cannot be under `/root`.
- The paths under `/root/.config` are the defaults `config_path`, `gh` and git already use for `HOME=/root`. Nothing in review-agent learns a new path.
- The state volume may be deleted at any time while the container is stopped; the clones are made again.

### D9 — The image
Status: decided
- **Four stages.** `build` installs the locked dependencies and the package into `/opt/review-agent/.venv` with `uv sync --frozen --no-dev --no-editable`. `base` copies the environment and adds `git`, `gh` and `uv`, the worker user, the environment variables and the entrypoint. `test` is D11's, from `base`. `runtime` is `base` with nothing added and is the last stage, so a build with no `--target` makes the instance's image.
- **What the build may read.** `.dockerignore` excludes everything and then allows `pyproject.toml`, `uv.lock`, `src/` and `tests/`. So `.env`, `.context-forge.local.toml` and anything else in a checkout cannot reach a layer.
- **Pinned.** The base image by version tag and digest, `uv` by the version tag and digest of its image, and `gh` by version with the release's published checksum for the build's architecture. The digest and the checksums are read from their publishers when the Dockerfile is written. `gh` is the version the project's tests are recorded against. `git` is the base image's Debian package and is not pinned to a package version, which the archive stops serving at its next update; review-agent's own check of git's version runs in the container tests.
- **The worker user** is created with a fixed uid and a home directory.
- **Environment.** `PATH` with the environment's `bin` first, `XDG_STATE_HOME=/var/lib`, `REVIEW_AGENT_WORKER_USER=worker`, `PYTHONUNBUFFERED=1`.
- **Entrypoint.** `ENTRYPOINT ["review-agent"]` and `CMD ["watch"]`. The container's arguments are review-agent's, so `docker run … review-agent respond {url} --dry-run` works and an unknown command is Typer's error and a non-zero exit. No shell script is involved.
- The image has no `USER` line (D1) and declares no volume; the documentation names the mounts.
- The worker child runs `sys.executable -I -m review_agent.worker.child`. The environment is readable by every user, so this works as the worker user unchanged.

### D10 — The process: stopping, restarting, logs
Status: decided
- The documented command passes `--init`, so Docker's own init is the first process. It reaps the processes D6 and the runner kill, and forwards `SIGTERM`. No init is installed in the image.
- `docker stop` between rounds ends the watcher at once with exit code 130 (slice 103, D5). During a round the watcher does not finish the round, but it does run the end of the run first: the group kill, D6, the snapshot and the removal of the worktree. The documented command therefore passes `--stop-timeout 60`. A stop whose cleanup ends inside that time exits 130. One that does not is killed by Docker with another exit code, and the next run clears the marker and the worktree it left, as after any killed run. Either way slice 103 says what a later poll does with the round.
- The documented restart policy is `unless-stopped`. An instance that fails its startup check, or whose configuration does not load at startup, exits 1 and is restarted with Docker's back-off; the error is in `docker logs`.
- Reports go to stdout and the log to stderr, as before. `docker logs` shows both.
- No health check: there is no port, and a watcher that cannot run exits.

### D11 — Tests that need root run in a test stage of the image
Status: decided
- `tests/container/` holds the tests that switch user. Its `conftest.py` skips the directory, with the reason, unless the process is root and `REVIEW_AGENT_WORKER_USER` names a user. So `uv run pytest` on a person's machine passes and reports them as skipped.
- The `test` stage adds the development dependencies and the tests to `base`, and sets its own `ENTRYPOINT ["pytest"]` and `CMD ["tests/container"]`. It is run with `--init` and the same capabilities as an instance, so a killed process is reaped and a test can assert it is gone.
- These tests use real processes, real files and a local git repository. They make no host call and start no model.
- Everything else is tested without a second user, through the recording runner and stubs (Technical Requirements).

### D12 — The documentation
Status: decided
- `docs/container.md`, written for a person who has Docker and a working `config.toml`. It covers: building the image; the three mounts; signing in to each host, setting the commit identity and signing in to the model, each as one `docker run`; starting, stopping, reading the log and updating; running `respond`, `findings`, `end` and `report` in the instance; adding a repository's toolchain with an image `FROM` this one; what the worker user can and cannot reach; and one instance per person, named for the person, with its own three mounts.
- It states that this is not the shared service.
- Slice 106's README links to it.

## Implementation Details

### API Contracts

```python
@dataclass(frozen=True)
class OsUser:
    name: str
    uid: int
    gid: int
    home: Path

class CommandRunner(Protocol):   # changed
    def run(self, argv, *, timeout, env=None, cwd=None, stdin_text=None,
            run_as: OsUser | None = None) -> CommandResult: ...

def resolve_worker_user(
    parent_env: Mapping[str, str], effective_uid: int,
    find_user: Callable[[str], OsUser | None],
) -> OsUser | None: ...   # raises IsolationError (D3)

def find_os_user(name: str) -> OsUser | None: ...   # none for an unknown name

class IsolationError(ReviewAgentError): ...

def check_worker_isolation(
    runner: CommandRunner, user: OsUser, env: Mapping[str, str],
    hidden: Sequence[Path], shared: Sequence[Path],
) -> None: ...   # raises IsolationError (D7)

def end_worker_processes(
    runner: CommandRunner, user: OsUser, env: Mapping[str, str]
) -> None: ...   # WorkspaceError
def give_tree(root: Path, user: OsUser) -> None: ...   # WorkspaceError

def build_isolated_env(
    parent_env: Mapping[str, str], gh_config_dir: Path,
    git_global_config: Path, worker_user: OsUser | None,
) -> dict[str, str]: ...   # changed

class Workspace:   # changed: one more argument
    def __init__(self, runner, state_dir, clone_url_for, parent_env,
                 worker_user: OsUser | None) -> None: ...
    def check_isolation(self, hidden: Sequence[Path]) -> None: ...   # IsolationError
```

The probe's request and answer are Pydantic models: a list of paths in, and per path `readable`, `writable` and `enterable` out.

### Running an instance

The command the documentation gives, where `{person}` names the instance and `{config}` is the person's directory:

```bash
docker run -d --name review-agent-{person} --restart unless-stopped \
  --init --stop-timeout 60 \
  --cap-drop ALL --cap-add CHOWN --cap-add DAC_OVERRIDE --cap-add FOWNER \
  --cap-add SETUID --cap-add SETGID --cap-add KILL \
  --security-opt no-new-privileges \
  -v {config}:/root/.config \
  -v review-agent-{person}-worker:/home/worker \
  -v review-agent-{person}-state:/var/lib/review-agent \
  review-agent
```

The mounts are the same for every other command, and so are `--init` and the security options; below they are written `{mounts}` and `{caps}`.

## Integration Points

### Provides to Other Slices

- **106:** the `Dockerfile` with its `test` stage, for CI to build and run with `--init`, and `docs/container.md` for the README to link.
- **The shared service's design, later:** `run_as`, the handed-over worktree and the startup check are the boundary the architecture says a shared service must have. Where each person's host credential comes from is still that design's question.

### Consumes from Other Slices

- From slice 103: `review-agent watch`, its exit code on `SIGTERM`, and its reload of the configuration at each poll.
- From slices 101 and 102: `Worktree.run` as the one place a command is run in the worktree, the isolated environment, `GIT_DIR` on every git call of review-agent's own, and `end_run`.
- `remove_tree` is not changed. In the container the first removal succeeds, because root removes what the worker user left; the retry of slice 103's D6 stays for a plain machine. This is the slice plan's question on removal.

## Success Criteria

### Functional Requirements

- [x] `docker build` produces an image whose container, started with the documented command, runs `review-agent watch` and answers a review on the person's pull request with no further command.
- [x] In the container the setup command, the worker, the own review and the checks run as the worker user; `gh` and review-agent's git calls run as root.
- [x] The worker user cannot read `/root/.config`, and `gh auth status` run as it reports no sign-in.
- [x] An instance whose sign-in or state directory the worker user can reach in a way D7 forbids exits 1 at startup, naming the path, before any host call.
- [x] Each row of D3's table gives its result.
- [x] A worktree in which the worker user left unreadable directories is removed at the end of the run with no warning.
- [x] A process the worker user started in another session does not outlive the run.
- [x] `docker stop` with no round running ends the container with exit code 130, and it is not restarted.
- [x] On a plain machine, as a user other than root with the variable not set, every command behaves as before this slice.

### Technical Requirements

- [x] `uv run ruff check`, `uv run ruff format --check`, `uv run pyright` and `uv run pytest` pass with zero errors, as root too (D3); the container tests are reported as skipped with their reason. The load tests pass unchanged.
- [x] The container tests pass in the `test` stage, run with the documented capabilities.
- [x] `resolve_worker_user` is tested row by row with a stub `find_user`.
- [x] The function that builds `Popen`'s user arguments is tested; the recording and replaying runners record `run_as`; a test asserts that `Worktree.run` passes the worker user and that no git call of review-agent's own does.
- [x] `build_isolated_env` is tested with and without a worker user; without one its result is what it is today.
- [x] `check_worker_isolation` is tested with scripted probe answers, and in the container with the real probe.
- [x] The base image, `uv` and `gh` are pinned as D9 says, and the `gh` download is verified against its checksum.
- [x] `docs/container.md` exists and every command in it was run.

### Integration Requirements

- [x] `respond {url} --dry-run`, `findings`, `end` and `report` run in the instance with the same mounts and print what they print on a plain machine.
- [x] A `respond` run in a second container on the same state volume while the watcher is in a round fails on the run lock.

### Verification Walkthrough

Run and corrected on 20261202. `{person}`, `{config}`, `{mounts}` and `{caps}` are as under Running an instance. `{name}` is the scratch repository of slice 103's walkthrough and `{pr}` the URL of an open pull request on it, opened from a branch cut from `main` whose `calc.py` has the bug on line 2 (`sum(values) / (len(values) + 1)`), so the scratch `review.yml` posts one finding on it; `{pr2}` is the same, a second one. A pull request branch cut from a branch that `main` has since merged conflicts, and GitHub then runs no workflow on it. The workflow can take a minute or two to start. `findings` takes the pull request URL, not its number. Steps 6 to 8 spend on the model; steps 7 and 8 write to `{name}`.

1. **Checks and the image.**

   ```bash
   uv run ruff check && uv run ruff format --check && uv run pyright && uv run pytest
   docker build -t review-agent .
   ```

   The checks pass, with the container tests listed as skipped. The build ends with the image tagged.

2. **The container tests.**

   ```bash
   docker build --target test -t review-agent-test .
   docker run --rm {caps} review-agent-test
   ```

   pytest reports every test of `tests/container` as passed and none skipped.

3. **The refusals.** No mounts are needed:

   ```bash
   docker run --rm -e REVIEW_AGENT_WORKER_USER= review-agent watch --once; echo "exit $?"
   docker run --rm --user worker review-agent watch --once; echo "exit $?"
   ```

   Each prints one `error:` line on stderr, the first saying that running as root needs `REVIEW_AGENT_WORKER_USER`, the second that review-agent is not root and cannot switch user, and `exit 1`.

4. **Configuration and sign-ins.** Make `{config}/review-agent/` and `{config}/git/`, and copy a working `config.toml` into `{config}/review-agent/`, reduced to the `{name}` section with a `[watch]` table. Then, each with `{mounts}`:

   ```bash
   docker run -it --rm {mounts} --entrypoint gh review-agent auth login --hostname github.com
   docker run --rm {mounts} --entrypoint git review-agent config --file /root/.config/git/config user.name "{your name}"
   docker run --rm {mounts} --entrypoint git review-agent config --file /root/.config/git/config user.email "{your email}"
   docker run -it --rm {mounts} --user worker \
     --entrypoint /opt/review-agent/.venv/lib/python3.12/site-packages/claude_agent_sdk/_bundled/claude review-agent
   ```

   The last opens Claude Code as the worker user; sign in with `/login` (the claude.ai flow shows a URL, and the code it gives is pasted back at the prompt) and leave. Afterwards `{config}/gh/` holds the host sign-in, `{config}/git/config` the identity, and the worker volume `/home/worker/.claude/.credentials.json` and `/home/worker/.claude.json` the model sign-in (Claude Code keeps its session under the worker's home, not in `{config}`).

   Where a person already has a `gh` sign-in on the host, the first command can run without a prompt: `gh auth token | docker run -i --rm {mounts} --entrypoint gh review-agent auth login --hostname github.com --with-token` (`-i`, not `-it`). To see whether the worker volume already holds a model sign-in, run `docker run --rm {mounts} --user worker --entrypoint /opt/review-agent/.venv/lib/python3.12/site-packages/claude_agent_sdk/_bundled/claude review-agent -p "Reply with OK."`: it prints `OK`, or `Not logged in · Please run /login`.

5. **The worker user cannot reach the sign-ins.**

   ```bash
   docker run --rm {mounts} --user worker --entrypoint sh review-agent -c 'ls /root/.config; gh auth status'
   docker run --rm {caps} {mounts} review-agent findings {pr}
   ```

   The first prints `Permission denied` for the directory and `gh` saying `You are not logged into any GitHub hosts`. The second prints the operator (`Operator {login} on github.com`) and the finding, as on a plain machine. `{pr}` must be a pull request URL whose finding is unresolved; one a round has answered prints `Findings: 0`.

   Then mount the configuration where the worker user can reach it and see the startup check refuse. On Docker Desktop for macOS:

   ```bash
   docker run --rm {caps} -v {config}:/open -e GH_CONFIG_DIR=/open/gh \
     -v review-agent-{person}-worker:/home/worker -v review-agent-{person}-state:/var/lib/review-agent \
     review-agent watch --once; echo "exit $?"
   ```

   One `error:` line names `/open/gh` and says what the worker user can do there (`error: worker can read and write and enter /open/gh, which holds a sign-in: mount it under /root, which only root can enter`); `exit 1`. On Linux the mount keeps its owner and this command gets past the check when `{config}` is not readable by others, so there the container tests are the proof.

6. **A dry round in the container.**

   ```bash
   docker run --rm {caps} {mounts} review-agent respond {pr} --dry-run; echo "exit $?"
   docker run --rm {mounts} --entrypoint find review-agent /var/lib/review-agent/worktrees -mindepth 4
   ```

   The report is the one a plain machine prints: the setup and checks passed, the worker's verdict, the `Would do` list, `exit 0`. `find` lists nothing. Nothing on `{pr}` changed. The `Own review` line ends `exit 0` or `exit 2` from one run to the next (Squadron exits 2 for a FAIL verdict, and the worker's second call answers it); both are a finished round. On a state volume no round has used, `find` fails with `No such file or directory`, because the `worktrees` directory is not made until a round starts; run it after one.

7. **The instance.** Start it with the command under Running an instance, then:

   ```bash
   docker logs -f review-agent-{person}
   ```

   The log shows the `watching` line, a `run:` line for `{pr}` and the report of a full round. On GitHub the thread is answered and resolved. While the round's worker runs, in another terminal:

   ```bash
   docker top review-agent-{person}
   ```

   lists Docker's init and `review-agent` under root and the worker child (`claude` and `sq review code`) under uid 10001, the worker user's. After the round it lists the first two only. While the round runs, in a second container on the same state volume:

   ```bash
   docker run --rm {caps} {mounts} review-agent respond {pr} --dry-run; echo "exit $?"
   ```

   prints `error: a run is in progress: another review-agent holds /var/lib/review-agent/lock` and `exit 1`. After the round, `findings {pr}` prints a `Round record` line of `round 1  finished`, `end {pr} --dry-run` prints `error: round 1 waits for a review`, `exit 1` (the pull request waits for a new review), and `report` prints the measure, each as on a plain machine.

8. **What the worker leaves behind.** Stop the instance. Set the section's `setup` to

   ```toml
   setup = ["sh", "-c", "setsid sleep 600 >/dev/null 2>&1 & mkdir -p __pycache__/ro/inner && touch __pycache__/ro/inner/file && chmod -R a-w __pycache__"]
   ```

   open a pull request `{pr2}`, and run:

   ```bash
   docker run --rm {caps} {mounts} review-agent respond {pr2} --dry-run
   ```

   The report ends as in step 6, and stderr holds no `restoring the owner's permissions` warning (and no `warn` or `error` line). `find`, as in step 6, lists nothing. Put `setup` back, and close `{pr2}` with `gh pr close`.

9. **Stopping.** Start the instance, wait for the `watching` line in its log and for any round to end, then:

   ```bash
   docker stop review-agent-{person}
   docker inspect --format '{{.State.ExitCode}} {{.State.Restarting}}' review-agent-{person}
   ```

   prints `130 false`, and `docker ps` does not list the container. `docker stop` returns at once when no round is running; the instance logs one `no round:` line for each open pull request it polls and the `watching` line first.

### Test Cases

- Not root, the variable not set: no worker user; `Worktree.run` passes `run_as` as none, and `GIT_CONFIG_GLOBAL` is the null device.
- Not root, the variable empty: the same.
- Root, the variable not set or empty, `respond` and `watch`: `IsolationError`, before the configuration is loaded.
- Not root, the variable set: `IsolationError`.
- Root, the variable names no user: `IsolationError` naming the value.
- Root, the variable names root or another name of uid 0: `IsolationError`.
- `findings`, `report` and `end` as root with the variable not set: they run.
- `find_os_user` with a name the system does not have: none.
- The probe reports the configuration file readable: `IsolationError` naming it.
- The probe reports the parent's home enterable and nothing else: `IsolationError`.
- `GH_CONFIG_DIR` set to a directory the worker user can read: `IsolationError` naming it. Not set: it is not probed. `XDG_CONFIG_HOME` set: `{XDG_CONFIG_HOME}/gh` is probed the same way.
- The state directory not enterable by the worker user: `IsolationError`. Writable by it: `IsolationError`.
- The probe exits non-zero or answers with something that is not its model: `IsolationError`, with the end of its stderr. It cannot start or times out: `IsolationError`.
- The parent's environment holds `GH_TOKEN`: the probe's environment and the kill child's are the isolated environment, without it.
- In the container, a command through `Worktree.run`: its uid and gid are the worker user's, it has no supplementary group, and its `HOME` is the worker user's home.
- In the container, the worker user's `git diff` and `git status` in a handed-over worktree: they work. Its `git commit`: it fails, and the clone snapshot is unchanged.
- A worktree path that needs quoting in a git configuration file: the worker user's `git status` works.
- A worktree holding a symbolic link to a file of root's: after `give_tree` the link belongs to the worker user and the file to root, with its mode unchanged.
- A worktree holding a symbolic link to a directory outside it: nothing outside changes owner.
- `give_tree` on a path that vanished: `WorkspaceError` naming it.
- `give_tree` on a root that is a symbolic link to a directory: the link changes owner, and nothing under its target does.
- In the container, the worker user leaves directories of mode 000 and a file of mode 000: `tree_id` includes the file, and the worktree is removed at the end with no warning.
- In the container, a command leaves a process in another session: it is gone after the run; the probe and review-agent's own processes are not touched.
- No process of the worker user exists when `end_worker_processes` runs: it succeeds.
- `end_worker_processes` fails or times out at the end of a run: the worktree and the index are still removed, the marker stays, and the failure is in the run's list.
- In the container, the worker user's home holds `.config/git/ignore` naming a new file and `.config/git/attributes`: `tree_id` includes the file with the bytes the worker wrote.
- In the container, `KeyboardInterrupt` during a command in the worktree, as `SIGTERM` raises it: the worker user's processes are gone, the worktree and the marker are removed, and the interrupt is raised again.
- A command in the worktree runs past its timeout in the container: its group is killed, and the outcome is the timeout it is on a plain machine.
- `isolation/gitconfig` left by an earlier run for another pull request: the new run's file names only its own worktree.

## Risk Assessment

### Technical Risks

- **review-agent as root.** A fault in review-agent's own handling of the worktree would act with root's six capabilities inside the container.
- **The model sign-in in a container** was not tried (Interfaces Required). If Claude Code's session cannot be made or kept in the worker user's home, the worker has no credential.

### Mitigation Strategies

- Root does three things in the worktree (Component Structure), none of which follows a link or runs a program from it, and each has a container test with a hostile tree. The other capabilities are dropped and `no-new-privileges` is set.
- The sign-in is step 4 of the walkthrough and is tried first in the implementation's last task, before the documentation is written.

## Implementation Notes

### Development Approach

Suggested order:

1. `OsUser` and `run_as` in the runner and the tests' runners (D2).
2. `resolve_worker_user` and `IsolationError` (D3).
3. `build_isolated_env`, `give_tree`, and `Workspace` and `Worktree` holding the worker user (D4, D5).
4. `end_worker_processes` and its two calls (D6).
5. `check_worker_isolation`, the probe, and the command line (D7).
6. The `Dockerfile` with its four stages, and `.dockerignore` (D9).
7. `tests/container/`, run in the test stage (D11).
8. The walkthrough, then `docs/container.md` from what was run (D12).

Steps 1 to 5 are tested on a plain machine with stubs; step 7 proves them with a real second user.

Effort: 3/5.

### Special Considerations

- The worker user's home is shared by every round of every repository: a cache a check fills there is read by the next round. That is as it is on a plain machine.
