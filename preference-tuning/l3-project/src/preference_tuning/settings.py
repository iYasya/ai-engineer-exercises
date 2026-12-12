"""Model ids live here, not inside calls.

The pairwise judge is a bulk role (about 1,400 calls), so it defaults to Haiku 5.5: the judge
cost stays around $1. Opus 5.5 would be about $10. Override per run (for example from an
environment variable read in `main`) instead of editing call sites.
"""

from __future__ import annotations

JUDGE_MODEL = "claude-haiku-5-5"
SFT_MODEL = "Qwen/Qwen2.5-0.5B-Instruct"  # the SFT base; the LoRA adapter comes from peft-lora
