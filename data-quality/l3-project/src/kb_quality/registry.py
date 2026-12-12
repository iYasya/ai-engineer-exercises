"""Versioned check suites per boundary. The suite lives in code (or a YAML file) in the
repository so that a change to a check shows up in review."""

from __future__ import annotations

from kb_quality.models import Boundary, CheckSpec


class SuiteRegistry:
    """Maps a boundary to its checks. Each `(boundary, check name)` has exactly one live version."""

    def register(self, boundary: Boundary, spec: CheckSpec) -> None:
        """Add a check. Raises `ValueError` if the name exists with the same or a higher version;
        a higher version replaces the old one and the old one stays in `history`."""
        raise NotImplementedError

    def suite(self, boundary: Boundary) -> tuple[CheckSpec, ...]:
        """The live checks of a boundary in registration order."""
        raise NotImplementedError

    def history(self, boundary: Boundary, name: str) -> tuple[CheckSpec, ...]:
        """All versions of one check, oldest first."""
        raise NotImplementedError


def default_registry() -> SuiteRegistry:
    """The suites for raw data, parsed text and chunks. Decide which checks are blocking."""
    raise NotImplementedError
