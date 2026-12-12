# Home Assistant Addon — Live TV
# BUILD_FROM comes from build.json when the Supervisor passes it; since Supervisor 2026.04 it is no
# longer passed by default, so the argument carries a default (a multi-arch equivalent of the build.json images).
ARG BUILD_FROM=ghcr.io/home-assistant/base:latest
FROM ${BUILD_FROM}

ENV PYTHONUNBUFFERED=1

# Runtime deps: bashio (bash/curl/jq) and uv (installs the app and its Python).
RUN apk add --no-cache bash curl jq ca-certificates \
    && curl -LsSf https://astral.sh/uv/install.sh \
        | env UV_INSTALL_DIR="/usr/local/bin" sh \
    && rm -rf /tmp/*

# Single source of truth for the pinned release: the wheel attached to the GitHub release of
# AmineDjeghri/live-tv-addon. Keep it equal to `version:` in config.yaml.
ENV LIVE_TV_VERSION=1.5.0

# The HA base image ships a pip.conf pointing at wheels.home-assistant.io, which lacks some
# versions; force PyPI. build-base is a temporary fallback for deps without a musllinux wheel.
# The app's `requires-python` is an exact 3.14.x, so uv fetches that interpreter.
ENV UV_TOOL_DIR=/opt/uv-tools UV_TOOL_BIN_DIR=/usr/local/bin
RUN apk add --no-cache --virtual .live-tv-build build-base \
    && uv tool install --python 3.14.7 \
           --default-index https://pypi.org/simple \
           --index-strategy unsafe-best-match \
           "https://github.com/AmineDjeghri/live-tv-addon/releases/download/v${LIVE_TV_VERSION}/live_tv-${LIVE_TV_VERSION}-py3-none-any.whl" \
    && apk del .live-tv-build \
    && rm -rf /root/.cache /tmp/*

COPY run.sh /
RUN chmod a+x /run.sh
ENTRYPOINT ["/run.sh"]
