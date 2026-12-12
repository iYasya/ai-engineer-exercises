# TODO: multi-stage build for the API and the worker (same image, different command).
# Compare the final image size with a single-stage build and note it in the README.

# --- builder stage ---
# TODO: FROM python:3.12-slim AS builder; copy uv from ghcr.io/astral-sh/uv (pin the version)
# TODO: copy pyproject.toml + uv.lock FIRST, `uv sync --frozen --no-dev --no-install-project`
#       with a cache mount, so a code change reuses the dependency layer
# TODO: then copy src/ and install the project

# --- runtime stage ---
# TODO: FROM python:3.12-slim; copy only the .venv from the builder
# TODO: create and switch to a non-root user
# TODO: no secrets and no .env in the image; config comes from environment variables
# TODO: EXPOSE 8000, HEALTHCHECK, CMD for the API (the worker overrides it in compose)
