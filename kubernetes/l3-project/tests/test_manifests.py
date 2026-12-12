"""Test plan: static checks on the GPU manifests (plain YAML, parsed with PyYAML) and on the chart
rendered by `helm template` (marker `helm`). None of these talk to a cluster."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_gpu_pod_requests_one_gpu_in_limits() -> None:
    pytest.skip(TODO)


def test_gpu_pod_has_toleration_and_node_selector_for_gpu_pool() -> None:
    pytest.skip(TODO)


def test_device_plugin_daemonset_tolerates_gpu_taint() -> None:
    pytest.skip(TODO)


def test_cpu_workload_has_no_gpu_toleration() -> None:
    """The gateway Deployment must not tolerate the GPU taint, so it never lands on GPU nodes."""
    pytest.skip(TODO)


@pytest.mark.helm
def test_helm_lint_passes_for_dev_and_prod_values() -> None:
    pytest.skip(TODO)


@pytest.mark.helm
def test_rendered_chart_contains_no_secret_object_or_key_value() -> None:
    """Secret comes from an ExternalSecret; no `kind: Secret` and no literal key in the output."""
    pytest.skip(TODO)


@pytest.mark.helm
def test_rendered_external_secret_points_at_vault_store() -> None:
    """The ExternalSecret references the Vault `ClusterSecretStore` and a remote key path, and
    carries no value."""
    pytest.skip(TODO)


@pytest.mark.helm
def test_rendered_deployment_has_three_probes_on_separate_paths() -> None:
    pytest.skip(TODO)


@pytest.mark.helm
def test_rendered_probe_for_liveness_differs_from_readiness() -> None:
    pytest.skip(TODO)


@pytest.mark.helm
def test_rendered_deployment_has_requests_and_limits_and_two_replicas_in_dev() -> None:
    pytest.skip(TODO)


@pytest.mark.helm
def test_termination_grace_exceeds_max_stream_plus_prestop() -> None:
    pytest.skip(TODO)


@pytest.mark.helm
def test_rolling_update_has_zero_max_unavailable() -> None:
    pytest.skip(TODO)


@pytest.mark.helm
def test_hpa_targets_inflight_metric_and_bounds_replicas() -> None:
    pytest.skip(TODO)


@pytest.mark.helm
def test_pdb_and_configmap_are_rendered() -> None:
    pytest.skip(TODO)
