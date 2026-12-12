"""`FakeEngine` is a working analytic server; nothing here touches the network or a GPU."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from inference_report.client import FakeEngine
from inference_report.models import LengthDistribution, Slo


@pytest.fixture
def dist() -> LengthDistribution:
    return LengthDistribution(
        input_median=800,
        input_sigma=0.8,
        input_min=64,
        input_max=8192,
        output_median=200,
        output_sigma=0.6,
        output_min=8,
        output_max=1024,
        shared_prefix_tokens=512,
        shared_prefix_fraction=0.5,
    )


@pytest.fixture
def slo() -> Slo:
    return Slo(ttft_s=0.5, itl_s=0.05)


@pytest.fixture
def engine() -> FakeEngine:
    return FakeEngine(prefill_s_per_token=0.0002, decode_s_per_step=0.02, max_num_seqs=8)


@pytest.fixture
def engine_factory() -> Callable[..., FakeEngine]:
    """A fresh `FakeEngine` per call (it is stateful): `engine_factory(prefix_cache=True)`."""

    def build(
        *,
        prefill_s_per_token: float = 0.0002,
        decode_s_per_step: float = 0.02,
        max_num_seqs: int = 8,
        prefix_cache: bool = False,
        fail_request_ids: frozenset[int] = frozenset(),
    ) -> FakeEngine:
        return FakeEngine(
            prefill_s_per_token=prefill_s_per_token,
            decode_s_per_step=decode_s_per_step,
            max_num_seqs=max_num_seqs,
            prefix_cache=prefix_cache,
            fail_request_ids=fail_request_ids,
        )

    return build
