"""Pydantic models of the GraphQL responses GitHubHost reads."""

from agent_pr_responder.host.github_responses.add_comment_data import AddCommentData
from agent_pr_responder.host.github_responses.add_comment_payload import (
    AddCommentPayload,
)
from agent_pr_responder.host.github_responses.author import Author
from agent_pr_responder.host.github_responses.authored_pull_request_node import (
    AuthoredPullRequestNode,
)
from agent_pr_responder.host.github_responses.authored_pull_requests_data import (
    AuthoredPullRequestsData,
)
from agent_pr_responder.host.github_responses.branch_head_data import BranchHeadData
from agent_pr_responder.host.github_responses.branch_head_repository import (
    BranchHeadRepository,
)
from agent_pr_responder.host.github_responses.branch_rule_node import BranchRuleNode
from agent_pr_responder.host.github_responses.comment_edge import CommentEdge
from agent_pr_responder.host.github_responses.comment_node import CommentNode
from agent_pr_responder.host.github_responses.comments_pull_request import (
    CommentsPullRequest,
)
from agent_pr_responder.host.github_responses.connection import Connection
from agent_pr_responder.host.github_responses.graphql_error import GraphQLError
from agent_pr_responder.host.github_responses.graphql_response import GraphQLResponse
from agent_pr_responder.host.github_responses.head_repository_node import (
    HeadRepositoryNode,
)
from agent_pr_responder.host.github_responses.id_node import IdNode
from agent_pr_responder.host.github_responses.merge_readiness_pull_request import (
    MergeReadinessPullRequest,
)
from agent_pr_responder.host.github_responses.open_pull_request_node import (
    OpenPullRequestNode,
)
from agent_pr_responder.host.github_responses.open_pull_requests_data import (
    OpenPullRequestsData,
)
from agent_pr_responder.host.github_responses.open_pull_requests_viewer import (
    OpenPullRequestsViewer,
)
from agent_pr_responder.host.github_responses.page_info import PageInfo
from agent_pr_responder.host.github_responses.pull_request_node import PullRequestNode
from agent_pr_responder.host.github_responses.readiness_commit import ReadinessCommit
from agent_pr_responder.host.github_responses.readiness_commit_node import (
    ReadinessCommitNode,
)
from agent_pr_responder.host.github_responses.readiness_commits import ReadinessCommits
from agent_pr_responder.host.github_responses.ref_node import RefNode
from agent_pr_responder.host.github_responses.ref_target import RefTarget
from agent_pr_responder.host.github_responses.reply_data import ReplyData
from agent_pr_responder.host.github_responses.reply_payload import ReplyPayload
from agent_pr_responder.host.github_responses.repository import Repository
from agent_pr_responder.host.github_responses.repository_data import RepositoryData
from agent_pr_responder.host.github_responses.repository_pull_requests_data import (
    RepositoryPullRequestNode,
    RepositoryPullRequestsData,
)
from agent_pr_responder.host.github_responses.resolve_thread_data import (
    ResolveThreadData,
)
from agent_pr_responder.host.github_responses.resolve_thread_payload import (
    ResolveThreadPayload,
)
from agent_pr_responder.host.github_responses.review_comment_node import (
    ReviewCommentNode,
)
from agent_pr_responder.host.github_responses.review_comments import ReviewComments
from agent_pr_responder.host.github_responses.review_node import ReviewNode
from agent_pr_responder.host.github_responses.review_requests_pull_request import (
    ReviewRequestEvents,
    ReviewRequestsPullRequest,
)
from agent_pr_responder.host.github_responses.reviews_pull_request import (
    ReviewsPullRequest,
)
from agent_pr_responder.host.github_responses.search_connection import SearchConnection
from agent_pr_responder.host.github_responses.settings_blob import SettingsBlob
from agent_pr_responder.host.github_responses.settings_file_data import (
    SettingsFileData,
)
from agent_pr_responder.host.github_responses.status_check_rollup import (
    StatusCheckRollup,
)
from agent_pr_responder.host.github_responses.thread_comment_node import (
    ThreadCommentNode,
)
from agent_pr_responder.host.github_responses.thread_node import ThreadNode
from agent_pr_responder.host.github_responses.threads_pull_request import (
    ThreadsPullRequest,
)
from agent_pr_responder.host.github_responses.update_comment_data import (
    UpdateCommentData,
)
from agent_pr_responder.host.github_responses.update_comment_payload import (
    UpdateCommentPayload,
)
from agent_pr_responder.host.github_responses.viewer import Viewer
from agent_pr_responder.host.github_responses.viewer_data import ViewerData

ViewerResponse = GraphQLResponse[ViewerData]
OpenPullRequestsResponse = GraphQLResponse[OpenPullRequestsData]
AuthoredPullRequestsResponse = GraphQLResponse[AuthoredPullRequestsData]
PullRequestResponse = GraphQLResponse[RepositoryData[PullRequestNode]]
ThreadsResponse = GraphQLResponse[RepositoryData[ThreadsPullRequest]]
CommentsResponse = GraphQLResponse[RepositoryData[CommentsPullRequest]]
ReviewsResponse = GraphQLResponse[RepositoryData[ReviewsPullRequest]]
MergeReadinessResponse = GraphQLResponse[RepositoryData[MergeReadinessPullRequest]]
ReviewRequestsResponse = GraphQLResponse[RepositoryData[ReviewRequestsPullRequest]]
SettingsFileResponse = GraphQLResponse[SettingsFileData]
RepositoryPullRequestsResponse = GraphQLResponse[RepositoryPullRequestsData]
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
    "RepositoryPullRequestNode",
    "RepositoryPullRequestsData",
    "RepositoryPullRequestsResponse",
    "SettingsBlob",
    "SettingsFileData",
    "SettingsFileResponse",
    "ReviewCommentNode",
    "ReviewComments",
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
