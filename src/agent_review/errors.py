"""Every error agent-review raises."""

from __future__ import annotations


class AgentReviewError(Exception):
    """Base of every error agent-review reports to the person."""


class ConfigError(AgentReviewError):
    """The configuration file is missing or invalid."""


class RepositoryNotConfiguredError(AgentReviewError):
    """The repository has no section in the configuration file."""


class TargetError(AgentReviewError):
    """The argument is not a pull-request URL."""


class HostError(AgentReviewError):
    """A read from the code host failed."""


class FindingError(AgentReviewError):
    """A review thread cannot be treated as a finding."""


class HostWriteError(AgentReviewError):
    """A write to the code host failed."""


class RoundRecordError(AgentReviewError):
    """The round-record comment cannot be read."""


class CommandStartError(AgentReviewError):
    """A command could not be started."""


class CommandTimedOutError(AgentReviewError):
    """A command ran past its timeout and was killed."""


class CommandOutputError(AgentReviewError):
    """A command's output is not UTF-8."""


class CommandDirectoryError(AgentReviewError):
    """A command's working directory is not a directory."""


class RoundRefusedError(AgentReviewError):
    """The pull request may not have a round started on it."""


class WorkspaceError(AgentReviewError):
    """The clone, the worktree or the state directory failed."""


class SetupFailedError(AgentReviewError):
    """The repository's setup command failed."""


class WorkerError(AgentReviewError):
    """The worker model failed or gave no valid answer."""


class OwnReviewError(AgentReviewError):
    """The own review did not run."""


class ChecksFailedError(AgentReviewError):
    """The repository's checks failed after the worker's second pass."""


class PushFailedError(AgentReviewError):
    """git's push failed or did not reach the branch."""


class IsolationError(AgentReviewError):
    """The worker user is missing, refused, or can reach what it must not."""
