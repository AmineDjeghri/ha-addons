ARG BUILD_FROM=nousresearch/hermes-agent:v1.1.1
FROM ${BUILD_FROM}

# Put the image's uv and Chromium on PATH for user scripts.
RUN ln -s /opt/hermes/tools/uv-*/uv /usr/local/bin/uv \
    && ln -s "$(cat /etc/hermes/chromium-executable-path)" /usr/local/bin/chromium

# The image's own entrypoint, started the way Hermes documents for Docker.
CMD ["gateway", "run"]
