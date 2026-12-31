"""Every error agent-pr-responder raises."""

from __future__ import annotations


class AgentPrResponderError(Exception):
    """Base of every error agent-pr-responder reports to the person."""


class ConfigError(AgentPrResponderError):
    """The configuration file is missing or invalid."""


class SettingsError(AgentPrResponderError):
    """A repository's settings file is invalid, or asks for what is not offered."""


class RepositoryNotConfiguredError(AgentPrResponderError):
    """The repository has no section in the configuration file."""


class TargetError(AgentPrResponderError):
    """The argument is not a pull-request URL."""


class HostError(AgentPrResponderError):
    """A read from the code host failed."""


class FindingError(AgentPrResponderError):
    """A review thread cannot be treated as a finding."""


class HostWriteError(AgentPrResponderError):
    """A write to the code host failed."""


class RoundRecordError(AgentPrResponderError):
    """A comment the agent keeps its record in cannot be read."""


class CommandStartError(AgentPrResponderError):
    """A command could not be started."""


class CommandTimedOutError(AgentPrResponderError):
    """A command ran past its timeout and was killed."""


class CommandOutputError(AgentPrResponderError):
    """A command's output is not UTF-8."""


class CommandDirectoryError(AgentPrResponderError):
    """A command's working directory is not a directory."""


class RoundRefusedError(AgentPrResponderError):
    """The pull request may not have a round started on it."""


class WorkspaceError(AgentPrResponderError):
    """The clone, the worktree or the state directory failed."""


class SetupFailedError(AgentPrResponderError):
    """The repository's setup command failed."""


class WorkerError(AgentPrResponderError):
    """The worker model failed or gave no valid answer."""


class OwnReviewError(AgentPrResponderError):
    """The own review did not run."""


class ChecksFailedError(AgentPrResponderError):
    """The repository's checks failed after the worker's second pass."""


class PushFailedError(AgentPrResponderError):
    """git's push failed or did not reach the branch."""


class IsolationError(AgentPrResponderError):
    """The worker user is missing, refused, or can reach what it must not."""


class WorkLimitError(AgentPrResponderError):
    """The jobs started today cannot be counted, so none may be started."""
