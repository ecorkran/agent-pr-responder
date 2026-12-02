"""Pydantic models of the GraphQL responses GitHubHost reads."""

from review_agent.host.github_responses.add_comment_data import AddCommentData
from review_agent.host.github_responses.add_comment_payload import AddCommentPayload
from review_agent.host.github_responses.author import Author
from review_agent.host.github_responses.authored_pull_request_node import (
    AuthoredPullRequestNode,
)
from review_agent.host.github_responses.authored_pull_requests_data import (
    AuthoredPullRequestsData,
)
from review_agent.host.github_responses.branch_head_data import BranchHeadData
from review_agent.host.github_responses.branch_head_repository import (
    BranchHeadRepository,
)
from review_agent.host.github_responses.branch_rule_node import BranchRuleNode
from review_agent.host.github_responses.comment_edge import CommentEdge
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
from review_agent.host.github_responses.id_node import IdNode
from review_agent.host.github_responses.merge_readiness_pull_request import (
    MergeReadinessPullRequest,
)
from review_agent.host.github_responses.open_pull_request_node import (
    OpenPullRequestNode,
)
from review_agent.host.github_responses.open_pull_requests_data import (
    OpenPullRequestsData,
)
from review_agent.host.github_responses.open_pull_requests_viewer import (
    OpenPullRequestsViewer,
)
from review_agent.host.github_responses.page_info import PageInfo
from review_agent.host.github_responses.pull_request_node import PullRequestNode
from review_agent.host.github_responses.readiness_commit import ReadinessCommit
from review_agent.host.github_responses.readiness_commit_node import (
    ReadinessCommitNode,
)
from review_agent.host.github_responses.readiness_commits import ReadinessCommits
from review_agent.host.github_responses.ref_node import RefNode
from review_agent.host.github_responses.ref_target import RefTarget
from review_agent.host.github_responses.reply_data import ReplyData
from review_agent.host.github_responses.reply_payload import ReplyPayload
from review_agent.host.github_responses.repository import Repository
from review_agent.host.github_responses.repository_data import RepositoryData
from review_agent.host.github_responses.resolve_thread_data import ResolveThreadData
from review_agent.host.github_responses.resolve_thread_payload import (
    ResolveThreadPayload,
)
from review_agent.host.github_responses.review_node import ReviewNode
from review_agent.host.github_responses.review_requests_pull_request import (
    ReviewRequestEvents,
    ReviewRequestsPullRequest,
)
from review_agent.host.github_responses.reviews_pull_request import (
    ReviewsPullRequest,
)
from review_agent.host.github_responses.search_connection import SearchConnection
from review_agent.host.github_responses.status_check_rollup import StatusCheckRollup
from review_agent.host.github_responses.thread_comment_node import ThreadCommentNode
from review_agent.host.github_responses.thread_node import ThreadNode
from review_agent.host.github_responses.threads_pull_request import (
    ThreadsPullRequest,
)
from review_agent.host.github_responses.update_comment_data import UpdateCommentData
from review_agent.host.github_responses.update_comment_payload import (
    UpdateCommentPayload,
)
from review_agent.host.github_responses.viewer import Viewer
from review_agent.host.github_responses.viewer_data import ViewerData

ViewerResponse = GraphQLResponse[ViewerData]
OpenPullRequestsResponse = GraphQLResponse[OpenPullRequestsData]
AuthoredPullRequestsResponse = GraphQLResponse[AuthoredPullRequestsData]
PullRequestResponse = GraphQLResponse[RepositoryData[PullRequestNode]]
ThreadsResponse = GraphQLResponse[RepositoryData[ThreadsPullRequest]]
CommentsResponse = GraphQLResponse[RepositoryData[CommentsPullRequest]]
ReviewsResponse = GraphQLResponse[RepositoryData[ReviewsPullRequest]]
MergeReadinessResponse = GraphQLResponse[RepositoryData[MergeReadinessPullRequest]]
ReviewRequestsResponse = GraphQLResponse[RepositoryData[ReviewRequestsPullRequest]]
BranchHeadResponse = GraphQLResponse[BranchHeadData]
ReplyResponse = GraphQLResponse[ReplyData]
ResolveThreadResponse = GraphQLResponse[ResolveThreadData]
AddCommentResponse = GraphQLResponse[AddCommentData]
UpdateCommentResponse = GraphQLResponse[UpdateCommentData]

__all__ = [
    "AddCommentData",
    "AddCommentPayload",
    "CommentEdge",
    "IdNode",
    "ReplyData",
    "ReplyPayload",
    "ResolveThreadData",
    "ResolveThreadPayload",
    "UpdateCommentData",
    "UpdateCommentPayload",
    "ReplyResponse",
    "ResolveThreadResponse",
    "AddCommentResponse",
    "UpdateCommentResponse",
    "Author",
    "AuthoredPullRequestNode",
    "AuthoredPullRequestsData",
    "AuthoredPullRequestsResponse",
    "SearchConnection",
    "BranchHeadData",
    "BranchHeadRepository",
    "BranchHeadResponse",
    "BranchRuleNode",
    "CommentNode",
    "CommentsPullRequest",
    "CommentsResponse",
    "Connection",
    "GraphQLError",
    "GraphQLResponse",
    "HeadRepositoryNode",
    "MergeReadinessPullRequest",
    "MergeReadinessResponse",
    "OpenPullRequestNode",
    "OpenPullRequestsData",
    "OpenPullRequestsResponse",
    "OpenPullRequestsViewer",
    "PageInfo",
    "PullRequestNode",
    "PullRequestResponse",
    "ReadinessCommit",
    "ReadinessCommitNode",
    "ReadinessCommits",
    "RefNode",
    "RefTarget",
    "Repository",
    "RepositoryData",
    "ReviewNode",
    "ReviewRequestEvents",
    "ReviewRequestsPullRequest",
    "ReviewRequestsResponse",
    "ReviewsPullRequest",
    "ReviewsResponse",
    "StatusCheckRollup",
    "ThreadCommentNode",
    "ThreadNode",
    "ThreadsPullRequest",
    "ThreadsResponse",
    "Viewer",
    "ViewerData",
    "ViewerResponse",
]
