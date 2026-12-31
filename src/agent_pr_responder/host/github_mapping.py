"""Turn GraphQL response models into the host port's types."""

from __future__ import annotations

from collections.abc import Sequence

from agent_pr_responder.host.github_responses import (
    Author,
    CommentNode,
    PullRequestNode,
    ReviewNode,
    ThreadCommentNode,
    ThreadNode,
)
from agent_pr_responder.host.port import (
    Operator,
    PullRequest,
    PullRequestComment,
    ReviewThread,
    SubmittedReview,
    ThreadComment,
)
from agent_pr_responder.target import PullRequestRef


def to_operator(host: str, login: str) -> Operator:
    """Return the operator signed in to `host`."""
    return Operator(host=host, login=login)


def to_pull_request(ref: PullRequestRef, node: PullRequestNode) -> PullRequest:
    """Return the port's pull request for a response node."""
    return PullRequest(
        ref=ref,
        url=node.url,
        title=node.title,
        state=node.state,
        author_login=_login(node.author),
        author_is_bot=_is_bot(node.author),
        head_ref=node.headRefName,
        head_sha=node.headRefOid,
        is_cross_repository=node.isCrossRepository,
        viewer_permission=(
            None
            if node.headRepository is None
            else node.headRepository.viewerPermission
        ),
        id=node.id,
        base_ref=node.baseRefName,
        is_draft=node.isDraft,
    )


def to_review_thread(node: ThreadNode) -> ReviewThread:
    """Return the port's thread; `comments_truncated` from the inner page info."""
    return ReviewThread(
        id=node.id,
        is_resolved=node.isResolved,
        is_outdated=node.isOutdated,
        path=node.path,
        line=node.line,
        comments=tuple(to_thread_comment(c) for c in node.comments.nodes),
        comments_truncated=node.comments.pageInfo.hasNextPage,
    )


def to_thread_comment(node: ThreadCommentNode) -> ThreadComment:
    """Return the port's thread comment."""
    return ThreadComment(
        author_login=_login(node.author),
        author_is_bot=_is_bot(node.author),
        body=node.body,
        created_at=node.createdAt,
        url=node.url,
    )


def to_pull_request_comment(node: CommentNode) -> PullRequestComment:
    """Return the port's top-level comment."""
    return PullRequestComment(
        id=node.id,
        author_login=_login(node.author),
        author_is_bot=_is_bot(node.author),
        body=node.body,
        created_at=node.createdAt,
        url=node.url,
    )


def to_submitted_reviews(nodes: Sequence[ReviewNode]) -> list[SubmittedReview]:
    """Return the port's reviews, leaving out those not submitted yet."""
    return [
        SubmittedReview(
            id=node.id,
            author_login=_login(node.author),
            author_is_bot=_is_bot(node.author),
            submitted_at=node.submittedAt,
            first_comment_body=_first_comment_body(node),
        )
        for node in nodes
        if node.submittedAt is not None
    ]


def _first_comment_body(node: ReviewNode) -> str | None:
    """Return the text of the review's first comment, or None where it has none."""
    if not node.comments.nodes:
        return None
    return node.comments.nodes[0].body


def _login(author: Author | None) -> str | None:
    """Return the author's login, or None for a deleted user."""
    return None if author is None else author.login


def _is_bot(author: Author | None) -> bool:
    """Return whether an app is the author."""
    return author is not None and author.is_bot
