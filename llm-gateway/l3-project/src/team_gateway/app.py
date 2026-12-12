"""HTTP surface: an OpenAI-compatible endpoint plus admin and report routes."""

from __future__ import annotations

from fastapi import FastAPI

from team_gateway.gateway import Gateway


def create_app(gateway: Gateway, *, admin_token: str) -> FastAPI:
    """Build the app.

    Routes:
    - `POST /v1/chat/completions` (JSON or SSE when `stream=true`, ending with `data: [DONE]`).
    - `GET /v1/models`: only the aliases the calling key may use.
    - `POST /admin/keys` (`Authorization: Bearer <admin_token>`, compared in constant time):
      issue a key via `gateway.deps.keys`, returns the secret once.
    - `GET /admin/usage?since=&until=` (admin token): `usage_report(gateway.deps.audit, ...)`.
    - `GET /health`: replica liveness and the deployments in cooldown.

    `ChatCompletionChunk` is an internal type: render it on the wire as an OpenAI
    `chat.completion.chunk` (`choices[0].delta.content`, usage on the last chunk).

    Error mapping, in the OpenAI error envelope `{"error": {"message", "type", "code"}}`:
    `InvalidKey` 401, `ModelNotAllowed` 403, `RateLimited`/`BudgetExceeded` 429 (+ `Retry-After`),
    `NoHealthyDeployment` 503. Provider keys and upstream URLs never appear in any response.
    """
    raise NotImplementedError


def build_app_from_env() -> FastAPI:
    """Production wiring of one replica (`uvicorn --factory team_gateway.app:build_app_from_env`).

    Reads `REDIS_URL`, `DATABASE_URL`, `ADMIN_TOKEN`, the provider keys named by each
    `Deployment.api_key_ref`, and a deployments/prices/team-budgets config file (`GATEWAY_CONFIG`).
    Builds `RedisBucketStore`, `RedisSpendStore`, `PostgresKeyStore`, `PostgresAuditSink`,
    `HttpUpstream`, `Router` and `SystemClock`, and closes the Redis client, the database
    connection and the httpx2 client in the app lifespan. A missing variable or provider key fails
    at startup, not on the first request. Not called by the default tests.
    """
    raise NotImplementedError
