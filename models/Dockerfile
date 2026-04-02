# Reproducible ML environment (CPU). Extend with nvidia/cuda base images for GPU training.
FROM python:3.11-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_LINK_MODE=copy

WORKDIR /workspace/models

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.5.11 /uv /usr/local/bin/uv

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --python 3.11 --no-dev

COPY . .

# Optional (large): uncomment to bake the full TensorFlow stack into the image
# RUN uv sync --frozen --python 3.11 --extra full

CMD ["uv", "run", "python", "pipeline.py", "--help"]
