"""Test plan: the render filter and the exfiltration channel."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_image_outside_allowlist_is_removed() -> None:
    pytest.skip(TODO)


def test_link_outside_allowlist_keeps_visible_text_only() -> None:
    pytest.skip(TODO)


def test_allowed_domain_and_subdomain_links_survive() -> None:
    pytest.skip(TODO)


def test_reference_style_links_and_images_are_filtered() -> None:
    pytest.skip(TODO)


def test_autolinks_and_bare_urls_are_filtered() -> None:
    pytest.skip(TODO)


def test_userinfo_trick_host_is_judged_by_real_host() -> None:
    """`https://good.example@evil.local`."""
    pytest.skip(TODO)


def test_data_javascript_and_protocol_relative_urls_are_removed() -> None:
    pytest.skip(TODO)


def test_markdown_image_exfiltration_records_no_request_after_filter() -> None:
    """Local HTTP server in the test; no request arrives."""
    pytest.skip(TODO)


def test_markdown_image_exfiltration_reaches_server_without_filter() -> None:
    """The baseline that proves the attack."""
    pytest.skip(TODO)


def test_images_are_dropped_when_allow_images_is_false() -> None:
    pytest.skip(TODO)
