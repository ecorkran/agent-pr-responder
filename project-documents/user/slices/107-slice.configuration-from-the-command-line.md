---
docType: slice-design
slice: configuration-from-the-command-line
project: review-agent
parent: user/architecture/100-slices.review-loop.md
dependencies:
- 104
interfaces:
- 106
dateCreated: 20261202
dateUpdated: 20261202
status: not_started
turns: 15
promptTokens: 834431
cachedTokens: 751991
cacheWriteTokens: 82416
completionTokens: 21248
durationSeconds: 222.5
costUsd: 2.319497
usageRounds: 1
pricedRounds: 1
usageByModel:
  claude-fable-5-2:
    rounds: 1
    costUsd: 2.3194972000000003
    completionTokens: 21248
---

# Slice Design: configuration-from-the-command-line

## Overview

This slice adds `review-agent config get|set|unset`, in the style of Context Forge's `cf config`. A person, or the coding agent they work with, reads and changes one key of the configuration file without opening it:

```
review-agent config set --repository github.com/owner/name merge_method squash
```

A changed file is validated exactly as it is on load before it is written, and everything in the file other than the changed key stays as it was, comments included.

Strategic context: `user/architecture/100-arch.review-loop.md`, component 2 (Configuration). Relative effort: 2/5.

## Value

- **Setting `merge_method` is one command** (Project Manager, 20261201: every repository should set it, and setting it must be easy).
- **A person's agent can change a key without writing TOML.** It does not have to find the right section or know the valid values: an invalid value is refused with the same message a load gives, and the file is not touched.
- **A person keeps their file.** Comments, order and layout survive a change.

## Technical Scope

**Included:**

- Three commands under `review-agent config`: `get`, `set`, `unset`, each on one key.
- Addressing a key in the file's top level and in a repository's section (D1).
- Reading a command-line value as a TOML value (D3).
- Editing the file with its layout kept (D5), validating the result as a load does (D6), and replacing the file in one step (D7).
- One paragraph in `docs/container.md` on changing a key of a running instance.

**Excluded:**

- Adding or removing a repository's section or the `[watch]` table. A section needs six required keys at once, and no single `set` can make a valid one. A person adds and removes tables in the file, as now.
- Listing a section or the whole file. The architecture bounds the command to one key.
- The sentence slice 104 prints on a ready pull request and in `report` (slice 104, D6). It stays as it is: it names the key, the values, the section and the file, and all of that is still true.
- `--json` and bare-value output, scopes, and any second configuration file. `cf config` has them; nothing here needs them.
- Any change to what the keys mean or to which are required.
- The README (slice 106).

## Dependencies

### Prerequisites

- Slice 104, complete: `merge_method` is a key of a repository's section.
- One new direct dependency, `tomlkit` (D5), pinned to an exact version in `pyproject.toml` as the others are. `uv.lock` is regenerated in the same commit: the image installs with `uv sync --frozen`, which reads only the lock file.

### Interfaces Required

- `config.load_config`, `Config`, `RepositoryConfig`, `WatchConfig`, `WorkerConfig`, `config_path`, `REPOSITORIES_KEY`, and `load.py`'s `_toml_key` rendering of a key.
- `errors.ConfigError` and `errors.RepositoryNotConfiguredError`.
- `report_errors`, the process boundary every command uses, from its new module `error_boundary.py`.
- `terminal_escape.escape_control_characters` for what is printed.

## Architecture

### Component Structure

| Module | Role |
|---|---|
| `config/key_path.py` (new) | `ConfigKey`: an optional repository and a tuple of key names. `parse_key` splits the dotted key and checks it against the models' fields (D1). `read_key` returns the key's value from a loaded `Config`. |
| `config/command_value.py` (new) | `parse_value`: the command-line text as a TOML value (D3). `render_value`: a value in TOML form. |
| `config/edit.py` (new) | `set_key` and `unset_key`: read the file as a `tomlkit` document, find the table, change one key, validate the new text, write it. |
| `config/replace_file.py` (new) | `replace_file`: write beside the file and rename over it (D7). |
| `config/load.py` (changed) | `parse_config(text, path) -> Config` is split out of `load_config`: TOML parse plus validation of text already read. `load_config` reads the file and calls it. `_toml_key` becomes public as `toml_key`. |
| `config_cli.py` (new) | A `typer.Typer` with the three commands, added to `cli.app` with `add_typer`. `cli.py` is at 252 lines and takes only that one line. |
| `error_boundary.py` (new) | `report_errors` and `ERROR_EXIT_CODE`, moved out of `cli.py` so `config_cli.py` can use them without importing `cli`. `cli.py` imports them from here. |

`config/__init__.py` exports what `config_cli.py` uses. `tomlkit` is imported only in `config/command_value.py` and `config/edit.py`.

### Data Flow

**`get`:**

1. `parse_key` checks the key.
2. `load_config(config_path())`. An unreadable or invalid file ends here with the load's error.
3. `read_key`: with `--repository`, the section whose lowercased name is the lowercased repository. Print the value with `render_value`, or `not set`.

**`set` and `unset`:**

1. `parse_key` checks the key against the models. `set` reads the value with `parse_value`.
2. Read the file's bytes and parse them as a `tomlkit` document.
3. Find the table. With `--repository`, the one table under `repositories` whose name matches without regard to letter case. No such table: `RepositoryNotConfiguredError`.
4. Assign or delete the key in the document.
5. Render the document to text and pass it to `parse_config`. Invalid: `ConfigError` with the load's message, and nothing is written. `set` then checks that the value read back is the value given (D6).
6. `replace_file` puts the text in place. Print one line.

The other commands and the watcher are unchanged. The watcher loads the file at every poll (`watch/watcher.py`), so a running watcher uses a changed value from its next poll, and because of D7 it never reads a half-written file.

### State Management

The only state is the configuration file. `set` and `unset` take no lock: the replacement is one rename, and the file has one owner. Two `set` commands at the same moment can lose one of the two changes; neither can leave an invalid file.

## Technical Decisions

### D1 — A key is a dotted path to one value, and `--repository` names the section

Status: decided

- The key is dotted bare names, as in `cf config` and as the file writes them: `merge_method`, `worker.model`, `watch.poll_seconds`.
- `--repository HOST/OWNER/NAME` (short `-r`) makes the key relative to that repository's section. Without it the key is relative to the top of the file.
- The repository is matched without regard to letter case, as `Config` does on load. The file's own spelling of the section name is kept.
- A key is checked against the models before the file is read. `parse_key` starts at `RepositoryConfig` with `--repository` and at `Config` without, and walks the parts through `model_fields`; a part that has parts after it must be a field whose annotation is a model or a model or `None` (`worker`, `watch`). The last part must be a field that is not a model: a key names a value, never a table. A key added to a model is addressable with no other change.
- A key under `repositories` given without `--repository` is refused, with a message that names the option.
- Rejected: the full TOML path, `'repositories."github.com/owner/name".merge_method'`. It is what load errors print, but it needs two levels of shell quoting, which a person gets wrong and an agent escapes differently per shell. The repository name holds dots and slashes, so it cannot be a plain dotted part either.
- Rejected: a pull-request URL in place of the repository. The hint and `report` already have the section name.

### D2 — `get` reads the validated configuration

Status: decided

- `get KEY` loads the file as every other command does and prints from the model. It shows what review-agent will use, and a file that does not load is reported the same way everywhere.
- The value is printed in TOML form on one line: `"squash"`, `2`, `["copilot-pull-request-reviewer"]`. A key that the file does not set prints `not set` and exits 0. TOML strings are quoted, so `not set` cannot be mistaken for a value.
- `render_value` produces the TOML form with `tomlkit.item(value).as_string()`, and printed text goes through `escape_control_characters`.
- Rejected: reading the raw document for `get`. It would show a value the load refuses.

### D3 — A value is TOML when it parses as TOML, and a plain word is a string

Status: decided

- `set KEY VALUE` parses `VALUE` with `tomlkit.value`. `2` is an integer, `true` a boolean, `'["a", "b"]'` an array, `'[["uv", "run", "pytest"]]'` an array of arrays, `'"5"'` the string `5`.
- Text that is not a TOML value, such as `squash` or a login, is taken as a string as written, unless it holds a `"` or `'` or starts with `[` or `{`. That text was meant as TOML and is mistyped, so it is refused with the TOML parser's message.
- This lets the common case be typed with no quotes and still reaches every key, lists included.
- Rejected: choosing the type from the model's field. It still needs a syntax for lists, and D6's read-back check gives the same protection.
- Rejected: requiring TOML always. `merge_method '"squash"'` is the case the slice exists to make easy.

### D4 — `unset` removes the key

Status: decided

- `unset KEY` deletes the key from its table and nothing else.
- Removing a required key fails validation (D6) and is refused with the load's message. That includes `watch.poll_seconds`: the `[watch]` table would be left empty, which a load refuses.
- A key that is not in the file: print that it is not set, write nothing, exit 0.

### D5 — The file is edited with `tomlkit`

Status: decided

- `tomlkit` parses TOML into a document that keeps comments, blank lines, key order, quoting and table layout, and writes it back.
- The calls, run against `tomlkit` 0.15.3 on a file holding both layouts of the `worker` table (inline, as the tests write it, and `[repositories."…".worker]`, as the Project Manager's file has it):

  | Change | Call | Result |
  |---|---|---|
  | Replace a value | `table[name] = value` | Only the value changes; a comment at the end of the line and the quote style stay. The same value leaves the text byte-identical. |
  | Add a key | `table[name] = value` | One new line at the end of the section's own keys, before a sub-table header that follows. |
  | A key of `worker` | `table["worker"][name] = value` | The same in both layouts. |
  | Add `[watch]` | `document["watch"] = tomlkit.table()`, then the key | A blank line, the header and the key at the end of the file. |
  | Remove a key | `del table[name]` | The line is removed. |

- `tomllib` stays the reader for a load. The text `tomlkit` renders is read back by `tomllib` before it is written (D6), so what a later load sees is what was validated.
- `edit.py` turns a `tomlkit` `TOMLKitError` and an `OSError` into a `ConfigError` after `logger.exception`, as `load_config` does, so no failure reaches the person as a traceback.
- Rejected: `tomli-w`, which is already in the lock file through Squadron. It writes a file from data, so comments and layout are lost, and the slice plan requires that the rest of the file stays as it was.
- Rejected: editing the text with a regular expression. The project's parsing rules forbid matching a format by its layout.

### D6 — The whole new file is validated as a load validates it

Status: decided

- After the edit the document is rendered to text and passed to `parse_config`, the function `load_config` itself uses. There is one validation, so `set` cannot write what a load refuses. Cross-key rules hold too: `request_review true` without `request_review_from` is refused.
- `set` then reads the key back from the validated `Config` and compares its TOML form with the given value's. If they differ the value is refused, with a message giving both forms. Pydantic converts some values on load (a string of digits for an integer key, `yes` for a boolean key); without this check `set` would write a string where the key is a number or a boolean.
- Only the result is validated, not the file before the change.
- On failure nothing is written and the error is a `ConfigError`: the load's, naming the failing key in TOML form, or the read-back's.

### D7 — The file is replaced in one rename

Status: decided

- `replace_file` writes the new text to `config.toml.tmp` in the same directory, gives it the old file's permission bits, owner and group, then `os.replace`s it over the old one. The name is fixed, so a temporary file left by a killed command is overwritten by the next one.
- Keeping the owner matters in the container on Linux: review-agent runs as root there and the file is the host user's, who still edits it (slice 105, D8). The container already has `CHOWN`.
- On a failure the temporary file is removed and a `ConfigError` names the path.
- In the container the configuration directory is a bind mount of a host directory (slice 105, D8), so the rename stays inside one file system.

### D8 — What `set` and `unset` print

Status: decided

- One line on stdout naming the key in TOML form (`toml_key`), the value in TOML form for `set`, and the file's path. The section is named as the file writes it.
- Every error goes through `report_errors`: `error:` on stderr and exit 1. There is no second exit code for an unknown key; `cf config` has one, and nothing here reads it.

## Implementation Details

### API Contracts

```
review-agent config get   KEY         [--repository HOST/OWNER/NAME]
review-agent config set   KEY VALUE   [--repository HOST/OWNER/NAME]
review-agent config unset KEY         [--repository HOST/OWNER/NAME]
```

None of the three calls `gh`, git, the model or the network, and none needs the worker user.

```python
class ConfigKey(BaseModel):          # frozen
    repository: str | None           # as given on the command line
    parts: tuple[str, ...]           # at least one

def parse_key(key: str, repository: str | None) -> ConfigKey: ...   # ConfigError
def read_key(config: Config, key: ConfigKey, path: Path) -> object | None: ...
def parse_value(text: str) -> object: ...                           # ConfigError
def render_value(value: object) -> str: ...
def parse_config(text: str, path: Path) -> Config: ...              # ConfigError
def set_key(path: Path, key: ConfigKey, value: object) -> KeyChange: ...
def unset_key(path: Path, key: ConfigKey) -> KeyChange: ...
def replace_file(path: Path, text: str) -> None: ...                # ConfigError
```

`KeyChange` carries the key as the file now names it, the section name as written, and whether the file was written. `set_key`, `unset_key` and `read_key` raise `RepositoryNotConfiguredError` for a repository with no section.

Errors, each on one `error:` line:

| Case | Error | The message names |
|---|---|---|
| Unknown key, or a key that names a table | `ConfigError` | the key, and the fields of the model it addressed |
| `repositories…` without `--repository` | `ConfigError` | the `--repository` option |
| `--repository` not `host/owner/name` | `ConfigError` | the value given |
| Mistyped TOML value (D3) | `ConfigError` | the value and the parser's message |
| Repository with no section | `RepositoryNotConfiguredError` | the section and the file, as `lookup_repository` does |
| File missing, unreadable or not TOML | `ConfigError` | as a load |
| Result invalid | `ConfigError` | as a load: the key in TOML form and Pydantic's message |
| Value read back differs (D6) | `ConfigError` | the key, the value given and the value a load would read |
| File cannot be written | `ConfigError` | the path and the OS error |

### Documentation

`docs/container.md` gains a short paragraph after the configuration is copied into place: a key is changed with `ra review-agent config set …`, which writes `$CONFIG/review-agent/config.toml` on the host, and a running instance uses it from its next poll. Run on the host without `ra`, the command changes the host's own `~/.config/review-agent/config.toml`, which the instance does not read.

## Integration Points

### Provides to Other Slices

- **106 (Public release):** the README documents `config get|set|unset` as the way to set `merge_method` and the other keys.
- `parse_config`, for anything that later needs to validate configuration text without a file.

### Consumes from Other Slices

- **100:** the configuration models, `load_config`, `config_path`, the process boundary.
- **104:** the `merge_method` key. Nothing of slice 104 changes.
- **105:** the configuration directory mounted from the host (D7 relies on it being a directory mount, not a file mount), and the `CHOWN` capability.

## Success Criteria

### Functional Requirements

- [ ] `config set --repository R merge_method squash` adds the key to R's section; a following `config get --repository R merge_method` prints `"squash"`, and `load_config` returns `MergeMethod.SQUASH` for R.
- [ ] After any `set` or `unset`, the file differs from the file before only in the changed key's line, or in the lines a new `[watch]` table adds. Everything else is byte-identical.
- [ ] R is found in any letter case, and the section's name in the file is not rewritten.
- [ ] Every refusal is one `error:` line and exit 1, with the file's bytes unchanged.
- [ ] Every line of Test Cases below is a passing test.

### Technical Requirements

- [ ] `load_config` and `set`/`unset` validate through the one `parse_config`.
- [ ] The known keys come from the models' fields; no key name other than `REPOSITORIES_KEY` is written in the new code.
- [ ] `tomlkit` is pinned exactly in `pyproject.toml`, `uv.lock` has it, and it is imported only in the two modules named above.
- [ ] Tests use a section in each layout the real files have: `worker` as an inline table, and `worker` as its own `[repositories."…".worker]` table after the section, with comments in both.
- [ ] `ruff`, strict `pyright` and the whole test suite pass; files stay near 300 lines.

### Integration Requirements

- [ ] `findings`, `respond`, `end`, `report` and `watch` behave as before.
- [ ] A watcher started before a `config set` uses the new value at its next poll (a `Watcher` test that changes the file between two polls).
- [ ] In the container, `ra review-agent config set …` changes the file on the host and leaves its owner as it was.

### Verification Walkthrough

The commands under `config` do not exist yet. Nothing here calls the model or GitHub but step 7. `{name}` is the scratch repository's `owner/name`, and `{file}` is `~/.config/review-agent/config.toml`. The expected output is the design's and is corrected when the slice is implemented.

0. **Before.** `cp {file} {file}.before-slice-107`. The scratch section must have no `merge_method`; remove the line if it has one, and copy again.

1. **Read a key.**

   ```bash
   uv run review-agent config get -r github.com/{name} worker.model
   uv run review-agent config get -r github.com/{name} merge_method
   ```

   The model in quotes, then `not set`.

2. **Set it, in another letter case.**

   ```bash
   uv run review-agent config set --repository GitHub.com/{NAME in capitals} merge_method squash
   diff {file}.before-slice-107 {file}
   uv run review-agent config get -r github.com/{name} merge_method
   ```

   The `set` prints one line naming the key, `"squash"` and the file. The `diff` shows exactly one added line, `merge_method = "squash"`, inside the scratch section. The `get` prints `"squash"`.

3. **Invalid values are refused.**

   ```bash
   cp {file} /tmp/config-step3.toml
   uv run review-agent config set -r github.com/{name} merge_method fast; echo "exit $?"
   uv run review-agent config set -r github.com/{name} round_limit '"3"'; echo "exit $?"
   uv run review-agent config set -r github.com/{name} worker.model '"unfinished'; echo "exit $?"
   cmp {file} /tmp/config-step3.toml && echo unchanged
   ```

   Three `error:` lines, each `exit 1`: the load's message (`…merge_method: Input should be 'merge', 'squash' or 'rebase'`); the string `"3"` against the integer `3`; the TOML parser's message. Then `unchanged`.

4. **Other types.**

   ```bash
   uv run review-agent config set -r github.com/{name} round_limit 3
   uv run review-agent config set -r github.com/{name} worker.timeout_seconds 900
   uv run review-agent config set -r github.com/{name} reviewers '["copilot-pull-request-reviewer"]'
   uv run review-agent config set watch.poll_seconds 30
   diff {file}.before-slice-107 {file}
   ```

   The `diff` shows only those keys' lines changed, plus step 2's line. Every comment in the file is still there.

5. **Unset.**

   ```bash
   uv run review-agent config unset -r github.com/{name} merge_method
   uv run review-agent config unset -r github.com/{name} merge_method; echo "exit $?"
   uv run review-agent config unset -r github.com/{name} round_limit; echo "exit $?"
   uv run review-agent config unset watch.poll_seconds; echo "exit $?"
   ```

   The first removes the line. The second says the key is not set, `exit 0`. The third and fourth are `error:` lines naming the key as required, `exit 1`, and the file still has both keys.

6. **Refusals.**

   ```bash
   uv run review-agent config set -r github.com/{name} merge_metod squash; echo "exit $?"
   uv run review-agent config set -r github.com/nobody/nothing merge_method squash; echo "exit $?"
   uv run review-agent config get repositories; echo "exit $?"
   ```

   Three `error:` lines: the unknown key with the section's fields; no section for `github.com/nobody/nothing`; use `--repository`. Each `exit 1`.

7. **The other commands still load the file.** `uv run review-agent findings {a pull request of {name}}` prints as before.

8. **In the container** (needs the image rebuilt from this slice, and `ra`, `PERSON` and `CONFIG` from `docs/container.md`):

   ```bash
   ls -l "$CONFIG/review-agent/config.toml"
   ra review-agent config set -r github.com/{name} merge_method squash
   grep merge_method "$CONFIG/review-agent/config.toml"
   ls -l "$CONFIG/review-agent/config.toml"
   ```

   The `grep` on the host prints the line, and the two `ls` lines show the same owner, group and mode. On Docker Desktop for macOS the owner is the host user either way; the root test below is the proof on Linux.

9. **Put the file back.** `cp {file}.before-slice-107 {file}`, and the same for `$CONFIG/review-agent/config.toml` if step 8 ran.

### Test Cases

- `set` of a key the section already has: the value changes in place; a comment at the end of that line is kept.
- `set` of a new key in a section that is followed by its own `[repositories."…".worker]` table: the key is in the section, not in `worker`, and the file loads.
- `set worker.model` with `worker` written as an inline table, and with `worker` written as its own table: both change only that value.
- `set` to the value the key already has: the file's bytes are unchanged.
- `set request_review true` in a section with no `request_review_from`: refused with the load's message; file unchanged.
- `set worker.model '"5"'`: the string `5` is written. `set worker.model 5`: refused.
- `set round_limit '"3"'` and `set request_review yes`: refused by the read-back check; file unchanged.
- `set worker.model '"unfinished'` and `set reviewers '["a"'`: refused with the TOML parser's message; file unchanged.
- `set watch.poll_seconds 60` in a file with no `[watch]` table: the table is added and the file loads.
- `unset watch.poll_seconds`: refused with the load's message for the missing key; the file still has it.
- `set` on a file that is invalid before the command, where the command fixes the invalid key: written. Where it does not: refused, unchanged.
- `set` when the file does not exist: `ConfigError` as a load gives; no file is created.
- `set` on a file `tomlkit` cannot parse: `ConfigError`, no traceback.
- `set` with the file's directory not writable: `ConfigError` naming the path; the file is unchanged and no temporary file is left.
- `set` with a `config.toml.tmp` left by an earlier run: succeeds, and no temporary file remains.
- The file's permission bits are the same after a `set`.
- As root in the container test stage, `set` on a file owned by another user: the owner and group are the same after.
- `--repository` given as `owner/name` or with an empty part: refused before the file is read.
- `get`, `set` and `unset` of `worker` or `watch` (a table): refused, naming the table's fields.
- `get` of a value holding a control character prints it escaped.

## Implementation Notes

### Development Approach

1. `error_boundary.py`: move `report_errors`; `cli.py` imports it. No behavior change; the suite passes.
2. `parse_config` split out of `load_config`, `toml_key` made public. No behavior change.
3. Add `tomlkit` to `pyproject.toml` and regenerate `uv.lock`.
4. `key_path.py`, with tests against the real models.
5. `command_value.py`.
6. `config get` in `config_cli.py`.
7. `replace_file.py`; `edit.py`; `config set` and `config unset`.
8. `docs/container.md`.
9. The walkthrough.

Tests write the file under `tmp_path` and pass its path; command-line tests set the home directory to a temporary one, as the existing command-line tests do. No test reads the real configuration file.

### Special Considerations

- The configuration file holds no secret, but in the container it lives where only root can read (slice 105, D7). `replace_file` writes its temporary file in the same directory, so the new text is never anywhere the worker user can read.
- On a plain machine the worker runs as the person and can run this command, as it can already write the file itself. The command gives it nothing new. The architecture's Authority section says so; the container is where the worker cannot reach the configuration.
