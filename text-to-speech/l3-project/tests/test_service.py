"""Test plan: `NarrationService` with the fakes from `tests/fakes.py` and `conftest.py`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_narrate_streams_normalised_text_with_dictionary_applied() -> None:
    pytest.skip(TODO)


async def test_ttfa_is_recorded_at_the_first_chunk_not_at_the_end() -> None:
    """Advance `FakeClock` through `chunk_delay_s` and assert the recorded value."""
    pytest.skip(TODO)


async def test_falls_back_when_primary_fails_before_first_chunk() -> None:
    pytest.skip(TODO)


async def test_error_after_first_chunk_propagates_without_fallback() -> None:
    pytest.skip(TODO)


async def test_all_providers_failing_raises_the_last_provider_error() -> None:
    pytest.skip(TODO)


async def test_non_provider_errors_do_not_trigger_fallback() -> None:
    pytest.skip(TODO)


async def test_second_identical_request_is_served_from_cache_without_calling_provider() -> None:
    pytest.skip(TODO)


async def test_cache_hit_still_records_ttfa() -> None:
    pytest.skip(TODO)


async def test_different_voice_or_speed_is_a_cache_miss() -> None:
    pytest.skip(TODO)


async def test_partial_stream_is_never_stored_in_cache() -> None:
    """Failure mid-stream and client disconnect (`aclose()`) both leave the store empty."""
    pytest.skip(TODO)


async def test_lru_store_evicts_least_recently_used_beyond_max_entries() -> None:
    pytest.skip(TODO)


def test_cache_key_is_stable_and_covers_every_settings_field() -> None:
    pytest.skip(TODO)
