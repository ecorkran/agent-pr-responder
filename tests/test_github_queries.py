from types import ModuleType

import pytest

from agent_pr_responder.host import github_mutations, github_queries


def texts(module: ModuleType) -> list[str]:
    """Every GraphQL text the module defines."""
    return [value for name, value in vars(module).items() if name.endswith(SUFFIXES)]


SUFFIXES = ("_QUERY", "_MUTATION")


def test_both_modules_define_texts() -> None:
    assert len(texts(github_queries)) == 12
    assert len(texts(github_mutations)) == 4


@pytest.mark.parametrize("query", texts(github_queries))
def test_no_query_is_a_mutation(query: str) -> None:
    assert query.startswith("query")
    assert "mutation" not in query.lower()


@pytest.mark.parametrize("mutation", texts(github_mutations))
def test_every_mutation_text_is_a_mutation(mutation: str) -> None:
    assert mutation.startswith("mutation")


def test_pull_request_query_reads_fork_and_permission_fields() -> None:
    query = github_queries.PULL_REQUEST_QUERY
    assert "isCrossRepository" in query
    assert "headRepository { viewerPermission }" in query


@pytest.mark.parametrize("field", ["id", "baseRefName", "isDraft"])
def test_pull_request_query_reads_the_round_fields(field: str) -> None:
    assert field in github_queries.PULL_REQUEST_QUERY.split()
