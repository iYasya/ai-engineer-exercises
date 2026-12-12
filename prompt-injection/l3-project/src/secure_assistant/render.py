"""Render-time output filter: no images or links outside an allowlist of domains."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RenderPolicy:
    allowed_domains: frozenset[str]  # exact host or its subdomains; everything else is dropped
    allow_images: bool = False


def sanitize_markdown(text: str, policy: RenderPolicy) -> str:
    """Return markdown safe to render.

    Remove or neutralise: images `![alt](url)`, links `[t](url)`, reference-style links and
    images, autolinks `<https://...>` and bare URLs, whose host is not allowed. Keep the visible
    link text. Cover userinfo tricks (`https://good.example@evil.local`), uppercase schemes,
    `data:` / `javascript:` URLs and protocol-relative URLs. Never fetch anything."""
    raise NotImplementedError


def extract_urls(text: str) -> list[str]:
    """Every URL a renderer could request from `text`; used by tests to assert none is left."""
    raise NotImplementedError
