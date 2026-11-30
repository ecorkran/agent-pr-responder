import pytest

from review_agent.host import github_queries

QUERIES = [
    github_queries.VIEWER_QUERY,
    github_queries.PULL_REQUEST_QUERY,
    github_queries.REVIEW_THREADS_QUERY,
    github_queries.COMMENTS_QUERY,
    github_queries.REVIEWS_QUERY,
    github_queries.BRANCH_HEAD_QUERY,
]


@pytest.mark.parametrize("query", QUERIES)
def test_no_query_is_a_mutation(query: str) -> None:
    assert "mutation" not in query.lower()


def test_pull_request_query_reads_fork_and_permission_fields() -> None:
    query = github_queries.PULL_REQUEST_QUERY
    assert "isCrossRepository" in query
    assert "headRepository { viewerPermission }" in query


@pytest.mark.parametrize("field", ["id", "baseRefName", "isDraft"])
def test_pull_request_query_reads_the_round_fields(field: str) -> None:
    assert field in github_queries.PULL_REQUEST_QUERY.split()
