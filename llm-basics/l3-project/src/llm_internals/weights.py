"""Loading pretrained GPT-2 weights into the NumPy model."""

from __future__ import annotations

from llm_internals.config import GPT2_REPO_ID
from llm_internals.gpt2 import Gpt2Config, Gpt2Weights


def load_gpt2_weights(model_name: str = GPT2_REPO_ID) -> tuple[Gpt2Config, Gpt2Weights]:
    """Load `model_name` from Hugging Face and convert its tensors to float64 NumPy arrays.

    Import `transformers` lazily inside the function (it lives in the optional `reference`
    extra). Build the config from the model's own config, map the state dict names
    (`h.0.attn.c_attn.weight`, ...) onto `BlockWeights`, and keep the `(in, out)` layout.
    Downloads weights on first use. Raises ImportError with an install hint when
    `transformers` or `torch` is missing.
    """
    raise NotImplementedError
