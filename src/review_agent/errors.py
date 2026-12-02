"""Every error review-agent raises."""

from __future__ import annotations


class ReviewAgentError(Exception):
    """Base of every error review-agent reports to the person."""


class ConfigError(ReviewAgentError):
    """The configuration file is missing or invalid."""


class RepositoryNotConfiguredError(ReviewAgentError):
    """The repository has no section in the configuration file."""


class TargetError(ReviewAgentError):
    """The argument is not a pull-request URL."""


class HostError(ReviewAgentError):
    """A read from the code host failed."""


class FindingError(ReviewAgentError):
    """A review thread cannot be treated as a finding."""


class HostWriteError(ReviewAgentError):
    """A write to the code host failed."""


class RoundRecordError(ReviewAgentError):
    """The round-record comment cannot be read."""


class CommandStartError(ReviewAgentError):
    """A command could not be started."""


class CommandTimedOutError(ReviewAgentError):
    """A command ran past its timeout and was killed."""


class CommandOutputError(ReviewAgentError):
    """A command's output is not UTF-8."""


class CommandDirectoryError(ReviewAgentError):
    """A command's working directory is not a directory."""


class RoundRefusedError(ReviewAgentError):
    """The pull request may not have a round started on it."""


class WorkspaceError(ReviewAgentError):
    """The clone, the worktree or the state directory failed."""


class SetupFailedError(ReviewAgentError):
    """The repository's setup command failed."""


class WorkerError(ReviewAgentError):
    """The worker model failed or gave no valid answer."""


class OwnReviewError(ReviewAgentError):
    """The own review did not run."""


class ChecksFailedError(ReviewAgentError):
    """The repository's checks failed after the worker's second pass."""


class PushFailedError(ReviewAgentError):
    """git's push failed or did not reach the branch."""


class IsolationError(ReviewAgentError):
    """The worker user is missing, refused, or can reach what it must not."""
