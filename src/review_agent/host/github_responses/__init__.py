"""Pydantic models of the GraphQL responses GitHubHost reads."""

from review_agent.host.github_responses.author import Author
from review_agent.host.github_responses.branch_head_data import BranchHeadData
from review_agent.host.github_responses.branch_head_repository import (
    BranchHeadRepository,
)
from review_agent.host.github_responses.comment_node import CommentNode
from review_agent.host.github_responses.comments_pull_request import (
    CommentsPullRequest,
)
from review_agent.host.github_responses.connection import Connection
from review_agent.host.github_responses.graphql_error import GraphQLError
from review_agent.host.github_responses.graphql_response import GraphQLResponse
from review_agent.host.github_responses.head_repository_node import (
    HeadRepositoryNode,
)
from review_agent.host.github_responses.page_info import PageInfo
from review_agent.host.github_responses.pull_request_node import PullRequestNode
from review_agent.host.github_responses.ref_node import RefNode
from review_agent.host.github_responses.ref_target import RefTarget
from review_agent.host.github_responses.repository import Repository
from review_agent.host.github_responses.repository_data import RepositoryData
from review_agent.host.github_responses.review_node import ReviewNode
from review_agent.host.github_responses.reviews_pull_request import (
    ReviewsPullRequest,
)
from review_agent.host.github_responses.thread_comment_node import ThreadCommentNode
from review_agent.host.github_responses.thread_node import ThreadNode
from review_agent.host.github_responses.threads_pull_request import (
    ThreadsPullRequest,
)
from review_agent.host.github_responses.viewer import Viewer
from review_agent.host.github_responses.viewer_data import ViewerData

ViewerResponse = GraphQLResponse[ViewerData]
PullRequestResponse = GraphQLResponse[RepositoryData[PullRequestNode]]
ThreadsResponse = GraphQLResponse[RepositoryData[ThreadsPullRequest]]
CommentsResponse = GraphQLResponse[RepositoryData[CommentsPullRequest]]
ReviewsResponse = GraphQLResponse[RepositoryData[ReviewsPullRequest]]
BranchHeadResponse = GraphQLResponse[BranchHeadData]

__all__ = [
    "Author",
    "BranchHeadData",
    "BranchHeadRepository",
    "BranchHeadResponse",
    "CommentNode",
    "CommentsPullRequest",
    "CommentsResponse",
    "Connection",
    "GraphQLError",
    "GraphQLResponse",
    "HeadRepositoryNode",
    "PageInfo",
    "PullRequestNode",
    "PullRequestResponse",
    "RefNode",
    "RefTarget",
    "Repository",
    "RepositoryData",
    "ReviewNode",
    "ReviewsPullRequest",
    "ReviewsResponse",
    "ThreadCommentNode",
    "ThreadNode",
    "ThreadsPullRequest",
    "ThreadsResponse",
    "Viewer",
    "ViewerData",
    "ViewerResponse",
]
