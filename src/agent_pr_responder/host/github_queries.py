"""The GraphQL query texts GitHubHost sends. Every one is a query."""

from agent_pr_responder.host.port import THREAD_COMMENTS_LIMIT

VIEWER_QUERY = "query { viewer { login } }"

PULL_REQUEST_QUERY = """\
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      id url title state author { __typename login } baseRefName headRefName headRefOid
      isDraft isCrossRepository headRepository { viewerPermission }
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
            nodes {{ author {{ __typename login }} body createdAt url }}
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
        nodes { id author { __typename login } body createdAt url }
      }
    }
  }
}"""

REVIEWS_QUERY = """\
query(
  $owner: String!, $name: String!, $number: Int!, $pageSize: Int!, $cursor: String
) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      reviews(first: $pageSize, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id author { __typename login } submittedAt
          comments(first: 1) { nodes { body } }
        }
      }
    }
  }
}"""

# `totalCount` here counts events the query does not return, so the newest
# event's id is what shows that a request was recorded.
LATEST_REVIEW_REQUEST_QUERY = """\
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      timelineItems(itemTypes: [REVIEW_REQUESTED_EVENT], last: 1) {
        nodes { ... on ReviewRequestedEvent { id } }
      }
    }
  }
}"""

OPEN_PULL_REQUESTS_QUERY = """\
query($pageSize: Int!, $cursor: String) {
  viewer {
    pullRequests(states: OPEN, first: $pageSize, after: $cursor) {
      pageInfo { hasNextPage endCursor }
      nodes { url }
    }
  }
}"""

AUTHORED_PULL_REQUESTS_QUERY = """\
query($searchQuery: String!, $pageSize: Int!, $cursor: String) {
  search(type: ISSUE, query: $searchQuery, first: $pageSize, after: $cursor) {
    issueCount
    pageInfo { hasNextPage endCursor }
    nodes { ... on PullRequest { url state } }
  }
}"""

BRANCH_HEAD_QUERY = """\
query($owner: String!, $name: String!, $qualifiedName: String!) {
  repository(owner: $owner, name: $name) {
    ref(qualifiedName: $qualifiedName) { target { oid } }
  }
}"""

MERGE_READINESS_QUERY = """\
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      headRefOid mergeStateStatus
      commits(last: 1) {
        nodes { commit { oid statusCheckRollup { state } } }
      }
    }
  }
}"""

# `$settings` is `HEAD:{path}`: HEAD is the default branch, whatever its name.
SETTINGS_FILE_QUERY = """\
query($owner: String!, $name: String!, $settings: String!) {
  repository(owner: $owner, name: $name) {
    object(expression: $settings) { ... on Blob { text isTruncated } }
  }
}"""

REPOSITORY_PULL_REQUESTS_QUERY = """\
query(
  $owner: String!, $name: String!, $settings: String!, $pageSize: Int!, $cursor: String
) {
  repository(owner: $owner, name: $name) {
    object(expression: $settings) { ... on Blob { text isTruncated } }
    pullRequests(
      states: OPEN, first: $pageSize, after: $cursor
      orderBy: {field: CREATED_AT, direction: ASC}
    ) {
      pageInfo { hasNextPage endCursor }
      nodes {
        url author { __typename login } isDraft isCrossRepository headRefOid
      }
    }
  }
}"""
