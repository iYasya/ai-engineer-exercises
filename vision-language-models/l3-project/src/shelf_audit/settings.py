"""Model ids and endpoints live here, not inline in calls. Override them with environment
variables (a `.env` loaded by your shell); the defaults are the models named in the project text.

Roles: the shelf audit is the main answer role where quality matters, so it uses
`claude-opus-5-5` (not the bulk default `claude-haiku-5-5`); an optional bulk role (for example
an LLM judge over the 50 results) would use `HAIKU_MODEL`."""

from __future__ import annotations

import os

ANTHROPIC_MODEL = os.environ.get("SHELF_ANTHROPIC_MODEL", "claude-opus-5-5")
HAIKU_MODEL = os.environ.get("SHELF_HAIKU_MODEL", "claude-haiku-5-5")
VLLM_MODEL = os.environ.get("SHELF_VLLM_MODEL", "Qwen/Qwen2.5-VL-3B-Instruct")
VLLM_BASE_URL = os.environ.get("SHELF_VLLM_BASE_URL", "http://localhost:8000/v1")
