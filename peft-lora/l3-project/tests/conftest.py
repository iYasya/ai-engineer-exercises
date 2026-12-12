"""Test infrastructure (already working): synthetic examples, scripted extractors and benchmark
runner, a `FakeTracker` fixture. No test downloads a model or calls an API."""

from __future__ import annotations

import json
import struct
from dataclasses import dataclass, field
from pathlib import Path

import pytest

from qlora_extract.data import Example
from qlora_extract.tracking import FakeTracker


def make_examples(n: int, prefix: str = "ex") -> list[Example]:
    """`n` deterministic synthetic examples with ids `<prefix>-0..`."""
    return [
        Example(
            id=f"{prefix}-{i}",
            ticket=f"Hi, order {i} for Customer {i} is late since 2026-01-{i % 28 + 1:02d}.",
            fields={"category": "ORDER", "order_number": str(i), "intent": "track_order"},
        )
        for i in range(n)
    ]


@dataclass
class ScriptedExtractor:
    """`Extractor` that answers from a prompt -> output map; unknown prompts return `default`.
    `calls` records every prompt, so tests can check what each system was sent."""

    answers: dict[str, str] = field(default_factory=dict)
    default: str = "{}"
    calls: list[str] = field(default_factory=list)

    def generate(self, prompt: str) -> str:
        self.calls.append(prompt)
        return self.answers.get(prompt, self.default)


def gold_json(example: Example) -> str:
    return json.dumps(example.fields, sort_keys=True, separators=(",", ":"))


@dataclass
class ScriptedBenchmarkRunner:
    """`BenchmarkRunner` returning `scores[(model_args, task)]`; `KeyError` if not scripted."""

    scores: dict[tuple[str, str], float]
    calls: list[tuple[str, str]] = field(default_factory=list)
    limits: list[int] = field(default_factory=list)

    def run(self, model_args: str, task: str, limit: int) -> float:
        self.calls.append((model_args, task))
        self.limits.append(limit)
        return self.scores[(model_args, task)]


@pytest.fixture
def tracker() -> FakeTracker:
    return FakeTracker()


@pytest.fixture
def heldout() -> list[Example]:
    return make_examples(200, "held")


def _tiny_safetensors() -> bytes:
    """A valid safetensors file (8-byte little-endian header size, JSON header, raw data) with
    PEFT-style LoRA tensor names, so a check may read either the size or the tensor names."""
    prefix = "base_model.model.model.layers.0.self_attn.q_proj"
    header = {
        f"{prefix}.lora_A.weight": {"dtype": "F32", "shape": [2, 4], "data_offsets": [0, 32]},
        f"{prefix}.lora_B.weight": {"dtype": "F32", "shape": [4, 2], "data_offsets": [32, 64]},
    }
    raw = json.dumps(header, separators=(",", ":")).encode()
    raw += b" " * (-len(raw) % 8)
    return struct.pack("<Q", len(raw)) + raw + b"\0" * 64


@pytest.fixture
def fake_adapter_dir(tmp_path: Path) -> Path:
    """A tiny adapter directory with the files `validate_adapter_dir` looks for."""
    d = tmp_path / "adapter"
    d.mkdir()
    (d / "adapter_config.json").write_text(json.dumps({"base_model_name_or_path": "org/base"}))
    (d / "adapter_model.safetensors").write_bytes(_tiny_safetensors())
    (d / "tokenizer.json").write_text("{}")
    return d
