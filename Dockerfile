# One agent-pr-responder instance for one person (slice 105, design D9).
#
# Stages, in order: `build` (locked dependencies and the package), `base` (what
# an instance runs on), `test` (the container tests, run as root), `runtime`
# (last, so a build with no --target makes the instance's image).

# Pinned by version tag and digest, read from the publisher: 3.12.16 on Debian 13.
ARG PYTHON_IMAGE=python:3.12.16-slim-trixie@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
# Pinned by version tag and digest, read from the publisher (the index digest).
ARG UV_IMAGE=ghcr.io/astral-sh/uv:0.13.5@sha256:32a7bb39b496babbd997b0a39a4d66c126bdaf5661b302bf6f06abda8deca6ff

FROM ${UV_IMAGE} AS uv

FROM ${PYTHON_IMAGE} AS build
ARG TARGETARCH
# The version the project's tests are recorded against: the first line of
# tests/fixtures/gh-version.txt (tests/test_dockerfile_pins.py keeps them equal).
ARG GH_VERSION=2.102.0
# From the release's checksums file, one per architecture.
ARG GH_SHA256_AMD64=bb766f710eef8ede859c18578c72c327597cd4c8a85b06001b1f3843c6019386
ARG GH_SHA256_ARM64=7862c86c72f43df3a2d93ddde6f473285b4e2af61b494849846827e513ef6484
ENV UV_PROJECT_ENVIRONMENT=/opt/agent-pr-responder/.venv \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /src
COPY pyproject.toml uv.lock ./
COPY src ./src
RUN uv sync --frozen --no-dev --no-editable
RUN apt-get update \
    && apt-get install --no-install-recommends -y ca-certificates curl \
    && rm -rf /var/lib/apt/lists/*
RUN case "${TARGETARCH}" in \
      amd64) GH_SHA256="${GH_SHA256_AMD64}" ;; \
      arm64) GH_SHA256="${GH_SHA256_ARM64}" ;; \
      *) echo "unsupported architecture: ${TARGETARCH}" >&2; exit 1 ;; \
    esac \
    && ARCHIVE="gh_${GH_VERSION}_linux_${TARGETARCH}.tar.gz" \
    && curl -fsSL -o "/tmp/${ARCHIVE}" \
         "https://github.com/cli/cli/releases/download/v${GH_VERSION}/${ARCHIVE}" \
    && echo "${GH_SHA256}  /tmp/${ARCHIVE}" | sha256sum -c - \
    && tar -xzf "/tmp/${ARCHIVE}" -C /tmp \
    && install -m 0755 "/tmp/gh_${GH_VERSION}_linux_${TARGETARCH}/bin/gh" /usr/local/bin/gh

FROM ${PYTHON_IMAGE} AS base
# One id for the worker user and its group. The host sign-ins live under /root,
# which is mode 700, so this user cannot read them.
ARG WORKER_ID=10001
# git comes from the Debian archive and is not pinned to a package version,
# which the archive stops serving at its next update; agent-pr-responder checks git's
# version itself.
RUN apt-get update \
    && apt-get install --no-install-recommends -y ca-certificates git \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --gid "${WORKER_ID}" worker \
    && useradd --uid "${WORKER_ID}" --gid "${WORKER_ID}" --create-home worker \
    && chmod 700 /root
COPY --from=uv /uv /uvx /usr/local/bin/
COPY --from=build /usr/local/bin/gh /usr/local/bin/gh
COPY --from=build /opt/agent-pr-responder /opt/agent-pr-responder
ENV PATH="/opt/agent-pr-responder/.venv/bin:${PATH}" \
    XDG_STATE_HOME=/var/lib \
    AGENT_PR_RESPONDER_WORKER_USER=worker \
    PYTHONUNBUFFERED=1
ENTRYPOINT ["agent-pr-responder"]
CMD ["watch"]

FROM base AS test
ENV UV_PROJECT_ENVIRONMENT=/opt/agent-pr-responder/.venv \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never
WORKDIR /opt/agent-pr-responder-tests
COPY pyproject.toml uv.lock ./
COPY src ./src
RUN uv sync --frozen --no-editable
COPY tests ./tests
ENTRYPOINT ["pytest"]
CMD ["tests/container"]

FROM base AS runtime
