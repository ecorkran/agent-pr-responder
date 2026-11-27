"""The GraphQL query texts GitHubHost sends. Every one is a query."""

from review_agent.host.port import THREAD_COMMENTS_LIMIT

VIEWER_QUERY = "query { viewer { login } }"

PULL_REQUEST_QUERY = """\
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      url title state author { login } headRefName headRefOid
      isCrossRepository headRepository { viewerPermission }
    }
  }
}"""

REVIEW_THREADS_QUERY = f"""\
query(
  $owner: String!, $name: String!, $number: Int!, $pageSize: Int!, $cursor: String
) {{
  repository(owner: $owner, name: $name) {{
    pullRequest(number: $number) {{
      reviewThreads(first: $pageSize, after: $cursor) {{
        pageInfo {{ hasNextPage endCursor }}
        nodes {{
          id isResolved isOutdated path line
          comments(first: {THREAD_COMMENTS_LIMIT}) {{
            pageInfo {{ hasNextPage }}
            nodes {{ author {{ login }} body createdAt url }}
          }}
        }}
      }}
    }}
  }}
}}"""

COMMENTS_QUERY = """\
query(
  $owner: String!, $name: String!, $number: Int!, $pageSize: Int!, $cursor: String
) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      comments(first: $pageSize, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes { id author { login } body createdAt url }
      }
    }
  }
}"""
