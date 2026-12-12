"""Test plan: contract tests for the REST API against `openapi.yaml`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_openapi_yaml_is_valid_and_matches_the_app_routes() -> None:
    """Compare `openapi.yaml` paths and methods with `create_app(...).openapi()`."""
    pytest.skip(TODO)


def test_schemathesis_in_process_against_the_asgi_app() -> None:
    """`schemathesis.openapi.from_asgi` on the app with fakes; every response conforms."""
    pytest.skip(TODO)


@pytest.mark.live
def test_schemathesis_against_a_running_server() -> None:
    """Needs `uvicorn` running on localhost; deselected by default (`pytest -m live`)."""
    pytest.skip(TODO)


def test_rest_grpc_graphql_classification_payload_sizes_are_comparable() -> None:
    """Optional: classify one document through all three styles and compare payload bytes."""
    pytest.skip(TODO)
