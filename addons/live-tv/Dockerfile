# Home Assistant Addon — Live TV
ARG BUILD_FROM=ghcr.io/home-assistant/base:latest
FROM ${BUILD_FROM}

ENV PYTHONUNBUFFERED=1

# Runtime deps: bashio (bash/curl/jq) and uv (installs the app and its Python).
RUN apk add --no-cache bash curl jq ca-certificates \
    && curl -LsSf https://astral.sh/uv/install.sh \
        | env UV_INSTALL_DIR="/usr/local/bin" sh \
    && rm -rf /tmp/*

# The Supervisor passes `version:` from config.yaml as BUILD_VERSION: the release of
# AmineDjeghri/live-tv-addon whose wheel is installed.
ARG BUILD_VERSION

# Install from PyPI (the base image's pip.conf points at wheels.home-assistant.io); build-base
# covers deps without a musllinux wheel. uv fetches the exact Python the app requires.
ENV UV_TOOL_DIR=/opt/uv-tools UV_TOOL_BIN_DIR=/usr/local/bin
RUN apk add --no-cache --virtual .live-tv-build build-base \
    && : "${BUILD_VERSION:?BUILD_VERSION build arg is required}" \
    && uv tool install --python 3.14.7 \
           --default-index https://pypi.org/simple \
           --index-strategy unsafe-best-match \
           "https://github.com/AmineDjeghri/live-tv-addon/releases/download/v${BUILD_VERSION}/live_tv-${BUILD_VERSION}-py3-none-any.whl" \
    && apk del .live-tv-build \
    && rm -rf /root/.cache /tmp/*

COPY run.sh /
RUN chmod a+x /run.sh
ENTRYPOINT ["/run.sh"]
