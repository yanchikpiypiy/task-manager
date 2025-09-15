FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /code

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-cache

COPY . .

EXPOSE ${PORT}

CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
