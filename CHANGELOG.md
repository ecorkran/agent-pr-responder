---
docType: changelog
scope: project-wide
---

# Changelog
All notable changes to review-agent are documented in this file. Entries should be concise, ideally 1-2 lines. Changes not yet tagged accumulate in [Unreleased].

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]
### Added
- Package scaffold: `review-agent` console script, uv lock, ruff and strict pyright, MIT licence.
- `review-agent findings <pull-request-url>`: prints the operator, the round record and every finding of a pull request, read through `gh api graphql`; writes nothing to the host.
- Per-repository configuration at `~/.config/review-agent/config.toml` with a `reviewers` key; unconfigured repositories are refused before any host call.
- Round-record format (marker, model, render, parse, find) for later slices to write.
- `review-agent respond <pull-request-url> --dry-run`: refuses pull requests it may not act on, has a model judge and fix every finding in an isolated worktree, runs the setup command, own review and checks, and prints the verdicts, replies, change and what a real round would write. Writes nothing to the host.
- Configuration keys `round_limit`, `setup`, `checks`, `own_review`, `command_timeout_seconds` and the `worker` table; a slice 100 section no longer loads until they are added.
- `squadron-ai` 0.24.38 as a dependency, used only by the worker child process.

### Changed
- Command runner: working directory, stdin text, and the child's process group killed however a command ends.
