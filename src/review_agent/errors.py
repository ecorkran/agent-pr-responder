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


class RoundRecordError(ReviewAgentError):
    """The round-record comment cannot be read."""


class CommandStartError(ReviewAgentError):
    """A command could not be started."""


class CommandTimedOutError(ReviewAgentError):
    """A command ran past its timeout and was killed."""


class CommandOutputError(ReviewAgentError):
    """A command's output is not UTF-8."""
