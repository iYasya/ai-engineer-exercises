"""Private model connectivity and keyless auth: checks the IT team's checklist relies on."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from anthropic import AsyncAnthropicBedrockMantle

from .config import BEDROCK_MODEL_ID

Resolver = Callable[[str], list[str]]
"""hostname -> IP addresses. Inject a fake in tests; the real one wraps DNS."""


@dataclass(frozen=True)
class PrivateEndpointConfig:
    """Where the model is reached. `endpoint_url` is the full Mantle base URL including the
    `/anthropic` path, as reached through your interface VPC endpoint (with private DNS on, the
    regional `https://bedrock-mantle.<region>.api.aws/anthropic` resolves to private IPs; check
    its host with `resolves_privately`). A bare hostname is not enough: the SDK appends
    `/v1/messages` to this URL. No API key field exists on purpose."""

    endpoint_url: str
    region: str
    model_id: str = BEDROCK_MODEL_ID
    """Bedrock model ids carry the `anthropic.` prefix."""
    uses_managed_identity: bool = True


def resolves_privately(host: str, resolver: Resolver) -> bool:
    """True only if the host resolves, and every address is private (RFC 1918 / loopback /
    link-local). An empty resolution or any public address returns False."""
    raise NotImplementedError


def assert_keyless(env: dict[str, str]) -> None:
    """Raise `RuntimeError` if static credentials are configured: any of `ANTHROPIC_API_KEY`,
    `AWS_BEARER_TOKEN_BEDROCK`, `ANTHROPIC_AWS_API_KEY` (Bedrock API keys), `AWS_ACCESS_KEY_ID`,
    `AWS_SECRET_ACCESS_KEY` set and non-empty. The identity must come from an IAM role
    (instance profile / IRSA / workload identity) instead."""
    raise NotImplementedError


def build_model_client(
    config: PrivateEndpointConfig, env: dict[str, str]
) -> AsyncAnthropicBedrockMantle:
    """Build the Bedrock (Mantle, Messages API) client after `assert_keyless(env)`:
    `base_url=config.endpoint_url` (the VPC interface endpoint), `aws_region=config.region`,
    and no key or access-key argument, so the SDK signs with SigV4 from the default AWS
    credential chain (needs the `anthropic[bedrock]` extra: boto3/botocore). Does not call the
    network.

    The SDK reads `os.environ` itself, not `env`: if `AWS_BEARER_TOKEN_BEDROCK` or
    `ANTHROPIC_AWS_API_KEY` is set in the process it silently switches to API-key auth. So pass
    `dict(os.environ)` as `env` in deployment, and after construction raise `RuntimeError`
    unless `client.api_key is None` (SigV4 mode)."""
    raise NotImplementedError
