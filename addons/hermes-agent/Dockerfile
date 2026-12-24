ARG BUILD_FROM=nousresearch/hermes-agent:v1.1.1
FROM ${BUILD_FROM}

# nginx is only here to translate Home Assistant ingress for the dashboard.
RUN apt-get update \
    && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*

COPY nginx.conf /etc/nginx/ingress.conf
COPY ingress.run /etc/s6-overlay/s6-rc.d/ingress/run
RUN chmod 0755 /etc/s6-overlay/s6-rc.d/ingress/run \
    && echo longrun > /etc/s6-overlay/s6-rc.d/ingress/type \
    && touch /etc/s6-overlay/s6-rc.d/user/contents.d/ingress

COPY run.py /run.py
ENTRYPOINT ["python3", "/run.py"]
CMD []
