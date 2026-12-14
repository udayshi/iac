FROM alpine:latest

RUN apk add --no-cache python3 uv
WORKDIR /app

COPY pyproject.toml uv.lock README.md ./
RUN uv sync --locked --no-install-project
COPY main.py test_main.py ./
RUN uv run --no-sync pytest -v \
    && uv sync --locked --no-dev --no-install-project \
    && rm -rf test_main.py .pytest_cache __pycache__

RUN mkdir -p /app/.cache /home/appuser \
    && chown -R 10001:10001 /app /home/appuser \
    && chmod 0000 /tmp \
    && rm -rf /sbin/apk /etc/apk /lib/apk /usr/share/apk /var/cache/apk \
    /usr/sbin/adduser /usr/sbin/addgroup /usr/sbin/deluser /usr/sbin/delgroup

ENV HOME=/home/appuser \
    USER=appuser \
    UV_CACHE_DIR=/app/.cache

USER 10001:10001
EXPOSE 3000

ENTRYPOINT ["uv", "run", "--no-sync", "python", "main.py"]

#docker build --no-cache -t alpine:uv-py .
