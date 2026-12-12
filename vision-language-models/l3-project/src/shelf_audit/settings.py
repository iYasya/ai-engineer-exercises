"""Model ids and endpoints live here, not inline in calls. Override them with environment
variables (a `.env` loaded by your shell); the defaults are the models named in the project text.

Roles: the shelf audit is the only Claude role and the main answer role where quality matters,
so it uses `claude-opus-5-5`. The project text has no bulk role, so there is no Haiku constant."""

from __future__ import annotations

import os

ANTHROPIC_MODEL = os.environ.get("SHELF_ANTHROPIC_MODEL", "claude-opus-5-5")
VLLM_MODEL = os.environ.get("SHELF_VLLM_MODEL", "Qwen/Qwen2.5-VL-3B-Instruct")
VLLM_BASE_URL = os.environ.get("SHELF_VLLM_BASE_URL", "http://localhost:8000/v1")
