"""The marker that begins a round-record comment."""

ROUND_RECORD_MARKER = "<!-- agent-pr-responder:round-record -->"
# Written before the rename of 20261229. Read, never written: without it an open
# pull request would lose its rounds and start again from round 1.
EARLIER_ROUND_RECORD_MARKER = "<!-- agent-review:round-record -->"
READABLE_ROUND_RECORD_MARKERS = (ROUND_RECORD_MARKER, EARLIER_ROUND_RECORD_MARKER)
DETAILS_TAG = "<details>"
