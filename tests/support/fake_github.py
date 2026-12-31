"""`gh api graphql` over repositories held in memory, for a real `GitHubHost`.

It answers the queries of a poll and a round. A call must carry a token made for
the repository it is about, as GitHub would have it.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

from agent_pr_responder.host import github_mutations as mutations
from agent_pr_responder.host import github_queries as queries

TIME = "2026-11-30T{hour:02}:00:00Z"
Node = dict[str, object]


def _author(login: str, is_app: bool = False) -> Node:
    return {"__typename": "Bot" if is_app else "User", "login": login}


def _page(nodes: Sequence[Node]) -> Node:
    pages: Node = {"hasNextPage": False, "endCursor": None}
    return {"pageInfo": pages, "nodes": list(nodes)}


@dataclass
class FakeRepository:
    """One repository with one open pull request."""

    owner: str
    name: str
    author: str
    settings: str
    head_ref: str
    # The commit the pull request is at, and the branch's own head.
    head: str
    branch_head: str
    threads: list[Node] = field(default_factory=list[Node])
    comments: list[Node] = field(default_factory=list[Node])
    reviews: list[Node] = field(default_factory=list[Node])
    # What was written, as the mutation's fields.
    written: list[Mapping[str, str]] = field(default_factory=list[Mapping[str, str]])

    @property
    def url(self) -> str:
        """The pull request's address."""
        return f"https://github.com/{self.owner}/{self.name}/pull/1"

    def add_review(self, number: int, reviewer: str, finding: str) -> None:
        """A review with one open thread, later than the ones before it."""
        when = TIME.format(hour=number)
        self.reviews.append(
            {
                "id": f"PRR_{self.name}_{number}",
                "author": _author(reviewer, is_app=True),
                "submittedAt": when,
                "comments": {"nodes": [{"body": finding}]},
            }
        )
        comment: Node = {
            "author": _author(reviewer, is_app=True),
            "body": finding,
            "createdAt": when,
            "url": f"{self.url}#discussion_{number}",
        }
        self.threads.append(
            {
                "id": f"T_{self.name}_{number}",
                "isResolved": False,
                "isOutdated": False,
                "path": "file.txt",
                "line": 1,
                "comments": _page([comment]),
            }
        )

    def pull_request(self) -> Node:
        """The pull request's own fields. An app is told no permission."""
        return {
            "id": f"PR_{self.name}",
            "url": self.url,
            "title": f"Title of {self.name}",
            "state": "OPEN",
            "author": _author(self.author),
            "baseRefName": "main",
            "headRefName": self.head_ref,
            "headRefOid": self.head,
            "isDraft": False,
            "isCrossRepository": False,
            "headRepository": {"viewerPermission": None},
        }


@dataclass
class FakeGitHub:
    """Answers a `gh api graphql` call by its query."""

    app: str
    repositories: list[FakeRepository]

    def answer(self, argv: Sequence[str], token: str) -> str:
        """The response to the call that `token` signs."""
        fields = dict(argument.split("=", 1) for argument in argv if "=" in argument)
        query = fields.pop("query")
        repository = self._of_token(token)
        if "owner" in fields:
            assert (fields["owner"], fields["name"]) == (
                repository.owner,
                repository.name,
            ), "a token of another repository"
            return self._read(repository, query)
        assert repository.name in repr(fields), "a token of another repository"
        repository.written.append(fields)
        return json.dumps({"data": self._write(repository, query, fields)})

    def _of_token(self, token: str) -> FakeRepository:
        """Tokens of the tests' API begin with the name of their repository."""
        (found,) = [
            repository
            for repository in self.repositories
            if token.startswith(f"ghs_{repository.name}-")
        ]
        return found

    def _read(self, repository: FakeRepository, query: str) -> str:
        pull: Node = repository.pull_request()
        blob: Node = {"text": repository.settings, "isTruncated": False}
        listed = {
            key: pull[key]
            for key in ("url", "author", "isDraft", "isCrossRepository", "headRefOid")
        }
        answers: dict[str, Node] = {
            queries.SETTINGS_FILE_QUERY: {"object": blob},
            queries.REPOSITORY_PULL_REQUESTS_QUERY: {
                "object": blob,
                "pullRequests": _page([listed]),
            },
            queries.PULL_REQUEST_QUERY: {"pullRequest": pull},
            queries.COMMENTS_QUERY: {
                "pullRequest": {"comments": _page(repository.comments)}
            },
            queries.REVIEWS_QUERY: {
                "pullRequest": {"reviews": _page(repository.reviews)}
            },
            queries.REVIEW_THREADS_QUERY: {
                "pullRequest": {"reviewThreads": _page(repository.threads)}
            },
            queries.BRANCH_HEAD_QUERY: {
                "ref": {"target": {"oid": repository.branch_head}}
            },
        }
        return json.dumps({"data": {"repository": answers[query]}})

    def _write(
        self, repository: FakeRepository, mutation: str, fields: Mapping[str, str]
    ) -> Node:
        if mutation == mutations.ADD_COMMENT_MUTATION:
            node: Node = {
                "id": f"IC_{repository.name}",
                "author": _author(self.app, is_app=True),
                "body": fields["body"],
                "createdAt": TIME.format(hour=12),
                "url": f"{repository.url}#issuecomment-1",
            }
            repository.comments.append(node)
            return {"addComment": {"commentEdge": {"node": node}}}
        if mutation == mutations.UPDATE_COMMENT_MUTATION:
            (node,) = [n for n in repository.comments if n["id"] == fields["id"]]
            node["body"] = fields["body"]
            return {"updateIssueComment": {"issueComment": {"id": fields["id"]}}}
        (thread,) = [n for n in repository.threads if n["id"] == fields["threadId"]]
        if mutation == mutations.RESOLVE_THREAD_MUTATION:
            thread["isResolved"] = True
            return {"resolveReviewThread": {"thread": {"id": fields["threadId"]}}}
        assert mutation == mutations.REPLY_TO_THREAD_MUTATION
        return {"addPullRequestReviewThreadReply": {"comment": {"id": "PRRC"}}}
