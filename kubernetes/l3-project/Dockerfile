# TODO: multi-stage build: uv builder (uv sync --frozen --no-dev) -> slim runtime, non-root user.
FROM python:3.12-slim
WORKDIR /app
# TODO: copy the virtualenv and src from the builder stage
# TODO: exec-form CMD so the Python process is PID 1 and receives SIGTERM directly
CMD ["python", "-m", "llm_gateway.server"]
