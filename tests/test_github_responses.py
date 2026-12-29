import json

import pytest
from pydantic import ValidationError

from agent_pr_responder.host.github_responses import (
    CommentsResponse,
    PullRequestResponse,
    ReviewsResponse,
    ThreadsResponse,
    ViewerResponse,
)
from agent_pr_responder.host.port import RepositoryPermission
from tests.support.replaying_runner import load_fixture


def test_viewer() -> None:
    response = ViewerResponse.model_validate_json(load_fixture("viewer.json"))
    assert response.data is not None
    assert response.data.viewer.login == "operator-login"


def test_pull_request() -> None:
    response = PullRequestResponse.model_validate_json(
        load_fixture("pull-request.json")
    )
    assert response.data is not None and response.data.repository is not None
    assert response.data.repository.pullRequest is not None


@pytest.mark.parametrize(
    ("name", "count"),
    [("threads.json", 6), ("threads-page-1.json", 4), ("threads-page-2.json", 2)],
)
def test_threads(name: str, count: int) -> None:
    response = ThreadsResponse.model_validate_json(load_fixture(name))
    assert response.data is not None and response.data.repository is not None
    pull_request = response.data.repository.pullRequest
    assert pull_request is not None
    assert len(pull_request.reviewThreads.nodes) == count


def test_comments() -> None:
    response = CommentsResponse.model_validate_json(load_fixture("comments.json"))
    assert response.data is not None and response.data.repository is not None
    pull_request = response.data.repository.pullRequest
    assert pull_request is not None
    assert pull_request.comments.nodes == []


def test_not_found() -> None:
    response = PullRequestResponse.model_validate_json(
        load_fixture("pull-request-not-found.json")
    )
    assert response.data is not None and response.data.repository is not None
    assert response.data.repository.pullRequest is None
    assert response.errors is not None and response.errors[0].message


def test_unknown_state_fails() -> None:
    data = json.loads(load_fixture("pull-request.json"))
    data["data"]["repository"]["pullRequest"]["state"] = "UNKNOWN"
    with pytest.raises(ValidationError):
        PullRequestResponse.model_validate(data)


def test_recorded_pull_request_fork_and_permission_fields() -> None:
    response = PullRequestResponse.model_validate_json(
        load_fixture("pull-request.json")
    )
    assert response.data is not None and response.data.repository is not None
    node = response.data.repository.pullRequest
    assert node is not None
    assert node.isCrossRepository is False
    assert node.headRepository is not None
    assert node.headRepository.viewerPermission == RepositoryPermission.READ


def test_unknown_permission_fails() -> None:
    data = json.loads(load_fixture("pull-request.json"))
    data["data"]["repository"]["pullRequest"]["headRepository"] = {
        "viewerPermission": "OWNER"
    }
    with pytest.raises(ValidationError):
        PullRequestResponse.model_validate(data)


def test_recorded_reviews() -> None:
    response = ReviewsResponse.model_validate_json(load_fixture("reviews.json"))
    assert response.data is not None and response.data.repository is not None
    pull_request = response.data.repository.pullRequest
    assert pull_request is not None
    assert len(pull_request.reviews.nodes) == 6


def test_recorded_squadron_responses() -> None:
    reviews = ReviewsResponse.model_validate_json(load_fixture("squadron-reviews.json"))
    threads = ThreadsResponse.model_validate_json(load_fixture("squadron-threads.json"))
    assert reviews.data is not None and threads.data is not None


@pytest.mark.parametrize("field", ["id", "baseRefName", "isDraft"])
def test_pull_request_without_a_new_field_fails(field: str) -> None:
    data = json.loads(load_fixture("pull-request.json"))
    del data["data"]["repository"]["pullRequest"][field]
    with pytest.raises(ValidationError):
        PullRequestResponse.model_validate(data)
