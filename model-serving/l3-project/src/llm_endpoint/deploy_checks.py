"""Static checks of the deployment files in `deploy/`: files only, no Docker, no network."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

REQUIRED_DASHBOARD_METRICS = (
    "vllm:num_requests_running",
    "vllm:num_requests_waiting",
    "vllm:kv_cache_usage_perc",
)


@dataclass(frozen=True)
class Finding:
    """One violated rule. `rule` is a short stable id, `message` says what to change."""

    rule: str
    message: str


def check_compose(path: Path) -> list[Finding]:
    """Rules for the vLLM service in a compose file (parsed with `yaml.safe_load`):
    the image has an explicit version tag that is not `latest` and not a placeholder; a named
    volume is mounted at the Hugging Face cache path; GPUs are reserved; a `healthcheck` probes
    `/health`; the API key reaches vLLM from the environment, not as a literal in the file.
    Returns every violation; an empty list means compliant.
    `FileNotFoundError` for a missing file."""
    raise NotImplementedError


def check_proxy_conf(text: str) -> list[Finding]:
    """Rules for the reverse proxy config (nginx text): requests without the expected
    `Authorization: Bearer` key are rejected with 401; the key is not a literal in the file (use
    an nginx template variable such as `${VLLM_API_KEY}`, which the official nginx image fills
    from the environment for files under `/etc/nginx/templates/`); `proxy_read_timeout` and
    `proxy_send_timeout` are set; response buffering is off for the streaming location."""
    raise NotImplementedError


def check_dashboard(path: Path) -> list[Finding]:
    """The Grafana dashboard JSON has a panel for every metric in `REQUIRED_DASHBOARD_METRICS`
    and a TTFT panel built on `vllm:time_to_first_token_seconds_bucket` with `histogram_quantile`.
    `ValueError` when the file is not valid JSON."""
    raise NotImplementedError


def check_prometheus_config(text: str) -> list[Finding]:
    """`scrape_configs` contains a job that scrapes the vLLM service's `/metrics` endpoint."""
    raise NotImplementedError
