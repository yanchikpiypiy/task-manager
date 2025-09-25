FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /code

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-cache

RUN ln -s /code/.venv/bin/alembic /usr/local/bin/alembic

RUN addgroup --gid 1000 workhub && \
    adduser --uid 1000 --gid 1000 --disabled-password --gecos "" workhub

RUN mkdir -p /code/.cache /code/celery /code/logs && \
    chown -R workhub:workhub /code/.cache /code/celery /code/logs /code/.venv

ENV UV_CACHE_DIR=/code/.cache

COPY . .

USER workhub

EXPOSE ${PORT}

CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
