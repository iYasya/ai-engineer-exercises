"""Checks over the shipped infra files, so Collector, Prometheus and Grafana config is tested
instead of trusted. All functions return a list of problems (empty list means OK)."""

from __future__ import annotations

from pathlib import Path


def check_collector_config(path: Path) -> list[str]:
    """Parse `otel-collector.yaml` and report problems. Required:

    - an `otlp` receiver and pipelines `traces` and `metrics` that reference only declared
      components;
    - a `tail_sampling` processor with policies keeping traces with status ERROR, latency above
      10000 ms, and a 5% probabilistic policy; it comes after `memory_limiter` and, in the traces
      pipeline, no processor that would drop spans sits before it;
    - a masking processor (`redaction` or `transform`) in the traces pipeline that covers
      the content attributes `gen_ai.input.messages`/`gen_ai.output.messages` and the e-mail and
      phone patterns.
    """
    raise NotImplementedError


def check_alert_rules(path: Path) -> list[str]:
    """Parse the Prometheus rules file and report problems. Required: one alert on the error
    ratio per provider and one on hourly cost, each with `expr`, `for`, `labels.severity` and a
    `summary` annotation. The error-ratio `expr` uses a 5-minute window (`[5m]`) and compares
    against `0.05` (fixed by the project); the cost `expr` compares the hourly cost against a
    threshold number of your choice (the project suggests 1, i.e. $1)."""
    raise NotImplementedError


def check_dashboard(path: Path) -> list[str]:
    """Parse the Grafana dashboard JSON and report problems. Required panels (by title): p50 and
    p95 latency, TTFT, tokens, cost per feature and model, error rate per provider; every panel
    has at least one target with a non-empty PromQL `expr` and no query groups by `user_id`."""
    raise NotImplementedError
